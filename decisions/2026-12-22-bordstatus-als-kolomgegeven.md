# 2026-12-22 — Bordstatus als kolomgegeven (`kk_columns.status`), niet als afgeleide van de kolomnaam

## Decision: Elke bordkolom krijgt een `status`-kolom in de database met de waarden `todo` / `in_progress` / `waiting` / `done` (CHECK-constraint, NOT NULL, default `todo`). De kaartstatus wordt uitsluitend afgeleid van de kolom waarin de kaart ligt. Nederlandse labels staan in `src/lib/kanban/status.ts`. Deadline verdwijnt uit interface en types, maar blijft als databasedekolom bestaan.

## Context

Feature 032 breidt de vaste bordstructuur uit van drie naar vier kolommen (Backlog, Doing, Waiting, Done) en vervangt het deadline-veld door een status. De gebruiker koos expliciet: status is read-only, alleen te wijzigen door de kaart te verslepen; deadline verdwijnt alleen uit de interface. Tot nu toe werd "welke kolom is Done" overal bepaald met een case-insensitive naamvergelijking (`ILIKE 'done'` in de RPC's, `name.trim().toLowerCase() === 'done'` in de UI) — een patroon dat in feature 021 al een echte bug veroorzaakte (Done-kolom die nooit inklapte). Zonder vastgelegd besluit zou de nieuwe vierde kolom op drie plekken opnieuw naam-matching toevoegen.

## Alternatives considered

1. **Status puur in de frontend mappen op kolomnaam** — geen migratie, maar dezelfde naamgevoelige logica in bord, command center en kaartdetailvenster, en geen garantie dat de vier kolommen echt vier statussen hebben.
2. **Status als kolom op `kk_cards`** — suggereert een tweede waarheid naast `column_id`; de spec eist juist dat er geen tweede, conflicterende statuswaarde bestaat (FR-006). Bij elke verplaatsing zou de status gesynchroniseerd moeten worden, met drift als resultaat.
3. **Nederlandse labels in de database** — kort, maar koppelt de database aan de UI-taal en maakt check-constraints en queries taalgevoelig.
4. **Deadline-kolom droppen** — onomkeerbaar zonder enig voordeel; 0 van de 159 kaarten had een waarde.

## Reasoning

- Status als kolomgegeven maakt "elke kolom heeft een vaste status" data in plaats van een stringvergelijking, en de kaartstatus is één bestaande join weg (geen extra query, geen extra server action, geen N+1) — dit respecteert de performance-inspanning uit feature 029.
- Machinewaarden in de database + labels in `src/lib/kanban/status.ts` volgt het bestaande patroon van `src/lib/content/ideas.ts` (`statusLabel`); een labelwijziging is dan één regel code.
- `KanbanColumn` en `useKanbanDrag` gaan voor Done-detectie van `name` naar `status === 'done'`, waarmee de case-gevoeligheid structureel verdwijnt (knowledge/kanban R2). De RPC's houden hun eigen `ILIKE 'done'` voor de sterregel; die blijft de bron van waarheid.
- Eén migratie (`028_board_status_columns.sql`) voegt de status toe, backfilled op naam, voegt Waiting toe op positie 2 en hernummert naar 0/1/2/3 — atomair en idempotent, zonder kaarten te verplaatsen (SC-002), in het bewezen patroon van migratie 021.
- Deadline blijft in de database staan (niet-destructief) en verdwijnt uit `Card`-type, selects, formulieren en weergaven. De RPC-parameters `p_deadline` hebben default `NULL`, dus aanroepen zonder die parameter blijven werken — geen RPC-wijziging nodig.

## Trade-offs accepted

- Eén extra kolom in `kk_columns` en een bijbehorende datamigratie; `src/types/database.types.ts` is handgeschreven (geen gegenereerde types), dus de status moet daar met de hand bij.
- Geen `UNIQUE (board_id, status)`: de backfill geeft onbekende kolomnamen de status `todo`, en een unieke constraint zou dan kunnen klappen op data die buiten de app is ontstaan. De vier kolommen blijven een applicatie-invariant.
- `deadline` blijft als dode kolom in de database staan tot iemand hem bewust opruimt; dat is geaccepteerd om de wijziging omkeerbaar te houden.
- De status is niet los te kiezen. Wil de gebruiker later toch een keuzelijst in het detailvenster, dan is dat een nieuwe feature met een eigen server action en regressietest.

## Supersedes

Geen. Bouwt voort op `specs/021-standardize-board-columns` (vaste kolommen, kolom-CRUD verwijderd) en `knowledge/kanban/rules.md` R1/R2.
