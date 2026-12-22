# Kanban - Knowledge

## Feiten en patronen

- Vaste kolomstructuur per bord: Backlog (position 0), Doing (1), Waiting (2), Done (3) - feature 032 (2026-12-22), uitgebreid van drie naar vier kolommen. Kolom-CRUD (createColumn/updateColumn/deleteColumn/reorderColumns + AddColumnForm) is bewust verwijderd; er bestaat geen applicatiepad meer dat kolommen aanmaakt, hernoemt of verwijdert.
- Elke kolom heeft een vaste status in `kk_columns.status`: `todo` (Backlog), `in_progress` (Doing), `waiting` (Waiting), `done` (Done), met CHECK-constraint. De Nederlandse labels staan in `src/lib/kanban/status.ts`; de database bevat machinewaarden.
- De status is alleen in het kolomhoofd zichtbaar, niet op de kaart: geen statusbadge in het detailvenster, geen status op de tegel, geen statusveld in formulieren (bijstelling na oplevering, 2026-12-22). De gebruiker wil op de kaart zelf geen deadline en geen status.
- Kaarten hebben GEEN eigen statuskolom: de status van een kaart is de status van de kolom waarin hij ligt. Geen sync-logica, geen tweede waarheid, geen drift.
- Done-detectie in de frontend gebeurt nu op status (`column.status === 'done'`), niet meer op naam. De RPC's `kk_move_card`/`kk_move_card_under_parent`/`kk_move_card_to_board` houden hun eigen `ILIKE 'done'` voor de sterregel.
- Done-kolom start altijd ingeklapt (component-local state, geen persistentie). Herladen/hervisit reset naar ingeklapt - bewuste keuze, geen localStorage. Waiting start uitgeklapt.
- Kaart-verlies voorkomen bij kolomwijzigingen: verplaats kaarten vóór kolom-DELETE, in dezelfde transactie. Subtasks moeten de kolom van hun parent volgen (invariant), anders worden ze onzichtbaar (KanbanColumn filtert subtasks per parent-kolom).
- Command-center starred-kanban (feature 022, uitgebreid in 032) leunt op de vaste kolomnamen: kolom-toewijzing via ILIKE op `sourceColumnName`, fallback Backlog. Sinds 032 zijn het vier kolommen; `StarredTargetColumn` is de typespiegel daarvan.
- Deadline is uit de applicatie verdwenen (feature 032): geen typeveld, geen formulier, geen weergave. De databasedekolom `kk_cards.deadline` bestaat nog en wordt niet meer gelezen of geschreven; de RPC-parameters `p_deadline` hebben default `NULL`, dus aanroepen zonder die parameter blijven werken.
- `QuickCaptureWidget` is niet op een route aangesloten (dode component); wijzigingen daarin zijn niet e2e-testbaar en worden op codeniveau gecontroleerd.

## Hypotheses

- Gebruikers missen de mogelijkheid om extra kolommen toe te voegen (Review e.d.) nu de vaste structuur is afgedwongen - tegen 2027 evaluatiepunt: als er herhaalde vragen komen, overweeg een kolom-templates-configuratie i.p.v. vrije CRUD.
- De status wordt in de praktijk als read-only geaccepteerd (feature 032). Komt er een verzoek om de status direct in het detailvenster te kiezen, dan is dat een feature met een eigen server action die de kaart naar de bijbehorende kolom verplaatst - niet een extra kolom op `kk_cards`.
- `kk_cards.deadline` kan na verloop van tijd gedropt worden. Pas als een tweede feature hem ook niet meer nodig heeft en er een backup is, is dat veilig.
