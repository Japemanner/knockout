# Research: Vier vaste bordkolommen met statusveld

**Feature**: 032-board-status-columns | **Date**: 2026-12-22

Alle onbekenden uit Technical Context zijn hier beslecht. Elke keuze noemt het alternatief dat is afgevallen en waarom.

## R1 — Waar leeft de status: kolomgegeven in de database of afgeleide van de kolomnaam?

**Decision**: `kk_columns.status` wordt een echte kolom in de database (text met CHECK-constraint), gevuld met machinewaarden `todo`, `in_progress`, `waiting`, `done`.

**Rationale**: "Elke kolom heeft een vaste status" is dan data in plaats van een stringvergelijking op de kolomnaam. De kaartstatus is daarmee één join weg en kan niet driften. Het sluit ook aan op `knowledge/kanban/rules.md` R2: naamgebaseerde detectie was de bron van een echte bug (Done-kolom die nooit inklapte).

**Alternatives considered**:
- *Status puur in de frontend mappen op kolomnaam* — geen migratie, maar dezelfde naamgevoelige logica op drie plekken (bord, command center, modal) en geen enkele garantie dat de vier kolommen echt vier statussen hebben.
- *Status als kolom op `kk_cards`* — simuleert een tweede waarheid naast `column_id`; de spec eist expliciet dat er geen tweede, conflicterende statuswaarde bestaat (FR-006). Afgevallen.

## R2 — Machinewaarden of Nederlandse labels in de database?

**Decision**: database houdt `todo` / `in_progress` / `waiting` / `done`; de Nederlandse labels (`Nog te doen`, `Onderhanden`, `Wachten op reactie`, `Gedaan`) staan in `src/lib/kanban/status.ts`.

**Rationale**: de rest van de database is Engelstalig en UI-labels horen in de UI-laag, net als bij `src/lib/content/ideas.ts` (`statusLabel`). Een latere labelwijziging wordt dan één regel code in plaats van een datamigratie.

**Alternatives considered**: Nederlandse waarden in de database — kort maar koppelt de database aan de UI-taal en maakt check-constraints en queries onnodig taalgevoelig.

## R3 — Hoe komt de status bij de kaart in de UI?

**Decision**: de status reist mee met de kolom. Bordpagina: `kk_columns(*)` levert `status` al mee, dus `KanbanColumn` krijgt `column.status`. Kaartdetailvenster krijgt één expliciete prop `status: ColumnStatus` die de aanroeper uit de kolom van de kaart resolveert. Command center: de bestaande nested select krijgt `kk_columns!inner(id, name, position, status, ...)` en `StarredKanbanCard` krijgt een `status`-veld.

**Rationale**: geen extra query, geen extra server action en geen client-side naamlookup. Het bestaande querypatroon (board → columns → cards in twee parallelle queries) blijft intact, wat de performance-eis uit feature 029 respecteert.

**Alternatives considered**: status per kaart meesturen in de cards-select (`kk_columns!inner(status)` op `kk_cards`) — werkt, maar voegt een redundante join toe aan een query die de kolommen toch al ophaalt.

## R4 — Wat gebeurt er met het deadline-veld?

**Decision**: deadline verdwijnt uit `Card`-type, uit alle selects, formulieren en kaartweergaven. De databasedekolom `kk_cards.deadline` blijft bestaan en wordt niet gedropt.

**Rationale**: de gebruiker koos "alleen uit de interface". Niet-destructief, en de kolom is met 0 gevulde waarden toch al leeg. De RPC's `kk_create_card_in_column` en `kk_create_card_in_inbox` hebben `p_deadline` als optional parameter met default `NULL`, dus aanroepen zonder die parameter blijven werken — er is geen RPC-wijziging nodig.

**Alternatives considered**:
- *Kolom droppen* — onomkeerbaar en levert geen enkel voordeel op zolang niemand de waarde gebruikt.
- *Deadline behouden als verborgen veld* — dode code en een type dat een eigenschap belooft die de UI niet meer toont.

## R5 — Migratiestrategie voor bestaande borden

**Decision**: één migratie `supabase/migrations/028_board_status_columns.sql` in een `DO`-blok per bord:
1. `status`-kolom toevoegen aan `kk_columns` (text, default `'todo'`, CHECK op de vier waarden, `NOT NULL`).
2. Bestaande kolommen backfillen op naam, case-insensitive: `backlog→todo`, `doing→in_progress`, `done→done`.
3. Ontbrekende Waiting-kolom invoegen (positie 2) — alleen als die nog niet bestaat.
4. Posities hernormaliseren op naam: Backlog 0, Doing 1, Waiting 2, Done 3.
5. Onbekende kolomnamen (zouden er niet moeten zijn na 021) krijgen `status = 'todo'` en blijven staan; geen kaart wordt verplaatst.

**Rationale**: bouwt voort op het bewezen patroon van migratie 021 (atomair `DO`-blok, idempotent, geen kaartverlies). Stap 3 vóór stap 4 voorkomt een tussenstand met dubbele posities. Er worden bewust géén kaarten verplaatst: de spec eist dat elke kaart in zijn kolom blijft (SC-002).

**Alternatives considered**:
- *Waiting achteraan plaatsen (positie 3) en Done op 2 laten* — goedkoper, maar dan staat Waiting visueel na Done en klopt de door de gebruiker gevraagde volgorde niet.
- *Kolommen droppen en opnieuw aanmaken* — zou kaarten meenemen in een cascade of verweesde `column_id`'s opleveren. Afgevallen.

## R6 — Command center: van drie naar vier kolommen

**Decision**: `StarredTargetColumn` wordt `'Backlog' | 'Doing' | 'Waiting' | 'Done'`; `mapToCcColumn` mapt `waiting` naar `'Waiting'` (fallback blijft Backlog); `COLUMN_NAMES` en de gegroepeerde record krijgen vier sleutels.

**Rationale**: het command center is een tweede weergave van dezelfde kaarten, dus een kaart in Waiting moet daar ook in Waiting staan (FR-013, SC-006). De bestaande `moveStarredCardByColumn` zoekt de doelkolom met `ilike('name', targetColumn)` en werkt daarmee automatisch voor Waiting — geen wijziging nodig in die server action.

**Alternatives considered**: Waiting in het command center bij Doing of Done voegen — verbergt werk dat op een reactie wacht en breekt SC-006.

## R7 — Done-detectie in de UI

**Decision**: `KanbanColumn` bepaalt de initiële inklapstand met `column.status === 'done'` in plaats van `column.name.trim().toLowerCase() === 'done'`. In `useKanbanDrag` wordt `isDoneColumn` bepaald met de status van de doelkolom.

**Rationale**: status is nu een enum-achtige waarde, dus de case-gevoeligheid die in feature 021 een bug veroorzaakte verdwijnt structureel. De RPC's blijven hun eigen `ILIKE 'done'`-regel houden; die is de bron van waarheid voor de sterregel (FR-014).

**Alternatives considered**: naamvergelijking laten staan en de status alleen voor weergave gebruiken — dan blijven twee mechanismen naast elkaar bestaan.

## R8 — Teststrategie

**Decision**:
- Nieuwe spec `tests/e2e/board-status-field.spec.ts`: vier kolommen met statustekst, status in het kaartdetailvenster, geen deadline-veld in het detailvenster, geen deadline in snel vastleggen, status verandert mee bij slepen en blijft na herladen.
- Vier bestaande specs bijwerken waar ze exact drie kolommen of `Backlog/Doing/Done` asserten: `board-standard-columns.spec.ts`, `command-center-kanban.spec.ts`, `kanban.spec.ts`, `regression.spec.ts`.
- Elke test houdt de bestaande `skipIfNotLoggedIn`-guard en controleert data-correctheid (gerenderde waarden), niet alleen of een element bestaat.

**Rationale**: AGENTS.md §Regression Test Rule is van toepassing: er wijzigen Supabase-queries (command-center select), server actions (`createBoard`) en een datamigratie. Zonder bijgewerkte specs faalt de suite op verouderde aannames in plaats van op echte regressies.

**Alternatives considered**: oude specs laten staan en alleen nieuwe toevoegen — dan blijft de suite rood op een bewuste gedragswijziging.

## R9 — Nieuwe dependencies?

**Decision**: geen.

**Rationale**: status is tekst met een vaste mapping; er is geen state-machinebibliotheek, enum-generator of schema-validatielaag nodig. `knowledge`-conventie: geen onnodige dependencies.

**Alternatives considered**: `zod` voor de statusvalidatie — de CHECK-constraint in de database en de TypeScript-union dekken dit al af.
