# Data Model: Vier vaste bordkolommen met statusveld

**Feature**: 032-board-status-columns | **Date**: 2026-12-22

## Overzicht

```
kk_boards 1 ──< kk_columns 1 ──< kk_cards
                   │                 │
                   └── status        └── parent_id (subtaak → kaart)
```

De status is een eigenschap van de kolom. Een kaart heeft géén eigen statusveld: de status van een kaart is de status van de kolom waarin hij ligt.

## Entiteit: Kolom (`kk_columns`)

| Veld | Type | Verplicht | Regel |
|------|------|-----------|-------|
| `id` | uuid | ja | primary key, default `gen_random_uuid()` |
| `board_id` | uuid | ja | FK → `kk_boards.id`, cascade delete |
| `name` | text | ja | vast: `Backlog`, `Doing`, `Waiting`, `Done` |
| `status` | text | ja | **nieuw**; CHECK `status IN ('todo','in_progress','waiting','done')`, default `'todo'` |
| `position` | integer | ja | `0` = Backlog, `1` = Doing, `2` = Waiting, `3` = Done |
| `created_at` | timestamptz | nee | default `now()` |
| `updated_at` | timestamptz | nee | default `now()` |

**Vaste combinaties (invariant, bewaakt door de applicatie omdat kolom-CRUD ontbreekt):**

| Naam | Position | Status (opslag) | Label (UI) |
|------|----------|-----------------|------------|
| Backlog | 0 | `todo` | Nog te doen |
| Doing | 1 | `in_progress` | Onderhanden |
| Waiting | 2 | `waiting` | Wachten op reactie |
| Done | 3 | `done` | Gedaan |

**Waarom geen `UNIQUE (board_id, status)`**: de backfill geeft onbekende kolomnamen (zouden na migratie 021 niet meer mogen bestaan) de status `todo`. Een unieke constraint zou die migratie kunnen laten klappen op data die buiten de app is ontstaan. De vier kolommen zijn een applicatie-invariant; de database bewaakt alleen de geldigheid van de statuswaarde.

## Entiteit: Kaart (`kk_cards`)

| Veld | Type | Verplicht | Wijziging in deze feature |
|------|------|-----------|---------------------------|
| `id` | uuid | ja | — |
| `column_id` | uuid | ja | — (bepaalt de status) |
| `parent_id` | uuid | nee | — (subtaak hangt in dezelfde kolom als de moederkaart) |
| `title` | text | ja | — |
| `description` | text | nee | — |
| `url` | text | nee | — |
| `is_starred` | boolean | nee | — (Done-regel: ster uit bij Done) |
| `is_archived` | boolean | nee | — |
| `position` | integer | ja | — |
| `deadline` | timestamptz | nee | **blijft in de database**, verdwijnt uit type, selects, formulieren en weergaven |
| `created_at` / `updated_at` | timestamptz | nee | — |

## Afgeleide waarde: kaartstatus

```
status(kaart) = status(kolom waarin kaart.column_id wijst)
```

- Geen opslag, geen tweede kolom, geen sync-logica.
- Subtaak: erft de kolom van de moederkaart (bestaande invariant uit migratie 021) en dus dezelfde status.
- Gearchiveerde kaarten houden hun kolom en status, maar worden niet als losse kaart getoond.

## Toegestane transities

| Van | Naar | Trigger | Gevolg voor status |
|-----|------|---------|--------------------|
| Backlog | Doing / Waiting / Done | slepen op bord of command center | status wordt die van de doelkolom |
| Doing | Backlog / Waiting / Done | idem | idem |
| Waiting | Backlog / Doing / Done | idem | idem |
| Done | Backlog / Doing / Waiting | idem | idem; ster blijft uit (Done-regel is eenmalig, geen her-activatie) |
| Willekeurig | Done | idem | status `done` + `is_starred = false` (RPC-regel) |
| Kolom → subtaak-zone | — | kaart onder moederkaart slepen | status wordt die van de moederkaart |
| Bord A → Bord B | — | kaart naar bord-switcher slepen | status wordt die van de eerste kolom van bord B (Backlog) |

**Niet toegestaan**: status los wijzigen. Er is geen server action, formulier of knop die `kk_columns.status` of een kaartstatus schrijft — alleen de migratie zet de kolomstatus.

## Validatieregels

1. `kk_columns.status` valt binnen de vier waarden (database CHECK).
2. Elk bord heeft precies vier kolommen met de namen en posities uit de tabel hierboven (applicatie-invariant; `createBoard` en migratie 028 bewaken dit).
3. Bij een onbekende of ontbrekende status in de UI valt de weergave terug op het label van `todo` — nooit op een lege cel of een crash.
4. Een kaart verwijst altijd naar een bestaande kolom; RLS beperkt zichtbaarheid tot de eigen borden.
5. `deadline` wordt door de applicatie niet meer gelezen of geschreven; de RPC-parameters `p_deadline` blijven bestaan met default `NULL`.

## Migratie-impact (samengevat)

| Stap | Effect | Kaartverlies |
|------|--------|--------------|
| `status` toevoegen aan `kk_columns` | 24 bestaande kolommen krijgen een waarde | nee |
| Backfill op naam | Backlog→todo, Doing→in_progress, Done→done | nee |
| Waiting invoegen (positie 2) | 8 nieuwe kolommen, leeg | nee |
| Posities hernummeren | Backlog 0, Doing 1, Waiting 2, Done 3 | nee |
| Deadline | geen databasewijziging | nee |
