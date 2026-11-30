'use server'

import { getAuthenticatedClient, getServiceClient } from '@/lib/supabase/actions'
import { assertIdent, assertColumnName, assertColumnNames } from '@/lib/db/identifiers'
import { pruneStaleFilters, isFilterComplete, filterKindForColumn } from '@/lib/column-filters'
import type { ColumnFilters } from '@/lib/column-filters'
import type { ColumnInfo, ForeignKeyInfo, TableInfo, TableMeta } from '@/lib/db/introspect'
import type { ColumnFilterOp } from '@/types/database.types'

export { ColumnInfo, ForeignKeyInfo, TableInfo, TableMeta }

// PostgREST (Supabase client) i.p.v. directe pg.Pool. Werkt over HTTPS (poort 443),
// compatibel met Netlify serverless. Data-operaties gebruiken de service-role client
// (omzeilt RLS) zodat de CRUD DB-explorer alle rijen toont, conform de oorspronkelijke
// pg.Pool behavior. Metadata-RPC's (SECURITY DEFINER) gebruiken de authenticated client.
// Zie /decisions/2026-07-23-crud-postgrest-migration.md.
//
// Dynamische tabelnamen (willekeurige kk_* tabellen) zijn niet statisch getypeerd in
// database.types.ts; we casten daarom naar een untyped client, conform het patroon
// in src/lib/supabase/actions.ts (UntypedClient).

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type UntypedClient = any

interface RpcColumnRow {
  column_name: string
  data_type: string
  is_nullable: boolean
  column_default: string | null
  character_maximum_length: number | null
  is_primary_key: boolean
  is_identity: string
  is_generated: string
}

interface RpcFkRow {
  column_name: string
  referenced_table_name: string
  referenced_column_name: string
}

interface RpcAllColumnRow extends RpcColumnRow {
  table_schema: string
  table_name: string
}

function mapColumn(r: RpcColumnRow): ColumnInfo {
  return {
    name: r.column_name,
    dataType: r.data_type,
    isNullable: r.is_nullable,
    isPrimaryKey: r.is_primary_key,
    isIdentity: r.is_identity === 'YES',
    isGenerated: (r.is_generated === 'ALWAYS' || r.is_generated === 'BY DEFAULT') ? r.is_generated as 'ALWAYS' | 'BY DEFAULT' : 'NEVER',
    defaultValue: r.column_default,
    maxLength: r.character_maximum_length,
  }
}

function mapFk(r: RpcFkRow): ForeignKeyInfo {
  return {
    columnName: r.column_name,
    referencedTable: r.referenced_table_name,
    referencedColumn: r.referenced_column_name,
  }
}

// Tabelnaam moet syntactisch geldig én daadwerkelijk bestaan (list_tables,
// migration 005). Zo kan een client geen willekeurige PostgREST-tabel aanspreken.
async function assertAllowedTable(tableName: unknown): Promise<string> {
  const safeName = assertIdent(tableName)
  const { supabase } = await getAuthenticatedClient()
  const { data, error } = await supabase.rpc('list_tables')
  if (error) throw new Error(error.message)
  const tables = (data as { table_name: string }[] | null) ?? []
  if (!tables.some((t) => t.table_name === safeName)) {
    throw new Error('Tabel niet toegestaan')
  }
  return safeName
}

export async function getLocalTableMeta(tableName: string): Promise<{ meta: TableMeta | null; error: string | null }> {
  try {
    const { supabase } = await getAuthenticatedClient()

    const [colsRes, fksRes] = await Promise.all([
      supabase.rpc('get_table_columns', { p_schema: 'public', p_table: tableName }),
      supabase.rpc('get_table_foreign_keys', { p_schema: 'public', p_table: tableName }),
    ])

    if (colsRes.error) throw new Error(colsRes.error.message)
    if (fksRes.error) throw new Error(fksRes.error.message)

    const columns = (colsRes.data as RpcColumnRow[] ?? []).map(mapColumn)
    if (columns.length === 0) {
      return { meta: null, error: `Tabel "${tableName}" niet gevonden. Controleer of de tabel bestaat in je database.` }
    }
    const foreignKeys = (fksRes.data as RpcFkRow[] ?? []).map(mapFk)
    return { meta: { columns, foreignKeys }, error: null }
  } catch (err) {
    return { meta: null, error: err instanceof Error ? err.message : 'Onbekende fout' }
  }
}

export async function getLocalTableList(): Promise<{ tables: TableInfo[]; error?: string }> {
  try {
    const { supabase } = await getAuthenticatedClient()
    // Eén set-based RPC (get_all_table_columns, migration 020) i.p.v.
    // list_tables + N x get_table_columns — één round-trip ongeacht het aantal tabellen.
    const { data, error } = await supabase.rpc('get_all_table_columns')
    if (error) throw new Error(error.message)

    // Rijen zijn geordend op table_schema, table_name, ordinal_position:
    // per tabel gewoon blijven doorlopen tot de volgende schema.tabel-combinatie.
    const rows = (data as RpcAllColumnRow[] ?? [])
    const tables: TableInfo[] = []
    let current: { name: string; schema: string; columns: ColumnInfo[] } | null = null
    for (const r of rows) {
      if (!current || current.name !== r.table_name || current.schema !== r.table_schema) {
        if (current) {
          tables.push({ ...current, foreignKeys: [] })
        }
        current = { name: r.table_name, schema: r.table_schema, columns: [] }
      }
      current.columns.push(mapColumn(r))
    }
    if (current) {
      tables.push({ ...current, foreignKeys: [] })
    }
    return { tables }
  } catch (err) {
    return { tables: [], error: err instanceof Error ? err.message : 'Onbekende fout' }
  }
}

// PostgREST operator mapping per filter op. `between` wordt omgezet naar
// gte + lte combinaties. Boolean filters gebruiken eq true/false.
function postgrestOp(op: ColumnFilterOp): string | null {
  switch (op) {
    case 'contains': return 'ilike'
    case 'equals': return 'eq'
    case 'gt': return 'gt'
    case 'gte': return 'gte'
    case 'lt': return 'lt'
    case 'lte': return 'lte'
    case 'is_true': return 'eq'
    case 'is_false': return 'eq'
    default: return null
  }
}

function applyPostgrestFilters(query: UntypedClient, filters: ColumnFilters, columns: ColumnInfo[]): UntypedClient {
  const columnMap = new Map(columns.map((c) => [c.name, c]))
  for (const [columnName, f] of Object.entries(filters)) {
    if (!isFilterComplete(f)) continue
    if (!columnMap.has(columnName)) continue
    const kind = filterKindForColumn(columnMap.get(columnName)!)
    if (f.op === 'between') {
      const lo = normalizeFilterValue(f.value, kind)
      const hi = normalizeFilterValue(f.value2, kind)
      if (lo !== undefined) query = query.gte(columnName, lo)
      if (hi !== undefined) query = query.lte(columnName, hi)
      continue
    }
    const op = postgrestOp(f.op)
    if (!op) continue
    const value = f.op === 'is_true' ? true : f.op === 'is_false' ? false
      : f.op === 'contains' ? `%${String(f.value)}%`
      : normalizeFilterValue(f.value, kind)
    if (value === undefined) continue
    query = query[op](columnName, value)
  }
  return query
}

function normalizeFilterValue(value: string | number | boolean | undefined, kind: string): string | number | boolean | undefined {
  if (value === undefined || value === '') return undefined
  if (kind === 'number') {
    const n = Number(value)
    if (!Number.isNaN(n)) return n
    return undefined
  }
  return value
}

export async function getLocalTableRecords(data: {
  tableName: string; page?: number; pageSize?: number
  orderBy?: string; orderDir?: 'asc' | 'desc'
  filters?: ColumnFilters
  columns?: ColumnInfo[]
}): Promise<{ rows: Record<string, unknown>[]; totalCount: number; page: number; pageSize: number; error?: string }> {
  const page = data.page ?? 1
  const pageSize = data.pageSize ?? 25
  const from = (page - 1) * pageSize
  const to = from + pageSize - 1
  try {
    const tableName = await assertAllowedTable(data.tableName)
    const { supabase } = await getServiceClient() as { supabase: UntypedClient }
    let query = supabase.from(tableName).select('*', { count: 'exact' })
    if (data.orderBy) {
      query = query.order(assertColumnName(data.orderBy), { ascending: data.orderDir !== 'desc' })
    }
    if (data.filters && data.columns) {
      const valid = pruneStaleFilters(data.filters, data.columns.map((c) => c.name))
      query = applyPostgrestFilters(query, valid, data.columns)
    }
    const { data: rows, count, error } = await query.range(from, to)
    if (error) throw new Error(error.message)
    return {
      rows: (rows ?? []) as Record<string, unknown>[],
      totalCount: count ?? 0,
      page,
      pageSize,
    }
  } catch (err) {
    return { rows: [], totalCount: 0, page, pageSize, error: err instanceof Error ? err.message : 'Onbekende fout' }
  }
}

export async function createLocalRecord(data: { tableName: string; values: Record<string, unknown> }): Promise<{ record?: Record<string, unknown>; error?: string }> {
  try {
    const tableName = await assertAllowedTable(data.tableName)
    assertColumnNames(Object.keys(data.values))
    const { supabase } = await getServiceClient() as { supabase: UntypedClient }
    const { data: record, error } = await supabase
      .from(tableName)
      .insert(data.values)
      .select()
      .single()
    if (error) throw new Error(error.message)
    return { record: record as Record<string, unknown> }
  } catch (err) {
    return { error: err instanceof Error ? err.message : 'Onbekende fout' }
  }
}

export async function updateLocalRecord(data: {
  tableName: string; primaryKey: { column: string; value: unknown }
  values: Record<string, unknown>
}): Promise<{ success: boolean; error?: string }> {
  try {
    const tableName = await assertAllowedTable(data.tableName)
    assertColumnNames(Object.keys(data.values))
    const primaryKeyColumn = assertColumnName(data.primaryKey.column)
    const { supabase } = await getServiceClient() as { supabase: UntypedClient }
    if (Object.keys(data.values).length === 0) return { success: true }
    const { error } = await supabase
      .from(tableName)
      .update(data.values)
      .eq(primaryKeyColumn, data.primaryKey.value)
      .select()
    if (error) throw new Error(error.message)
    return { success: true }
  } catch (err) {
    return { success: false, error: err instanceof Error ? err.message : 'Onbekende fout' }
  }
}

export async function deleteLocalRecord(data: {
  tableName: string; primaryKey: { column: string; value: unknown }
}): Promise<{ success: boolean; error?: string }> {
  try {
    const tableName = await assertAllowedTable(data.tableName)
    const primaryKeyColumn = assertColumnName(data.primaryKey.column)
    const { supabase } = await getServiceClient() as { supabase: UntypedClient }
    const { error } = await supabase
      .from(tableName)
      .delete()
      .eq(primaryKeyColumn, data.primaryKey.value)
    if (error) throw new Error(error.message)
    return { success: true }
  } catch (err) {
    return { success: false, error: err instanceof Error ? err.message : 'Onbekende fout' }
  }
}

export async function getLocalForeignKeyOptions(data: {
  referencedTable: string; referencedColumn: string
}): Promise<{ options: { value: unknown; label: string }[]; error?: string }> {
  try {
    const referencedTable = await assertAllowedTable(data.referencedTable)
    const referencedColumn = assertColumnName(data.referencedColumn)
    const { supabase } = await getServiceClient() as { supabase: UntypedClient }
    const { data: rows, error } = await supabase
      .from(referencedTable)
      .select(referencedColumn)
      .order(referencedColumn, { ascending: true })
      .limit(200)
    if (error) throw new Error(error.message)
    const options = (rows ?? []).map((r: Record<string, unknown>) => ({
      value: r[referencedColumn],
      label: String(r[referencedColumn]),
    }))
    return { options }
  } catch (err) {
    return { options: [], error: err instanceof Error ? err.message : 'Onbekende fout' }
  }
}