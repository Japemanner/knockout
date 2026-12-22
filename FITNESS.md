# Fitness Check — 032-board-status-columns

**Feature**: Vier vaste bordkolommen met een statusveld per kaart
**Datum**: 2026-12-22
**Status**: PASS — tsc, build, fitness-check en de volledige suite zijn groen; migratie 028 is uitgevoerd en post-gecontroleerd. Snyk SAST/SCA niet uitgevoerd (MCP niet beschikbaar in deze sessie).

---

## Uitgevoerde checks

| Check | Resultaat | Observatie |
|-------|-----------|------------|
| F-01 RLS (Supabase MCP) | PASS | 0 tabellen zonder RLS in `public`; `kk_boards`/`kk_columns`/`kk_cards` rowsecurity = true na de migratie. Nieuwe kolom erft de tabelpolicy; geen policy gewijzigd. |
| F-02 Geen secrets in client | PASS | Geen nieuwe env-variabelen of secrets. |
| F-03 Supabase client instances | WARN | Heuristiek telt 27 `createClient()` (pre-existing); geen nieuwe client toegevoegd. |
| F-04 PKCE flow | PASS | Onveranderd (`@supabase/ssr` default). |
| F-05 Netlify config | PASS | Onveranderd. |
| F-06 TypeScript strict | PASS | `strict: true` ongewijzigd. |
| F-07 TypeScript compileert | PASS | `npx tsc --noEmit` — 0 errors; `npm run build` slaagt. |
| F-08 Geen unjustified `any` | PASS | Geen nieuwe `any`; status als expliciete union `ColumnStatus`. |
| F-09 Geen admin client | PASS | Geen service-role in de gewijzigde bestanden. |
| F-10 Storage buckets | SKIP | Storage niet geraakt. |
| F-11 Geen waitForTimeout in tests | PASS | Nieuwe spec gebruikt `expect(...).toBeVisible({ timeout })` en `networkidle`, geen sleeps. |
| F-12 .env.local in .gitignore | PASS | Onveranderd; `.env.*.local` toegevoegd. |
| F-13 .env.example bestaat | PASS | Onveranderd. |
| F-14 Geen DOM-manipulatie | PASS | Alleen React-props en klassen. |
| F-15 Conventional commits | WARN | 2 van de laatste 5 commits zijn merge-commits (pre-existing); de feature-commit volgt de conventie. |
| F-16 Snyk SAST | SKIP | Snyk MCP niet beschikbaar. |
| F-17 Snyk SCA | SKIP | `package.json` ongewijzigd, geen nieuwe dependencies. |
| F-18 Commit-msg hook | SKIP | Wordt bij de commit afgedwongen. |

**Tests**: volledige suite `npx playwright test` — 171 passed / 99 skipped / 0 failed. Nieuwe spec `board-status-field.spec.ts`; vier bestaande specs bijgewerkt naar vier kolommen. Login-gated tests slaan over zonder sessie (bestaand patroon).

**Bijstelling na oplevering (2026-12-22)**: de statusbadge is uit het kaartdetailvenster verwijderd — de gebruiker wil op de kaart zelf geen deadline én geen status. De status blijft alleen in het kolomhoofd zichtbaar. `CardDetailModal` heeft daardoor geen `status`-prop meer; `tsc`, `npm run build` en de specs `board-status-field`/`board-standard-columns` zijn opnieuw groen.

**Migratie**: `supabase/migrations/028_board_status_columns.sql` uitgevoerd via Supabase MCP `apply_migration`. Post-checks: 8 borden, 32 kolommen, 159 kaarten (ongewijzigd), 0 ongeldige statussen, 0 borden zonder Waiting, 0 borden zonder vier kolommen, per bord `Backlog:todo@0, Doing:in_progress@1, Waiting:waiting@2, Done:done@3`.

---

# Fitness Check — fix-crud-gequote-kolomnamen

**Feature**: fix CRUD opslaan bij gequote kolomnamen
**Datum**: 2026-11-30
**Status**: PASS — lokale checks groen; geen migratie, geen nieuwe dependencies. Snyk SAST/SCA niet uitgevoerd (MCP niet beschikbaar in deze sessie).

---

## Uitgevoerde checks

| Check | Resultaat | Observatie |
|-------|-----------|------------|
| F-01 RLS (Supabase MCP) | PASS | Geen schemawijziging; tijdelijke testtabel `zz_ident_test` is direct weer gedropt. |
| F-02 Geen secrets in client | PASS | Alleen bestaande env-waarden gebruikt. |
| F-03 Supabase client instances | WARN | Heuristiek telt 27 (pre-existing); geen nieuwe client. |
| F-04 PKCE flow | PASS | Onveranderd. |
| F-05 Netlify config | PASS | Onveranderd. |
| F-06 TypeScript strict | PASS | Onveranderd. |
| F-07 TypeScript compileert | PASS | `npx tsc --noEmit` — 0 errors. |
| F-08 Geen unjustified `any` | PASS | Geen nieuwe `any`; alleen twee pure helpers toegevoegd. |
| F-09 Geen admin client | PASS | Bestaand service-role-patroon in `local-db.ts` ongewijzigd. |
| F-10 Storage buckets | PASS | Geen Storage geraakt. |
| F-11 Geen waitForTimeout in tests | PASS | Nieuwe tests zijn pure logicatests. |
| F-12 .env.local in .gitignore | PASS | Onveranderd. |
| F-13 .env.example bestaat | PASS | Onveranderd. |
| F-14 Geen DOM-manipulatie | PASS | Alleen server-side validatie aangepast. |
| F-15 Conventional commits | PASS | Laatste 5 commits volgen de conventie. |
| F-16 Snyk SAST | SKIP | Snyk MCP niet beschikbaar; wijziging beperkt zich tot identifier-validatie. |
| F-17 Snyk SCA | SKIP | `package.json` ongewijzigd. |
| F-18 Commit-msg hook | SKIP | Wordt bij de commit afgedwongen. |

**Tests**: `npx playwright test tests/e2e/auth-header-spoof.spec.ts` — 5/5 groen. Live PostgREST-verificatie (insert/update/delete met kolommen `"factuur gemaakt"` en `"btw %"`) geslaagd op een tijdelijke tabel.

---

# Fitness Check — 030-content-ideas-type-filter

**Feature**: 030-content-ideas-type-filter
**Datum**: 2026-11-13
**Status**: SHIP mits de login-gated E2E en de Snyk-checks nog worden uitgevoerd; logicatests, tsc, eslint, build, de volledige suite en de F-01 RLS-controle zijn groen. Geen migratie.

---

## Uitgevoerde checks

| Check | Resultaat | Observatie |
|-------|-----------|------------|
| F-01 RLS (Supabase MCP) | PASS | `pg_tables.rowsecurity = true` op `kk_content_posts` en `kk_content_pillars` (project `ythjnatklbnjtvvgpwlr`). Geen nieuwe tabel, kolom of policy. |
| F-02 Geen secrets in client | PASS | Geen nieuwe env-waarden; geen service-role in clientcode. |
| F-03 Supabase client instances | WARN | Heuristiek telt 26× createClient (pre-existing). Nieuwe code hergebruikt `usePosts()`/`usePillars()`; geen nieuwe client. |
| F-04 PKCE flow | PASS | Onveranderd. |
| F-05 Netlify config | PASS | Onveranderd. |
| F-06 TypeScript strict | PASS | Onveranderd. |
| F-07 TypeScript compileert | PASS | `npx tsc --noEmit` — 0 errors. |
| F-08 Geen unjustified `any` | PASS | Geen nieuwe `any`; `IdeaFilterBar` en de helpers zijn volledig getypeerd. |
| F-09 Geen admin client | PASS | Alleen bestaande user-scoped data onder RLS. |
| F-10 Storage buckets | SKIP | Geen Storage in deze feature; MCP niet beschikbaar. |
| F-11 Geen waitForTimeout in tests | PASS | Nieuwe tests gebruiken geen `waitForTimeout`. |
| F-12 .env.local in .gitignore | PASS | Onveranderd. |
| F-13 .env.example bestaat | PASS | Onveranderd. |
| F-14 Geen DOM-manipulatie | PASS | Alleen React-state/props; geen directe DOM-calls. |
| F-15 Conventional commits | PASS | Laatste 5 commits volgen de conventie. |
| F-16 Snyk SAST | SKIP | Snyk MCP niet beschikbaar in deze sessie; geen nieuwe dependencies of auth-code. |
| F-17 Snyk SCA | SKIP | Geen nieuwe dependencies; `package.json` ongewijzigd. Snyk MCP niet beschikbaar. |
| F-18 Commit-msg hook | SKIP | Wordt bij de commit afgedwongen; de feature-commit volgt de conventie. |

**Lokale fitness-run** (2026-11-13T15:27Z): FAIL:0 WARN:1 PASS:12 SKIP:5 — 0 blocking. De warn is de pre-existing F-03 createClient-telling; de skips zijn MCP- of hook-afhankelijk. De F-01 RLS-controle is daarnaast handmatig via de Supabase MCP uitgevoerd en geslaagd.

## Architectuur-conformiteit

- [x] Geen nieuwe dependencies — hergebruik bestaande shadcn/ui, lucide-react, Tailwind en React Query
- [x] Geen nieuwe query, serveractie, RPC, migratie of schemawijziging
- [x] Filter is een afgeleide view op de bestaande `usePosts()`/`usePillars()`-data; `countIdeasByPillar` blijft de enige telbron
- [x] Bestaande React Query-cache-updates (`setQueryData` + invalidatie) zorgen voor directe actualiteit
- [x] Pijplijn volledig verwijderd: component, helpers, testids en tests
- [x] Pure filterlogica (`IdeaFilter`, `buildIdeaFilterOptions`, `matchesIdeaFilter`, `filterIdeas`, `resolveIdeaFilter`, `ideaFilterLabel`) deelt de regel met de UI
- [x] Regressietests: 28 logicatests groen; 20 content-E2E-tests login-gated
- [x] RLS en bestaande data ongemoeid; geen destructieve operatie

## Tests

- `tests/e2e/content-ideas-logic.spec.ts`: 28/28 groen — bestaande 21 + 7 nieuwe tests voor filteropties, filtering, fallback en labels; pijplijntests verwijderd.
- `tests/e2e/content-ideas.spec.ts`: 20 tests geschreven; in deze omgeving 20 skipped wegens geen login-sessie (bestaand skip-patroon). Met een sessie worden de filterbalk, tellingen, beschrijvingsstrook, fallback, actualiteit, mobiel/toetsenbord en foutstaten uitgevoerd.
- `npx tsc --noEmit`: 0 errors.
- `npx eslint src/ --max-warnings 0`: 0 warnings/errors.
- `npm run build`: geslaagd; `/content` 12.5 kB.
- Volledige Playwright-suite (2026-11-13): 147 passed / 88 skipped (login-gated) / 0 failed.

---

# Fitness Check — 028-content-ideas-pipeline

**Feature**: 028-content-ideas-pipeline
**Datum**: 2026-11-04
**Status**: SHIP mits de login-gated E2E en de Supabase/Snyk MCP-checks nog worden uitgevoerd; logicatests, tsc, lint, build en de volledige suite zijn groen. Geen migratie.

---

## Uitgevoerde checks

| Check | Resultaat | Observatie |
|-------|-----------|------------|
| F-01 RLS (Supabase MCP) | SKIP | Supabase MCP niet beschikbaar in deze sessie. Geen nieuwe tabel, kolom of policy; bestaande RLS op `kk_content_posts`/`kk_content_pillars` blijft ongewijzigd. |
| F-02 Geen secrets in client | PASS | Geen nieuwe env-waarden; geen service-role in clientcode. |
| F-03 Supabase client instances | WARN | Heuristiek telt 25× createClient (pre-existing). Nieuwe code hergebruikt `usePosts()`; geen nieuwe client. |
| F-04 PKCE flow | PASS | Onveranderd. |
| F-05 Netlify config | PASS | Onveranderd. |
| F-06 TypeScript strict | PASS | Onveranderd. |
| F-07 TypeScript compileert | PASS | `npx tsc --noEmit` — 0 errors. |
| F-08 Geen unjustified `any` | PASS | Geen nieuwe `any`; `PipelineBlock` en de helpers zijn volledig getypeerd. |
| F-09 Geen admin client | PASS | Alleen bestaande user-scoped data onder RLS. |
| F-10 Storage buckets | SKIP | Geen Storage in deze feature; MCP niet beschikbaar. |
| F-11 Geen waitForTimeout in tests | PASS | Nieuwe tests gebruiken geen `waitForTimeout`. |
| F-12 .env.local in .gitignore | PASS | Onveranderd. |
| F-13 .env.example bestaat | PASS | Onveranderd. |
| F-14 Geen DOM-manipulatie | PASS | Alleen React-state/props; geen directe DOM-calls. |
| F-15 Conventional commits | WARN | 2 van de laatste 5 commits wijken af (pre-existing). De feature-commit is conventioneel. |
| F-16 Snyk SAST | SKIP | Snyk MCP niet beschikbaar in deze sessie; geen nieuwe dependencies of auth-code. |
| F-17 Snyk SCA | SKIP | Geen nieuwe dependencies; `package.json` ongewijzigd. Snyk MCP niet beschikbaar. |
| F-18 Commit-msg hook | PASS | Feature-commit `feat(content): pijplijnblok met niet-live ideeën` volgt de conventie; hook wordt bij commit afgedwongen. |

**Lokale fitness-run** (2026-11-04): FAIL:0 WARN:2 PASS:11 SKIP:5 — 0 blocking. Warns zijn pre-existing (F-03 createClient-telling, F-15 historisch commitformaat). Skips zijn MCP- of hook-afhankelijk.

## Architectuur-conformiteit

- [x] Geen nieuwe dependencies — hergebruik bestaande shadcn/ui, lucide-react en React Query
- [x] Geen nieuwe query, serveractie, RPC, migratie of schemawijziging
- [x] Pijplijn is een afgeleide view op de bestaande `usePosts()`-data; geen tweede bron van waarheid
- [x] Bestaande React Query-cache-updates (`setQueryData` + invalidatie) zorgen voor directe actualiteit
- [x] Live-ideeën uitgesloten; volledige lijst en overzicht ongewijzigd
- [x] Pure selectie en staatmatrix (`isPipelineStatus`, `selectPipelinePosts`, `pipelineViewState`) delen de regel met de UI
- [x] Regressietests: 30 logicatests groen; 17 content-E2E-tests login-gated
- [x] RLS en bestaande data ongemoeid; geen destructieve operatie

## Tests

- `tests/e2e/content-ideas-logic.spec.ts`: 30/30 groen — bestaande 21 + 9 nieuwe tests voor selectie en staatmatrix.
- `tests/e2e/content-ideas.spec.ts`: 17 tests geschreven; in deze omgeving 17 skipped wegens geen login-sessie (bestaand skip-patroon). Met een sessie worden het blok, de live-uitsluiting, de directe updates, de staten, mobiel/toetsenbord en de lange titel uitgevoerd.
- `npx tsc --noEmit`: 0 errors.
- `npm run lint`: 0 warnings/errors.
- `npm run build`: geslaagd; `/content` 11.5 kB.
- Volledige Playwright-suite (2026-11-04): 146 passed / 84 skipped (login-gated) / 0 failed.

---

# Fitness Check — 026-content-ideas-views

**Feature**: 026-content-ideas-views
**Datum**: 2026-11-03
**Status**: SHIP — migratie 025 is via Supabase MCP toegepast; constraint en pillar-DELETE-policy weg, index bestaat, RLS aan. E2E met login nog uitvoeren; logicatests, tsc, eslint en build zijn groen.

---

## Uitgevoerde checks

| Check | Resultaat | Observatie |
|-------|-----------|------------|
| F-01 RLS (Supabase MCP) | PASS | `pg_class.relrowsecurity = true` op `kk_content_posts`, `kk_content_pillars` en `kk_content_slots`; `kk_content_posts_datetime_required` en de pillar-DELETE-policy bestaan niet meer; `idx_kk_content_posts_user_created` bestaat. |
| F-02 Geen secrets in client | PASS | Geen nieuwe env-waarden; actions gebruiken `getAuthenticatedClient()`. |
| F-03 Supabase client instances | WARN | Heuristiek telt 25× createClient (pre-existing). Nieuwe code hergebruikt de bestaande browser/server-clients. |
| F-04 PKCE flow | PASS | Onveranderd. |
| F-05 Netlify config | PASS | Onveranderd. |
| F-06 TypeScript strict | PASS | Onveranderd. |
| F-07 TypeScript compileert | PASS | `npx tsc --noEmit` — 0 errors. |
| F-08 Geen unjustified `any` | PASS | Geen nieuwe `any`; bestaande `UntypedClient`-annotatie in `queries.ts` blijft geannoteerd. |
| F-09 Geen admin client | PASS | Alleen user-scoped acties onder RLS. |
| F-10 Storage buckets | SKIP | Geen storage in deze feature. |
| F-11 Geen waitForTimeout in tests | PASS | Nieuwe tests gebruiken geen waitForTimeout. |
| F-12 .env.local in .gitignore | PASS | Onveranderd. |
| F-13 .env.example bestaat | PASS | Onveranderd. |
| F-14 Geen DOM-manipulatie | PASS | Tabfocus via React-refs; geen directe DOM-calls. |
| F-15 Conventional commits | WARN | Feature-commit `feat(content): …` is conventioneel; 1 historische commit in de laatste 5 wijkt af (pre-existing). |
| F-16 Snyk SAST | SKIP | Snyk MCP niet beschikbaar in deze sessie. |
| F-17 Snyk SCA | SKIP | Geen nieuwe dependencies; package.json ongewijzigd. |
| F-18 Commit-msg hook | PASS | `feat(content): ideeënbank met twee views en overzicht per soort` geaccepteerd. |

**Lokale fitness-run** (2026-11-03): FAIL:0 WARN:2 PASS:11 SKIP:5 — 0 blocking. Warns zijn pre-existing (F-03 createClient-telling, F-15 historisch commit-formaat).

## Architectuur-conformiteit

- [x] Geen nieuwe dependencies — hergebruik bestaande shadcn/ui, lucide-react, React Query en `getAuthenticatedClient`
- [x] Niet-destructieve migratie: alleen constraint/policy/index; geen kolommen of rijen verwijderd
- [x] RLS op alle content-tabellen; pillar-DELETE-policy verwijderd zodat archiveren de enige weg is
- [x] `buildPostWritePayload` whitelist voorkomt schrijfacties op legacy-kolommen
- [x] SSR-prefetch + browser-reads + React Query-invalidatie; geen `revalidatePath`
- [x] Supabase-paginering in batches van 1.000 voor lijst en tellingen
- [x] Datumlabel met vaste `Europe/Amsterdam`-tijdzone tegen hydration-mismatch
- [x] Regressietests: 21 logicatests groen; 11 E2E-tests login-gated

## Tests

- `tests/e2e/content-ideas-logic.spec.ts` (nieuw): 21/21 groen — tellingen, statusregels, whitelist, tekst en datumlabel.
- `tests/e2e/content-ideas.spec.ts` (nieuw): 11 tests geschreven; zonder login-sessie overgeslagen (bestaand skip-patroon).
- `npx tsc --noEmit`: 0 errors.
- `npx eslint src/ --max-warnings 0`: 0 warnings.
- `npm run build`: geslaagd (content-route 10.8 kB, 19/19 statische pagina's).
- Volledige Playwright-suite (2026-11-03): 137 passed / 75 skipped (login-gated) / 0 failed. De nieuwe content-E2E dekt opslaan+reload, tellingen, soortenbeheer, status zonder datum/tijd, bevestigingen, retry, mobiel 375 px en de legacy-fixture; met een login-sessie worden die 11 tests uitgevoerd in plaats van overgeslagen.

---

# Fitness Check — 025-crud-categorie-sync

**Feature**: 025-crud-categorie-sync
**Datum**: 2026-10-29
**Status**: SHIP mits migratie 024_crud_categories.sql eerst handmatig in de Supabase SQL Editor wordt gedraaid (vastgestelde werkwijze; F-01 RLS-check draait dan mee). Tot die tijd degradeert de /crud-pagina gracieel: categorieën-query levert lege lijst (PostgREST-error genegeerd), tabrij toont alleen "Alle" + "+"-knop (aanmaak faalt met Supabase-fout).

---

## Uitgevoerde checks

| Check | Resultaat | Observatie |
|-------|-----------|------------|
| F-01 RLS (Supabase MCP) | SKIP | MCP niet verbonden in deze sessie. Migratie `024_crud_categories.sql` zet RLS aan met vier `user_id = auth.uid()`-policies (003-patroon). Post-check via SQL Editor: `select tablename, rowsecurity from pg_tables where tablename = 'kk_crud_categories'` — verwacht `rowsecurity = true`. |
| F-02 Geen secrets in client | PASS | Geen nieuwe env-waarden; sync-action gebruikt `getAuthenticatedClient()` en de bestaande SECURITY DEFINER-RPC's (besluit 2026-07-23). |
| F-03 Supabase client instances | WARN | Heuristiek telt 25× createClient (pre-existing). Nieuwe code hergebruikt uitsluitend `getAuthenticatedClient()` in actions en de server-client in de page — geen tweede instantie. |
| F-04 PKCE flow | PASS | Onveranderd — geen auth-wijziging. |
| F-05 Netlify config | PASS | Onveranderd. |
| F-06 TypeScript strict | PASS | `"strict": true` onveranderd. |
| F-07 TypeScript compileert | PASS | `npx tsc --noEmit` — 0 errors. |
| F-08 Geen unjustified `any` | PASS | Eén `eslint-disable` op `resolveOwnedCategoryId` in `crud-overviews.ts` (UntypedClient-patroon, conform bestaand patroon in het bestand). |
| F-09 Geen admin client | PASS | Alleen user-scoped mutaties onder RLS; sync leest meta via authenticated client. |
| F-10 Storage buckets | SKIP | Geen storage in deze feature. |
| F-11 Geen waitForTimeout in tests | PASS | Nieuwe tests gebruiken geen waitForTimeout. |
| F-12 .env.local in .gitignore | PASS | Onveranderd. |
| F-13 .env.example bestaat | PASS | Onveranderd. |
| F-14 Geen DOM-manipulatie | PASS | React-state only. |
| F-15 Conventional commits | PASS | Feature-commit volgt `feat(crud):` formaat (commit-msg hook). |
| F-16 Snyk SAST | SKIP | Snyk MCP niet verbonden in deze sessie. |
| F-17 Snyk SCA | SKIP | Geen nieuwe dependencies toegevoegd — package.json ongewijzigd. |

**Lokale pre-commit runs** (2× doorlopen, 2026-10-29): FAIL:0 WARN:2 PASS:11 SKIP:5 — 0 blocking. Warns zijn pre-existing (F-03 createClient-telling, F-15 historisch commit-formaat).

## Architectuur-conformiteit

- [x] Geen nieuwe dependencies — hergebruik bestaande shadcn/ui-componenten, lucide-react, getAuthenticatedClient
- [x] CRUD-module blijft op het bestaande server-render + revalidatePath-patroon; categoriefilter via URL-parameter met server-side filtering; door `searchParams`-gebruik is de pagina dynamisch geworden (`revalidate = 60`-export vervallen — verse data per request, de geplande "ISR per URL-variant" is daarmee vervangen door iets eenvoudigers en beters)
- [x] Sync-action: server-autoritaire pruning (meta-RPC server-side), `knownColumns` van de client dient alleen de diff-feedback; bij fouten wordt niets gewist (FR-014)
- [x] RLS + 4 policies op `kk_crud_categories` (003-patroon) in idempotente migratie; `ON DELETE SET NULL` op `category_id` garandeert FR-008 (overzichten overleven categorieverwijdering)
- [x] Ownership-check op `category_id` vóór insert/update (action-laag), RLS als vangnet
- [x] `pruneColumnSettings` hergebruikt de bestaande `pruneStaleFilters` (feature 018) — geen dubbele filterlogica
- [x] Nieuwe `revalidatePath` op de detailroute (sync) — E2E verifieert feedback + refresh (AGENTS.md-regressieregel)

## Tests

- `tests/e2e/crud-schema-sync-logic.spec.ts` (nieuw): 11 unit-tests op `src/lib/crud/schema-sync.ts` — diff (identiek, lege sets, hernoemde kolom), pruning (verborgen/volgorde/filters behoud + opschoning, relatieve volgorde, mutatie-vrijheid)
- `tests/e2e/crud-categorieen.spec.ts` (nieuw): 6 e2e-tests met login-skip-guards — tabrij + aanmaken, categoriefilter + "Alle", hernoemen persisteert na herladen, preselect in aanmaakdialoog, verwijderen houdt overzichten, sync-knop + feedback-toast
- Volledige suite: **141 passed / 69 skipped (login-gated) / 0 failed**
- `npx tsc --noEmit` en `npx eslint src/ --max-warnings 0` groen

## Gaps

- Migratie `024_crud_categories.sql` is nog niet gedraaid (handmatig via SQL Editor, vastgestelde werkwijze) — draaien vóór deploy; daarna `npm run types:update` draaien om de handmatige types te vervangen en de quickstart-handchecks (US1/US2/US3 incl. live schemadrift) uitvoeren
- Login-gated e2e-tests konden niet volledig lokaal draaien (geen sessie); draaien via CI tegen preview deploy
- Supabase MCP en Snyk MCP niet verbonden in deze sessie (F-01/F-10/F-16/F-17) — F-01 post-check via SQL Editor-query hierboven

---

# Fitness Check — 023-content-kalender

**Feature**: 023-content-kalender
**Datum**: 2026-10-14
**Status**: SHIP mits migratie 022_content_calendar.sql eerst handmatig in de Supabase SQL Editor wordt gedraaid (vastgestelde werkwijze; F-01 RLS-check draait dan mee)

---

## Uitgevoerde checks

| Check | Resultaat | Observatie |
|-------|-----------|------------|
| F-01 RLS (Supabase MCP) | SKIP | MCP niet verbonden in deze sessie. Migratie `022_content_calendar.sql` zet RLS aan op alle drie nieuwe tabellen (`kk_content_pillars`, `kk_content_slots`, `kk_content_posts`) met elk vier `user_id = auth.uid()`-policies. Post-check via SQL Editor: `select tablename, rowsecurity from pg_tables where tablename like 'kk_content_%'` — verwacht `rowsecurity = true` × 3. |
| F-02 Geen secrets in client | PASS | `src/lib/content/queries.ts` bevat geen secrets (zelfde afweging als de uren-beslissing); alleen anon key in de client bundle. |
| F-03 Supabase client instances | WARN | Heuristiek telt 25× `createClient` over routes. Content-module hergebruikt uitsluitend de patronen: browser-singleton (`src/lib/supabase/client.ts`), server-client via `createClient()` in de SSR-prefetch, `getAuthenticatedClient()` in actions — geen tweede instantie. |
| F-04 PKCE flow | PASS | Onveranderd — geen auth-wijziging. |
| F-05 Netlify config | PASS | Onveranderd. |
| F-06 TypeScript strict | PASS | `"strict": true` onveranderd. |
| F-07 TypeScript compileert | PASS | `npx tsc --noEmit` — 0 errors (noUncheckedIndexedAccess ving twee rastergrens-indices → `monthGridRange()`-helper met guard). |
| F-08 Geen unjustified `any` | PASS | `UntypedClient`-patroon met eslint-disable alleen in `queries.ts`, conform `src/lib/hours/queries.ts`. |
| F-09 Geen admin client | PASS | Alleen user-scoped mutaties onder RLS. |
| F-10 Storage buckets | SKIP | Geen storage in deze feature (bijlagen zijn feature 024). |
| F-11 Geen waitForTimeout in tests | PASS | Nieuwe tests gebruiken geen waitForTimeout. |
| F-12 .env.local in .gitignore | PASS | Onveranderd. |
| F-13 .env.example bestaat | PASS | Onveranderd. |
| F-14 Geen DOM-manipulatie | PASS | React-state only. |
| F-15 Conventional commits | PASS | Commit volgt `feat(content):` formaat (gecontroleerd in commit-msg hook). |
| F-16 Snyk SAST | SKIP | Snyk MCP niet verbonden in deze sessie. |
| F-17 Snyk SCA | SKIP | Geen nieuwe dependencies toegevoegd — package.json ongewijzigd. |

**Lokale fitness-check.sh run** (2026-10-14T17:47Z): FAIL:0 WARN:1 PASS:12 SKIP:5 — 0 blocking. De enige WARN is de F-03-heuristiek (createClient-telling over alle routes, pre-existing patroon).

## Architectuur-conformiteit

- [x] Geen nieuwe dependencies — hergebruik date-fns v4, @dnd-kit/core, TanStack Query v5, bestaande Radix/ui-componenten
- [x] Datalaag exact conform decisions/2026-09-22-uren-reads-browser-client.md: SSR-prefetch + HydrationBoundary, reads in queries.ts (geen 'use server', fouten gooien), mutaties server actions, **geen revalidatePath** (client invalideert React Query-keys)
- [x] SC-004: 0 server-action-calls voor reads na hydratie van /content
- [x] RLS + 4 policies per tabel in idempotente migratie (stijl 007_hours_tracking.sql), `unique (pillar_id, weekday)`, DB-check gepland/live ⇒ datum+tijd als vangnet
- [x] Tijdzone-veilig: alle datums 'YYYY-MM-DD'-strings, Amsterdamse dag via Intl-patroon (`amsterdamDateOf`), vandaag via `amsterdamTodayISO()`, nooit toISOString() op lokale datum
- [x] Slotmatching per ISO-week + soort in pure module — week over maandgrens gedekt door unit-test (29 sep + 1 okt 2026)
- [x] Optimistisch slepen met cancelQueries/getQueriesData/setQueriesData op `['content','month']` + `['content','ideas']`, snapshot-rollback + destructive toast (FR-033)
- [x] Server-side weigeringen vóór DB-call: gepland/live → ideeënbak geweigerd (FR-030), live niet sleepbaar (FR-032), validateStatusChange in elke status/tekst-mutatie (API-bypass onmogelijk)

## Tests

- `tests/e2e/content-calendar-logic.spec.ts` (nieuw): 25 unit-tests op `src/lib/content/calendar.ts` — alle twaalf quickstart-gevallen gedekt (raster, voorkomens, aanmaakdatum-grens, matching incl. maandgrens-week, isOverdue, emoji-telling, hook-preview-grenzen, vier validateStatusChange-weigeringen, drie resolveDropTime-varianten)
- `tests/e2e/content-calendar.spec.ts` (nieuw): 5 e2e-tests met login-skip-guards — nav-volgorde onder Uren, soort+slot aanmaken → leeg slot, klik-op-slot → editor (Concept, datum/tijd/soort), idee slepen → persistent in raster, geplande post slepen → LinkedIn-melding
- Volledige suite: **130 passed / 63 skipped (login-gated) / 0 failed**

## Gaps

- Migratie `022_content_calendar.sql` is nog niet gedraaid (handmatig via SQL Editor, vastgestelde werkwijze) — draaien vóór deploy; quickstart-stapvalidatie (tasks T033) kan daarna pas volledig
- Login-gated e2e-tests konden niet volledig lokaal draaien (geen sessie); draaien via CI tegen preview deploy
- Supabase MCP en Snyk MCP niet verbonden in deze sessie (F-01/F-10/F-16/F-17) — F-01 post-check via SQL Editor-query hierboven

---

# Fitness Check — 022-command-center-starred-kanban

**Feature**: 022-command-center-starred-kanban
**Datum**: 2026-10-06
**Status**: SHIP (login-gated e2e-tests draaien via CI; Supabase/Snyk MCP-checks niet verbonden in deze sessie)

---

## Update 2026-10-06 (later): migratie 021 uitgevoerd + ESLint hersteld

- **Migratie 021 is uitgevoerd op productie** (SQL Editor, zelfde pad als feature 019) inclusief runtime-fix 42P20 (window functions niet toegestaan in UPDATE SET → numbered CTEs, commit `fdfd264`). Post-checks bevestigden: elk bord exact Backlog/Doing/Done (posities 0/1/2), RLS nog enabled op `kk_columns`/`kk_cards`, geen kaartverlies. De 022-gap "migratie 021 moet vóór deploy zijn uitgevoerd" is hiermee dicht.
- **ESLint hersteld**: nieuwe flat-config `eslint.config.mjs` (FlatCompat + `next/core-web-vitals` + `next/typescript`; `next lint` is deprecated). Eerste run: 6 errors / 37 warnings. Alle 6 errors gefixed: `client.ts` NoopWebSocket-handlers `any` → `void`, `AuthInitializer.tsx` correct getypeerd via `ProfilePatch` i.p.v. `as any` cast, `spinner.tsx` lege interface → type-alias. De 37 resterende warnings zijn pre-existing (unused imports in oudere features) — kandidaat voor aparte opruim.
- **Suite volledig groen**: 105 passed / 58 skipped / 0 failed — inclusief herstelde decimal-helper-suite (achterhaalde tussenstatus-test vervangen, `validateDecimalFinal` nu gedocumenteerd in tests, commit `9c629ac`).

## Update 2026-10-07: ESLint-warnings opgeruimd — hook nu volledig actief

- Alle 37 pre-existing warnings opgeruimd (commit `4d656d5`): unused imports weg, dode props/interfaces verwijderd (CreateCrudButton.overviews, CreateBoardDialog.allBoards, CreateBoardButton.boards — callers bijgewerkt), twee `react-hooks/exhaustive-deps`-gaps gedicht (GenericTable `handleUpdate` miste `columns`; CardDetailModal vinkje-reset miste `isSaved`), `_`-prefix-conventie + `argsIgnorePattern` in eslint.config.mjs, scoped `no-img-element`-exception met motivatie in avatar.tsx.
- **Pre-commit hook rapporteert nu "ESLint clean"** bij `--max-warnings 0` — voor het eerst sinds projectstart functioneert stap 4/4 als echte quality gate.
- Verificatie: tsc 0 errors, eslint exit 0, suite 105 passed / 58 skipped / 0 failed.

---

## Uitgevoerde checks

| Check | Resultaat | Observatie |
|-------|-----------|------------|
| F-01 RLS (Supabase MCP) | SKIP | Geen schema-wijzigingen; alle mutaties via bestaande RPC `kk_move_card` en user-scoped server actions onder bestaande RLS-policies. MCP niet verbonden in deze sessie. |
| F-02 Geen secrets in client | PASS | Geen secret-gerelateerde code; server action hergebruikt `getAuthenticatedClient()`. |
| F-03 Supabase client instances | PASS | Geen nieuwe createClient; `UntypedClient`-workaround in starred.ts verwijderd en vervangen door `getAuthenticatedClient()` — netto één client-patroon minder. Pre-existing WARN (24× createClient over routes) ongewijzigd. |
| F-04 PKCE flow | PASS | Onveranderd — geen auth-wijziging. |
| F-05 Netlify config | PASS | Onveranderd. |
| F-06 TypeScript strict | PASS | `"strict": true` ongewijzigd. |
| F-07 TypeScript compileert | PASS | `npx tsc --noEmit` — 0 errors. |
| F-08 Geen unjustified `any` | PASS | Nieuwe code bevat geen `any`; de enige pre-existing `any` (profile.ts:8) is niet geraakt. |
| F-09 Geen admin client | PASS | Alleen user-scoped client actions. |
| F-10 Storage buckets | SKIP | Geen storage-wijziging. |
| F-11 Geen waitForTimeout in tests | PASS | Nieuwe tests gebruiken geen waitForTimeout. |
| F-12 .env.local in .gitignore | PASS | Onveranderd. |
| F-13 .env.example bestaat | PASS | Onveranderd. |
| F-14 Geen DOM-manipulatie | PASS | React-state only. |
| F-15 Conventional commits | PASS | Commit volgt `feat(command-center):` formaat. |
| F-16 Snyk SAST | SKIP | Snyk MCP niet verbonden in deze sessie. |
| F-17 Snyk SCA | SKIP | Geen nieuwe dependencies toegevoegd. |

**Lokale fitness-check.sh run** (2026-10-06T17:26Z): FAIL:0 WARN:3 PASS:10 SKIP:5 — 0 blocking. Warns zijn pre-existing (F-03 createClient-telling, F-08 pre-existing `any` in profile.ts, F-15 commit-formaat oude commits).

## Architectuur-conformiteit

- [x] Geen nieuwe dependencies — hergebruik @dnd-kit/core, shadcn/ui, bestaande RPC
- [x] Geen schema-wijzigingen — kolom-mapping is stateless (ILIKE op naam), positionele mutatie via bestaande `kk_move_card`
- [x] Geen tweede Supabase client — server action gebruikt `getAuthenticatedClient()`
- [x] TypeScript strict — `tsc --noEmit` schoon; drie type-fouten tijdens implementatie gevangen en gefixed (null-filter via `.is()`, droppable-props, CardType-spread)
- [x] DnD-architectuur conform bestaand patroon: Pointer/Touch-sensors met bestaande activatie-constraints; SortableContext bewust weggelaten (FR-012: geen handmatige volgorde)
- [x] Optimistische update met rollback + destructive toast (FR-010)
- [x] Done-ster-regel geërfd van RPC (identiek aan bronbord-gedrag) — geen dubbele regel geïmplementeerd
- [x] Subtask-invariant beschermd: CC-bord toont alleen top-level kaarten; subtask-mutaties blijven op het bronbord
- [x] revalidatePath op beide routes (`/command-center` + `/boards/<id>`) bij mutatie vanuit beide richtingen (US2 + US3)

## Tests

- `tests/e2e/command-center-kanban.spec.ts` (nieuw): 4 tests met login-skip-guards — kolomstructuur Backlog/Doing/Done in volgorde, lege staat, kaart-in-kolom + bronbord-label, drag-sync persistent op bronbord
- `tests/e2e/kanban.spec.ts` (update): `/command-center route` describe herschreven naar bord-weergave (kolomkop-assertions, unieke kolomkoppen)
- `tests/e2e/regression.spec.ts`: data-correctheidstest (/starred vs /command-center) ongewijzigd geldig — bordnamen blijven als kaart-label tekst zichtbaar
- Volledige suite: 98 passed / 1 failed (pre-existing `decimal-helper.spec.ts:156`, niet geraakt door deze wijziging) / 58 skipped (login-gated)

## Gaps

- Login-gated e2e-tests konden niet volledig lokaal draaien (geen sessie); draaien via CI tegen preview deploy
- Supabase MCP en Snyk MCP niet verbonden in deze sessie (F-01/F-10/F-16/F-17) — uitvoeren zodra MCP beschikbaar is
- Drag-sync e2e-test gebruikt native mouse-events i.p.v. dnd-kit's `page.dragTo` — bij dnd-kit-versieconflict kan de test faalskippen; structuurtests dekken de kern dan nog