import { test, expect } from '@playwright/test'

// Regressietests op de uren-aggregatie. Geen pagina-interactie: een nep-client
// past de filters echt toe op rijen in het geheugen, zodat een te krappe
// datumgrens in de query zichtbaar wordt in de uitkomst.

import { fetchDashboardStats, fetchRevenueStats } from '@/lib/hours/queries'

type Row = Record<string, unknown>

const USER = 'user-1'
// Zelfde plafond als PostgREST (max-rows) op Supabase.
const MAX_ROWS = 1000

function fakeSupabase(tables: Record<string, Row[]>) {
  return {
    from(table: string) {
      let rows = [...(tables[table] ?? [])]
      let window: [number, number] = [0, Infinity]
      const query = {
        select: () => query,
        eq: (c: string, v: unknown) => { rows = rows.filter((r) => r[c] === v); return query },
        in: (c: string, v: unknown[]) => { rows = rows.filter((r) => v.includes(r[c])); return query },
        gte: (c: string, v: string) => { rows = rows.filter((r) => String(r[c]) >= v); return query },
        lte: (c: string, v: string) => { rows = rows.filter((r) => String(r[c]) <= v); return query },
        order: (c: string) => {
          rows.sort((a, b) => String(a[c]).localeCompare(String(b[c])))
          return query
        },
        range: (from: number, to: number) => { window = [from, to]; return query },
        then: (resolve: (v: { data: Row[]; count: number; error: null }) => unknown) => {
          const [from, to] = window
          const end = Math.min(to + 1, from + MAX_ROWS)
          return Promise.resolve({ data: rows.slice(from, end), count: rows.length, error: null }).then(resolve)
        },
      }
      return query
    },
  }
}

let nextId = 0
function entry(entry_date: string, hours: number, client_id = 'a', hourly_rate = 100): Row {
  return { id: String(nextId++).padStart(6, '0'), user_id: USER, client_id, entry_date, hours, hourly_rate }
}

function client(id: string, target_period: 'week' | 'month' | 'total', target_hours = 100): Row {
  return { id, name: id, user_id: USER, archived: false, target_period, target_hours }
}

test.describe('fetchRevenueStats', () => {
  const entries = [
    entry('2026-12-01', 1),
    entry('2026-12-27', 2), // zondag, week ervoor
    entry('2026-12-28', 4), // maandag
    entry('2026-12-31', 8),
    entry('2027-01-01', 16), // vrijdag
    entry('2027-01-03', 32), // zondag
    entry('2027-01-04', 64), // week erna
  ]
  const supabase = fakeSupabase({ kk_hour_entries: entries })

  test('week over de maandgrens: begin van de maand telt de vorige maand mee', async () => {
    const stats = await fetchRevenueStats(supabase, USER, undefined, new Date(2027, 0, 1))
    expect(stats).toEqual({ week: 6000, month: 11200 })
  })

  test('week over de maandgrens: eind van de maand telt de volgende maand mee', async () => {
    const stats = await fetchRevenueStats(supabase, USER, undefined, new Date(2026, 11, 30))
    expect(stats).toEqual({ week: 6000, month: 1500 })
  })

  test('week binnen de maand, en het klantfilter blijft werken', async () => {
    const db = fakeSupabase({
      kk_hour_entries: [entry('2026-12-15', 3), entry('2026-12-16', 5, 'b'), entry('2026-12-02', 7)],
    })
    expect(await fetchRevenueStats(db, USER, undefined, new Date(2026, 11, 16))).toEqual({ week: 800, month: 1500 })
    expect(await fetchRevenueStats(db, USER, 'b', new Date(2026, 11, 16))).toEqual({ week: 500, month: 500 })
  })
})

test.describe('fetchDashboardStats', () => {
  const now = new Date(2026, 11, 30)

  test('projectdoel telt alle uren, ook naast week- en maandklanten', async () => {
    const supabase = fakeSupabase({
      kk_clients: [client('maand', 'month'), client('project', 'total'), client('week', 'week')],
      kk_hour_entries: [
        entry('2026-03-10', 40, 'project'),
        entry('2026-12-10', 5, 'project'),
        entry('2027-02-01', 3, 'project'),
        entry('2026-11-30', 9, 'maand'),
        entry('2026-12-01', 6, 'maand'),
        entry('2026-12-27', 9, 'week'),
        entry('2026-12-28', 2, 'week'),
      ],
    })
    const stats = await fetchDashboardStats(supabase, USER, now)
    expect(stats.map((s) => [s.id, s.current_hours, s.percentage])).toEqual([
      ['maand', 6, 6],
      ['project', 48, 48],
      ['week', 2, 2],
    ])
  })

  test('projectdoel met meer regels dan het rijplafond van PostgREST', async () => {
    const supabase = fakeSupabase({
      kk_clients: [client('project', 'total', 5000)],
      kk_hour_entries: Array.from({ length: 2500 }, () => entry('2026-05-04', 1, 'project')),
    })
    const [stats] = await fetchDashboardStats(supabase, USER, now)
    expect(stats?.current_hours).toBe(2500)
  })
})
