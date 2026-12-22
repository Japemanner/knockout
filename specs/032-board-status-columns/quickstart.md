# Quickstart: vier kolommen + statusveld uitrollen en verifiëren

**Feature**: 032-board-status-columns | **Date**: 2026-12-22

## 0. Uitgangssituatie (gemeten 2026-12-22)

```
borden: 8   kolommen: 24   kaarten: 159   kaarten met deadline: 0
kolomnamen: Backlog, Doing, Done — per bord exact Backlog@0, Doing@1, Done@2
```

**Nulmeting bevestigd** (T001, 2026-12-22, Supabase MCP `execute_sql`): 8 borden,
elk 3 kolommen, 24 kolommen totaal, 159 kaarten, 0 met deadline.

**Na migratie 028 bevestigd** (T005, 2026-12-22): 8 borden, **32 kolommen**,
**159 kaarten** (ongewijzigd), 0 ongeldige statussen, 0 borden zonder Waiting,
0 borden zonder exact vier kolommen. Per bord:
`Backlog:todo@0, Doing:in_progress@1, Waiting:waiting@2, Done:done@3`.
RLS nog aan op `kk_boards`, `kk_columns`, `kk_cards`.

Bewaar deze snapshot vóór de migratie, zodat je achteraf kaartverlies kunt uitsluiten:

```sql
-- PRE-CHECK 1: kolommen per bord
select b.name as bord, count(c.id) as kolommen,
       string_agg(c.name || '@' || c.position, ', ' order by c.position) as indeling
from kk_boards b left join kk_columns c on c.board_id = b.id
group by b.id, b.name order by b.name;

-- PRE-CHECK 2: kaarten per kolom (nulmeting voor kaartverlies)
select c.name as kolom, count(card.id) as kaarten
from kk_columns c left join kk_cards card on card.column_id = c.id
group by c.id, c.name order by c.name;

-- PRE-CHECK 3: totaal
select (select count(*) from kk_boards) as borden,
       (select count(*) from kk_columns) as kolommen,
       (select count(*) from kk_cards) as kaarten;
```

Verwacht: elk bord 3 kolommen, 24 kolommen totaal, 159 kaarten.

## 1. Migratie uitvoeren

Bestand: `supabase/migrations/028_board_status_columns.sql`

Twee routes, beide bestaand beleid (`knowledge/kanban/rules.md` R3):

**A. Supabase MCP** (voorkeur)

```
apply_migration(project_id: "ythjnatklbnjtvvgpwlr",
                name: "028_board_status_columns",
                query: <inhoud van het migratiebestand>)
```

**B. SQL Editor** — plak hetzelfde bestand in de SQL Editor van het project en voer het uit.

De migratie is idempotent: nog een keer draaien verandert niets aan borden die al vier kolommen met de juiste status hebben.

## 2. Post-checks (verplicht)

```sql
-- POST-CHECK 1: elk bord exact vier kolommen, posities 0..3, status gevuld
select b.name as bord, count(c.id) as kolommen,
       string_agg(c.name || ':' || c.status || '@' || c.position, ', ' order by c.position) as indeling
from kk_boards b left join kk_columns c on c.board_id = b.id
group by b.id, b.name order by b.name;
-- verwacht: kolommen = 4 en per bord exact
--   Backlog:todo@0, Doing:in_progress@1, Waiting:waiting@2, Done:done@3

-- POST-CHECK 2: geen bord zonder Waiting
select b.id, b.name from kk_boards b
where not exists (select 1 from kk_columns c where c.board_id = b.id and c.status = 'waiting');
-- verwacht: 0 rijen

-- POST-CHECK 3: geen enkele ongeldige status, geen NULL
select count(*) from kk_columns
where status is null or status not in ('todo','in_progress','waiting','done');
-- verwacht: 0

-- POST-CHECK 4: kaartverlies uitgesloten
select (select count(*) from kk_columns) as kolommen,
       (select count(*) from kk_cards) as kaarten;
-- verwacht: kolommen = 32 (24 + 8), kaarten = 159 (ongewijzigd)

-- POST-CHECK 5: RLS nog aan
select tablename, rowsecurity from pg_tables
where schemaname = 'public' and tablename in ('kk_boards','kk_columns','kk_cards');
-- verwacht: rowsecurity = true voor alle drie
```

## 3. Applicatie lokaal draaien

```powershell
npm run dev                # http://localhost:3000
npx tsc --noEmit           # typecheck (verplicht vóór commit)
```

## 4. Handmatige verificatie (5 minuten)

1. `/boards` → open een bestaand bord → vier kolommen in de volgorde Backlog, Doing, Waiting, Done, met onder elke naam het statuslabel.
2. Controleer dat Done ingeklapt start en Waiting uitgeklapt.
3. Klik een kaart open → er is een rij "Status" met het juiste label; er is **geen** Deadline-veld meer.
4. Sleep een kaart van Backlog naar Waiting → de status wordt direct "Wachten op reactie"; herlaad de pagina → kaart staat er nog, status klopt.
5. Sleep een gesterde kaart naar Done → de ster dooft (bestaande regel).
6. `/command-center` → vier kolommen; de zojuist verplaatste kaart staat in Waiting.
7. Snel vastleggen (command center of taken) → geen deadline-veld; nieuwe kaart landt in Backlog met status "Nog te doen".
8. Maak een nieuw bord aan → direct vier kolommen.

## 5. E2E-suite

```powershell
npx playwright test                        # volledige suite
npx playwright test board-status-field     # nieuwe spec
npx playwright test board-standard-columns command-center-kanban kanban regression
```

Verwacht: 0 failures. Tests slaan zichzelf over zonder login-sessie (bestaand patroon).

## 6. Definition of Done voor deze feature

- [ ] Migratie uitgevoerd, post-checks 1–5 groen
- [ ] `npx tsc --noEmit` schoon
- [ ] Nieuwe spec + 4 bijgewerkte specs groen
- [ ] Handmatige verificatie 1–8 doorlopen
- [ ] `FEATURES.md` bijgewerkt (feature 032)
- [ ] `FITNESS.md` bijgewerkt (fitness-check + RLS-check)
- [ ] `knowledge/kanban/knowledge.md` en `rules.md` bijgewerkt (vier kolommen, status als kolomgegeven)
- [ ] Commit met `feat(kanban): vier vaste kolommen met status per kolom`
