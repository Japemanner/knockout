# Contracten: kolomstatus en kaartstatus

**Feature**: 032-board-status-columns | **Date**: 2026-12-22

Dit project heeft geen publieke HTTP-API. De contracten zijn (a) het databaseschema, (b) de TypeScript-oppervlakken tussen server en client, en (c) wat de gebruiker per scherm ziet.

## 1. Databasecontract

```sql
-- kk_columns.status
ALTER TABLE public.kk_columns
  ADD COLUMN IF NOT EXISTS status text NOT NULL DEFAULT 'todo';

ALTER TABLE public.kk_columns
  DROP CONSTRAINT IF EXISTS kk_columns_status_check;

ALTER TABLE public.kk_columns
  ADD CONSTRAINT kk_columns_status_check
  CHECK (status IN ('todo', 'in_progress', 'waiting', 'done'));

-- vaste combinaties na backfill
-- ('Backlog',  'todo',        0)
-- ('Doing',    'in_progress', 1)
-- ('Waiting',  'waiting',     2)
-- ('Done',     'done',        3)
```

**Contractgaranties**
- `status` is nooit `NULL` en nooit buiten de vier waarden.
- Per bord bestaat elke status precies één keer (applicatie-invariant).
- `kk_cards` krijgt géén statuskolom en géén nieuwe verplichte kolom.
- `kk_cards.deadline` blijft bestaan; de applicatie leest of schrijft hem niet meer.
- Geen wijziging aan RLS-policies, RPC's of grants.

## 2. TypeScript-contracten

### Nieuw: `src/lib/kanban/status.ts`

```ts
export type ColumnStatus = 'todo' | 'in_progress' | 'waiting' | 'done'

export const COLUMN_STATUS_LABELS: Record<ColumnStatus, string> = {
  todo: 'Nog te doen',
  in_progress: 'Onderhanden',
  waiting: 'Wachten op reactie',
  done: 'Gedaan',
}

export const DEFAULT_BOARD_COLUMNS: ReadonlyArray<{
  name: string
  position: number
  status: ColumnStatus
}> = [
  { name: 'Backlog', position: 0, status: 'todo' },
  { name: 'Doing', position: 1, status: 'in_progress' },
  { name: 'Waiting', position: 2, status: 'waiting' },
  { name: 'Done', position: 3, status: 'done' },
]

export function statusLabel(status: ColumnStatus | string | null | undefined): string
// onbekend/leeg → COLUMN_STATUS_LABELS.todo
```

### Gewijzigd: `src/types/database.types.ts`

```ts
export interface KColumn {
  id: string
  board_id: string
  name: string
  status: ColumnStatus          // nieuw
  position: number
  created_at: string
  updated_at: string
}

export interface Card {
  // ...bestaande velden...
  // deadline is verwijderd
}
```

### Gewijzigd: `src/actions/boards.ts`

```ts
// createBoard maakt vier kolommen aan via DEFAULT_BOARD_COLUMNS (naam, positie, status)
```

### Gewijzigd: `src/actions/cards.ts`

```ts
export async function createCardInColumn(data: {
  columnId: string
  title: string
  description?: string
  url?: string
  // deadline verwijderd; RPC-parameter p_deadline wordt niet meer meegestuurd
})
```

### Gewijzigd: `src/actions/starred.ts`

```ts
export type StarredTargetColumn = 'Backlog' | 'Doing' | 'Waiting' | 'Done'
// moveStarredCardByColumn blijft ongewijzigd: zoekt de doelkolom met ilike('name', targetColumn)
```

### Gewijzigd: `src/components/kanban/CardDetailModal.tsx`

```ts
interface CardDetailModalProps {
  card: {
    // ...bestaande velden...
    // deadline verwijderd; status wordt NIET op de kaart getoond
  }
  // ...
}
```

De status staat in het kolomhoofd (`KanbanColumn` / `StarredKanbanColumn`), niet op de kaart. Het detailvenster heeft daarom geen `status`-prop en toont geen statusbadge.

### Gewijzigd: `src/app/(dashboard)/command-center/page.tsx`

```ts
export interface StarredKanbanCard {
  // ...bestaande velden...
  status: ColumnStatus        // nieuw, uit kk_columns!inner(status)
  // deadline verwijderd
}
```

## 3. UI-contract

| Scherm | Wat de gebruiker ziet | Wat er niet meer is |
|--------|------------------------|----------------------|
| Bord (`/boards/<id>`) | vier kolommen in vaste volgorde; onder de kolomnaam het statuslabel; kaartteller | deadline-datum op kaarttegels en subtaakregels |
| Kaartdetailvenster | geen deadline, geen status (de status staat in het kolomhoofd) | "Deadline"-label, datuminput, statusbadge |
| Command center (`/command-center`) | vier kolommen (Backlog, Doing, Waiting, Done) met statuslabel, kaart in de kolom van het bronbord | deadline-datum op de kaart |
| Snel vastleggen (`QuickCaptureWidget`) | titel, omschrijving, URL | deadline-veld en kalendericoon |

**Toegankelijkheid**
- Het kolomhoofd blijft een knop met `aria-expanded` en `aria-label="{naam} uitklappen|inklappen"` (bestaand patroon; tests leunen erop).
- De statuslabels in het kolomhoofd hebben `data-testid="column-status"`; de kolom zelf heeft `data-column-status` met de machinewaarde, zodat tests op tekst én op status kunnen asserten.
- Er komt geen nieuwe interactieve bediening bij: status is niet klikbaar of selecteerbaar.

## 4. Acceptatie-koppeling

| Contract | Spec-eis |
|----------|----------|
| Vier kolommen met vaste status | FR-001, FR-003, FR-004, US1 |
| `status` NOT NULL + CHECK | FR-003, FR-006 |
| Deadline weg uit types/selects/UI | FR-007, FR-009, FR-010, FR-018 |
| Status read-only, alleen in het kolomhoofd | FR-008, FR-019, US2 |
| Status volgt kolom bij slepen | FR-012, FR-016, US2, US3 |
| Command center vier kolommen | FR-013, US3 |
| Done-regel ongewijzigd | FR-014 |
| Done ingeklapt, Waiting uitgeklapt | FR-015 |
