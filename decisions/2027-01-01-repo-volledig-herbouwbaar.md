# 2027-01-01: De repo is de enige bron

## Decision
De repo is altijd actueel en zo volledig dat Knockout vanaf GitHub opnieuw op te bouwen is, ook als het Claude-project wordt verwijderd. De werkregel staat in `AGENTS.md`.

## Context
Een proefherbouw van de database vanuit de migraties mislukte op drie punten:
- 009 bevatte een syntaxfout in `kk_reorder_cards` en `kk_reorder_boards`. Productie draaide een verbeterde versie die nooit was teruggezet.
- 013 (`kk_priorities`) was in commit e551a02 leeggemaakt, op de tekst "013" na. Daardoor faalde ook 026.
- Nummer 005 kwam twee keer voor, wat de Supabase CLI niet accepteert.

Verder stond `kk_hour_entries.amount_due` wel in productie en in geen migratie.

## Gevolgen
- 009 en 013 zijn hersteld, `005_list_tables_rpc` heet nu `016_list_tables_rpc`, en 029 legt `amount_due` vast. In 001 is alleen een commentaarregel verplaatst. Aan productie is niets gewijzigd en hoeft niets te gebeuren.
- `scripts/db-rebuild-test.sh` bouwt het schema van nul op en vergelijkt het met de vingerafdruk van productie (kolommen, constraints, indexen, triggers, policies, functies). Rechten (grants) vallen buiten de vergelijking.
- Ontwerpbronnen, n8n-flows en besluiten die alleen in het Claude-project of in n8n stonden, staan nu in de repo.

## Trade-offs accepted
- Gegevens staan niet in de repo: die is openbaar en de database bevat klant- en omzetgegevens. Zie `DEPLOYMENT.md`, hoofdstuk 7.
- De n8n-flows zijn kopieën. Wie een flow in n8n wijzigt, moet het bestand hier ook bijwerken.
