# Knockout

Persoonlijke bedrijfscockpit van Jaap: kanbanborden, urenregistratie met omzet, zakelijke kilometers, contentideeën en beheerschermen op eigen Supabase-tabellen. Eén gebruiker, registratie staat dicht.

Live: <https://knockout-jape.netlify.app>. De hoofdbranch is `001-multi-kanban-workspace` (er is geen `main`); Netlify zet elke push daarop live.

**Alles wat nodig is om Knockout opnieuw op te bouwen staat in deze repo**, behalve geheimen en de inhoud van de database. Zie [DEPLOYMENT.md](DEPLOYMENT.md).

## Lokaal draaien

```bash
npm ci
cp .env.example .env.local     # waarden invullen, zie DEPLOYMENT.md
git config core.hooksPath .githooks
npm run dev
```

## Waar staat wat

| Pad | Inhoud |
|---|---|
| `src/` | Next.js 15-app (App Router, server actions) |
| `supabase/migrations/` | Het volledige databaseschema, op volgorde uit te voeren |
| `supabase/verify/`, `scripts/db-rebuild-test.sh` | Proefherbouw van de database en vergelijking met productie |
| `supabase/bootstrap.sql` | Startgegevens na een herbouw |
| `n8n/` | De twee n8n-flows die in Knockout schrijven |
| `design/pixel-art/` | Ontwerp en bronscripts van de pixel-artstijl |
| `tests/e2e/` | Playwright-tests |
| `decisions/` | Genomen besluiten, met alternatieven en redenen |
| `knowledge/` | Bevestigde kennis per domein |
| `specs/` | Specificatie per feature. Historisch: niet bijgewerkt na oplevering |
| `FEATURES.md` | Wat er is gebouwd, nieuwste bovenaan |
| `AGENTS.md` | Werkregels voor AI-agents en mensen |

## Niet in gebruik

Aanwezig in code of database, maar zonder werking in de interface: de time-tracking-componenten, `QuickCaptureWidget`, `StarredSection`, `/team` (placeholder) en de tabellen voor AI-assistenten, kennisbanken en RSS uit de eerste twee migraties.
