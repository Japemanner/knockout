/**
 * Vaste bordkolommen en hun status (feature 032).
 *
 * De status is een eigenschap van de kolom, niet van de kaart: een kaart leest
 * de status van de kolom waarin hij ligt. `ColumnStatus` is de enige bron van
 * waarheid voor de toegestane statuswaarden; de Nederlandse labels staan hier
 * en niet in de database.
 */

export type ColumnStatus = 'todo' | 'in_progress' | 'waiting' | 'done'

export const COLUMN_STATUS_LABELS: Record<ColumnStatus, string> = {
  todo: 'Nog te doen',
  in_progress: 'Onderhanden',
  waiting: 'Wachten op reactie',
  done: 'Gedaan',
}

export interface BoardColumnDefinition {
  name: string
  position: number
  status: ColumnStatus
}

/** De vier vaste kolommen van elk bord, in weergavevolgorde. */
export const DEFAULT_BOARD_COLUMNS: readonly BoardColumnDefinition[] = [
  { name: 'Backlog', position: 0, status: 'todo' },
  { name: 'Doing', position: 1, status: 'in_progress' },
  { name: 'Waiting', position: 2, status: 'waiting' },
  { name: 'Done', position: 3, status: 'done' },
]

/** Label voor een status; onbekend of leeg valt terug op het eerste label. */
export function statusLabel(status: ColumnStatus | string | null | undefined): string {
  if (status && status in COLUMN_STATUS_LABELS) {
    return COLUMN_STATUS_LABELS[status as ColumnStatus]
  }
  return COLUMN_STATUS_LABELS.todo
}
