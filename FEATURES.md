# Features

Auto-maintained by @feature-tracker. Laatste bovenaan.

## repo volledig herbouwbaar (2027-01-01)

**Branch**: `claude/project-thread-5k9mj0`

De app is vanaf GitHub opnieuw op te bouwen. De migraties 009 en 013 zijn hersteld, een dubbel nummer is opgelost en migratie 029 legt een kolom vast die alleen in productie stond. Geen wijzigingen aan de app of aan productie.

**Nieuw**: `README.md`, `CLAUDE.md`, `supabase/verify/`, `supabase/bootstrap.sql`, `scripts/db-rebuild-test.sh`, `.githooks/`, `design/pixel-art/`, `n8n/`, twee besluiten in `decisions/`.

**Aangepast**: `AGENTS.md` (regel Priority 0, juiste stack), `DEPLOYMENT.md` (volledige herbouwhandleiding), `.env.example`, `opencode.json` (Context7-key eruit, juist Supabase-project).

**Test**: `bash scripts/db-rebuild-test.sh`.

## pixelthema "16-bit dorp" (2026-12-30)

**Branch**: `claude/project-thread-0qd7ke`

De hele app heeft een pixel-art-stijl: perkament en hout op gras in licht, hetzelfde dorp bij nacht in donker. Elk hoofdscherm heeft een eigen illustratie als paginakop: dorp (Command Center), planbord (Borden), kleedkamer (CRUD), boksring (Uren), hardloper langs kilometerpaaltjes (Kilometers), persconferentie (Content) en werkplaats (Instellingen); bij elke opdrachtgever toont een sprite de voortgang (tot 50% bokszak, daarna handschoen, bij 100% kampioensriem). Op mobiel is er een vaste onderbalk met vijf schermen; CRUD, instellingen en externe links blijven in het menu, dat nu rechtsboven zit. Geen wijzigingen aan data, queries of server actions.

**Nieuwe bestanden**:
- `public/pixel/*.png` - sprites, scenes (dag/nacht) en grastegels
- `src/components/pixel/` - `PixelHero`, `PixelIcon`, `ProgressSprite`
- `tests/e2e/pixel-theme.spec.ts` - sprites, lettertypes, onderbalk, geen horizontale overloop op telefoonbreedte

**Aangepaste bestanden**:
- `src/app/globals.css`, `tailwind.config.ts` - kleurtokens, rechte hoeken, randen van 2px, grotere tekstschaal, `.pixel-panel` en `.pixel-button`
- `src/app/layout.tsx` - Jersey 20 (tekst en cijfers) en Pixelify Sans (vaste koppen) via `next/font`. Door de gebruiker ingevoerde namen staan bewust in Jersey 20: in Pixelify lijken C en O, en 4 en 5, te veel op andere tekens
- `src/components/ui/*`, `src/components/layout/AppShell.tsx` - kaders, knoppen, navigatie

**Test**: zie de pull request.

## fix weekomzet en projectdoelen in Uren (2026-12-30)

Twee rekenfouten op `/uren`. (1) De weekomzet miste dagen buiten de huidige maand, omdat de query alleen de maand ophaalde; het venster is nu de vereniging van week en maand. (2) Een opdrachtgever met een projectdoel (`total`) kreeg te weinig uren zodra er ook een actieve week- of maandklant was, omdat de periodegrens van die klanten op alle regels werd toegepast; projectdoelen worden nu apart, onbegrensd en gepagineerd opgehaald (PostgREST kapt anders stil af op 1000 regels).

**Nieuwe bestanden**:
- `tests/e2e/hours-stats-logic.spec.ts` - 5 regressietests op de aggregatie, zonder login

**Aangepaste bestanden**:
- `src/lib/hours/queries.ts` - `fetchRevenueStats`, `fetchDashboardStats`, nieuwe helper `fetchHourRows`

## board-status-columns (2026-12-22)

**Spec**: `specs/032-board-status-columns/spec.md`
**Branch**: `032-board-status-columns`

Elk bord heeft nu vier vaste kolommen - Backlog, Doing, Waiting, Done - en elke kolom heeft een vaste status: Nog te doen, Onderhanden, Wachten op reactie, Gedaan. De status is kolomdata (`kk_columns.status` met `todo`/`in_progress`/`waiting`/`done` en CHECK-constraint), geen veld op de kaart: een kaart leest de status van de kolom waarin hij ligt, dus slepen wijzigt de status automatisch en er kan geen tweede waarheid ontstaan. Done-detectie in de frontend gaat van kolomnaam naar `status === 'done'`, waarmee de case-gevoeligheid die in feature 021 een bug veroorzaakte structureel verdwijnt; de RPC's houden hun `ILIKE 'done'` voor de sterregel. Het deadline-veld is uit alle kaartweergaven en -formulieren verdwenen en er is géén statusveld voor teruggekomen: de status staat in het kolomhoofd, niet op de kaart (bijgesteld na oplevering op verzoek van de gebruiker). Kaarttegels en subtaakregels tonen geen datum meer en het detailvenster toont geen deadline en geen status; snel vastleggen vraagt er niet naar. De databasedekolom `kk_cards.deadline` blijft bestaan maar wordt niet meer gelezen of geschreven. Het command center gaat mee van drie naar vier kolommen, inclusief drag-sync naar Waiting.

**Nieuwe bestanden**:
- `supabase/migrations/028_board_status_columns.sql` - statuskolom + CHECK, backfill op naam (backlog->todo, doing->in_progress, done->done), Waiting invoegen op positie 2, posities hernormaliseren naar 0/1/2/3; atomair `DO`-blok per bord, idempotent, verplaatst geen kaarten (uitgevoerd via Supabase MCP `apply_migration`)
- `src/lib/kanban/status.ts` - `ColumnStatus`, `COLUMN_STATUS_LABELS`, `DEFAULT_BOARD_COLUMNS`, `statusLabel()` met fallback naar `todo`
- `tests/e2e/board-status-field.spec.ts` - status in detailvenster (data-correctheid per kolomstatus), geen deadline-veld, geen datum op tegels, drag naar Waiting persistent, codeniveau-check op de snelle invoer
- `specs/032-board-status-columns/` - spec, plan, research, data-model, contracts, quickstart, tasks, checklist
- `decisions/2026-12-22-bordstatus-als-kolomgegeven.md` - waarom status kolomdata is

**Aangepaste bestanden**:
- `src/types/database.types.ts` - `KColumn.status: ColumnStatus`; `deadline` uit `Card`
- `src/actions/boards.ts` - `createBoard` insert de vier kolommen uit `DEFAULT_BOARD_COLUMNS` en meldt een insertfout nu terug
- `src/actions/cards.ts` - `deadline`-parameter uit `createCardInColumn`/`createCard` en uit de RPC-aanroepen
- `src/actions/starred.ts` - `StarredTargetColumn` uitgebreid met `'Waiting'`
- `src/components/kanban/KanbanColumn.tsx` - statuslabel in het kolomhoofd, inklappen op `status === 'done'`, `data-column-status`/`data-testid` voor tests
- `src/components/kanban/KanbanBoard.tsx` - kolomstatus doorgeven, status aan het detailvenster meegeven
- `src/components/kanban/KanbanCard.tsx` - deadline-regels (hoofdkaart + subtaak) verwijderd
- `src/components/kanban/CardDetailModal.tsx` - deadline-input verwijderd, geen statusveld/badge toegevoegd (status staat in het kolomhoofd), deadline uit de opslagpayload en de subtaakregels
- `src/hooks/useKanbanDrag.ts` - done-detectie op kolomstatus i.p.v. naam
- `src/app/(dashboard)/command-center/page.tsx` - `status` in de nested select en in `StarredKanbanCard`/`StarredBoardColumns`, deadline eruit
- `src/components/command-center/StarredKanbanSection.tsx` - vier kolommen, `mapToCcColumn` herkent Waiting, status doorgeven aan het detailvenster, status verversen na een verplaatsing via het venster
- `src/components/tasks/QuickCaptureWidget.tsx` - deadline-state, deadline-veld en kalendericoon verwijderd
- `tests/e2e/board-standard-columns.spec.ts`, `kanban.spec.ts`, `command-center-kanban.spec.ts`, `regression.spec.ts` - kolomasserts naar vier kolommen, drag-sync naar Waiting
- `AGENTS.md` - SPECKIT-verwijzing naar het plan van feature 032
- `.gitignore` - `.env.*.local`, `*.log`, `coverage/`, OS-bestanden; dubbele `test-results/`-regel opgeruimd
- `knowledge/kanban/knowledge.md` + `rules.md` - vier kolommen, status als kolomgegeven, R4/R5 toegevoegd

**Test**: `npx tsc --noEmit` schoon, `npm run build` slaagt. Volledige Playwright-suite: **171 passed / 99 skipped / 0 failed** (login-gated tests slaan over zonder sessie). Migratie-post-checks: 8 borden, 32 kolommen (24 + 8 nieuwe Waiting), 159 kaarten voor en na (0 verlies), 0 ongeldige statussen, 0 borden zonder Waiting, RLS nog aan op `kk_boards`/`kk_columns`/`kk_cards`.

## fix CRUD opslaan bij gequote kolomnamen (2026-11-30)

**Branch**: `031-km-registratie`

Records aanmaken of bewerken in een CRUD-overzicht faalde met de toast **"Fout — Ongeldige naam"** zodra de tabel een kolom met een gequote naam heeft (spatie, `%`, etc.), zoals `zak_inkomsten_admin."factuur gemaakt"` en `"btw %"`. Oorzaak: `createLocalRecord`/`updateLocalRecord` valideerden alle waarde-keys met de strikte SQL-identregex (`^[A-Za-z_][A-Za-z0-9_]{0,62}$`), die alleen bedoeld is voor namen die in externe-DB SQL-strings worden geplakt. Sinds de migratie naar PostgREST gaan kolomnamen als JSON-keys (veilig geëscapet); daar zijn gequote namen geldig. Fix: nieuwe `assertColumnName`/`assertColumnNames` (alleen leeg, > 63 tekens of NUL geweigerd) voor alle kolomnamen in `local-db.ts`; de tabelnaam-check (`assertAllowedTable`) en de strikte `assertIdent` voor externe DB's blijven ongewijzigd.

**Aangepaste bestanden**:
- `src/lib/db/identifiers.ts` — `assertColumnName` + `assertColumnNames` toegevoegd
- `src/actions/local-db.ts` — kolomvalidatie (values-keys, primary key, orderBy, FK-kolom) gebruikt de lossere check
- `tests/e2e/auth-header-spoof.spec.ts` — regressietests: gequote kolomnamen worden geaccepteerd, lege/te lange/NUL-namen geweigerd

**Test**: `npx playwright test tests/e2e/auth-header-spoof.spec.ts` — 5/5 groen; live geverifieerd via PostgREST (insert/update/delete op een tijdelijke tabel met kolommen `"factuur gemaakt"` en `"btw %"`). `tsc --noEmit` en ESLint groen.

## navigatie zonder Team en Database (2026-11-20)

**Branch**: `031-km-registratie`

De sidebar toont de items **Team** en **Database** niet meer. De routes `/team` en `/db` blijven bestaan en zijn via de directe URL nog bereikbaar; alleen de navigatie-items zijn verwijderd. De admin-only logica voor **Instellingen** blijft ongewijzigd.

**Aangepaste bestanden**:
- `src/components/layout/AppShell.tsx` — navItems voor `/team` en `/db` verwijderd; filter vereenvoudigd; ongebruikte `Users`-import verwijderd

**Test**: `npx tsc --noEmit` en `npx eslint src/ --max-warnings 0` groen.


## kilometerregistratie (2026-11-20)

**Spec**: `specs/031-km-registratie/spec.md`
**Branch**: `031-km-registratie`

`/km` is een nieuwe kilometerregistratie voor zakelijke ritten met de privéauto. Per rit leg je datum, opdrachtgever (optioneel), van, naar, zakelijk doel, enkele afstand, retour, tarief en notities vast. `distance_km` is altijd het totaal; de "Retour"-checkbox verdubbelt de enkele afstand vóór opslaan en `is_return` blijft alleen informatief. Het tarief is een snapshot per rit (`rate_per_km`), met een jaartabel (`2024/2025: € 0,23`, `2026: € 0,25`); het formulier vult het tarief voor op basis van de ritdatum, past het aan bij datumwijziging tenzij handmatig gewijzigd, en waarschuwt (niet blokkerend) boven het onbelaste maximum. `amount` is een generated column en wordt nooit in payloads meegestuurd: alle writes lopen via `buildTripWritePayload`. De pagina toont vier dashboardkaarten (km/vergoeding deze maand, vergoeding dit jaar, openstaand met ritaantal), recente routes voor hergebruik, een filterbare historie (maand/jaar/aangepast, opdrachtgever, status) met totalen, bewerken in een dialog, verwijderen met bevestiging, uitbetalen per selectie of alle open ritten met datumkeuze, terug naar open, en een Excel-NL CSV-export (`;`, komma-decimalen, UTF-8 BOM). Data gaat via SSR-prefetch + HydrationBoundary en de browser-client (React Query, optimistic updates met rollback); mutaties zijn server actions zonder `revalidatePath`. Migratie `027_mileage.sql` is via Supabase MCP toegepast op project `ythjnatklbnjtvvgpwlr`; RLS staat aan met vier policies op `user_id = (select auth.uid())`, de generated column en drie indexen zijn geverifieerd. De E2E-tests zijn login-gated en in deze omgeving overgeslagen.

**Nieuwe bestanden**:
- `supabase/migrations/027_mileage.sql` — `kk_mileage_trips`, indexen, RLS (4 policies), updated_at-trigger; idempotent en toegepast
- `src/lib/mileage/rates.ts` — jaartarieven + `defaultRateForDate`
- `src/lib/mileage/trips.ts` — retour/afronding, payload-whitelist, validatie, stats-aggregatie, recente routes, NL-formatters en CSV-opbouw
- `src/lib/mileage/queries.ts` — `fetchTrips` (join op `kk_clients(name)`), `fetchMileageStats`, query keys onder `['mileage', ...]`
- `src/actions/mileage.ts` — create/update/delete + mark/unmark uitbetaald; server-side validatie en client-eigendom
- `src/hooks/useMileage.ts` — React Query reads + optimistic mutaties met rollback en invalidatie van `['mileage']`
- `src/app/(dashboard)/km/page.tsx` + `loading.tsx` — SSR-prefetch van trips (huidige maand), stats en clients; skeleton
- `src/components/mileage/MileageView.tsx`, `MileageDashboard.tsx`, `MileageAmount.tsx`, `TripEntryForm.tsx`, `RecentRoutes.tsx`, `TripHistory.tsx`, `TripEditDialog.tsx` — UI met privacy-maskering, staten en retry
- `tests/e2e/mileage-logic.spec.ts` — 21 pure unit-tests
- `tests/e2e/mileage.spec.ts` — 6 login-gated E2E-tests
- `specs/031-km-registratie/spec.md` — korte spec

**Aangepaste bestanden**:
- `src/types/database.types.ts` — `MileageTrip` + tabelmapping (amount generated, nooit in Insert/Update)
- `src/components/layout/AppShell.tsx` — navigatie-item "Kilometers" (`Car`) direct onder "Uren"

**Test**: `tests/e2e/mileage-logic.spec.ts` 21/21 groen. `npx tsc --noEmit`, `npx eslint src/ --max-warnings 0` en `npm run build` groen (`/km` 10,1 kB). Volledige Playwright-suite: 168 passed / 94 skipped (login-gated) / 0 failed; de 6 km-E2E-tests zijn zonder sessie overgeslagen. Fitness-check: FAIL:0 WARN:1 PASS:12 SKIP:5; de warn is de pre-existing F-03 createClient-telling. RLS en generated column op `kk_mileage_trips` geverifieerd via Supabase MCP.

## content-ideeën-filter (2026-11-13)

**Spec**: `specs/030-content-ideas-type-filter/spec.md`
**Branch**: `031-content-ideas-type-filter`

De weergave "Ideeën" op `/content` toont nog één lijst met alle ideeën, ongeacht status. Het aparte blok "Pijplijn" is verwijderd. Boven de lijst staat een single-select filter op contentsoort: "Alle soorten", elke soort (ook gearchiveerd en met 0 ideeën) en "Geen soort" wanneer nodig, elk met een telling over alle statussen. Bij een gekozen soort verschijnt een alleen-lezen strook met naam, kleur, archiefmarkering en de korte beschrijving; lange tekst is uitklapbaar. De lijstkop toont "x van y" en een lege gefilterde lijst biedt "Toon alle ideeën". De filter is een afgeleide view op de bestaande `usePosts()`/`usePillars()`-data en `countIdeasByPillar()`; geen nieuwe query, serveractie, dependency of migratie. De bestaande React Query-invalidaties houden filter, tellingen, beschrijving en lijst actueel. De pijplijnhelpers en -tests zijn verwijderd; de filterlogica is pure, geteste helpers. Laad- en foutstaten zijn expliciet: filter-skeleton tijdens initial load, posts-fout met retry, soorten-fout met in-app melding en retry terwijl de lijst alle posts toont.

**Nieuwe bestanden**:
- `src/components/content/IdeaFilterBar.tsx` — filterbalk + beschrijvingsstrook
- `specs/030-content-ideas-type-filter/` — spec, plan, research, data-model, contracts, quickstart, tasks

**Aangepaste bestanden**:
- `src/components/content/ContentView.tsx` — filterstate, afgeleide opties/lijst, pijplijn verwijderd
- `src/components/content/IdeaList.tsx` — x van y, retry, gefilterde lege staat
- `src/lib/content/ideas.ts` — IdeaFilter + pure filterhelpers; pijplijnhelpers verwijderd
- `src/app/(dashboard)/content/loading.tsx` — filter-skeleton
- `src/components/content/PipelineBlock.tsx` — verwijderd
- `tests/e2e/content-ideas-logic.spec.ts` — filtertests; pijplijntests verwijderd
- `tests/e2e/content-ideas.spec.ts` — filter-/beschrijving-/fouttests; pijplijntests verwijderd

**Test**: `tests/e2e/content-ideas-logic.spec.ts` 28/28 groen. `npx tsc --noEmit`, `npx eslint src/ --max-warnings 0` en `npm run build` groen. Volledige Playwright-suite: 147 passed / 88 skipped (login-gated) / 0 failed. De content-E2E-tests zijn login-gated en in deze omgeving overgeslagen. Fitness-check: FAIL:0 WARN:1 PASS:12 SKIP:5; de warn is de pre-existing F-03 createClient-telling, de skips zijn MCP-/hook-afhankelijk.

## content-pijplijn (2026-11-04)

**Spec**: `specs/028-content-ideas-pipeline/spec.md`
**Branch**: `028-content-ideas-pipeline`

De weergave "Ideeën" op `/content` heeft nu tussen het invoerformulier en de volledige ideeënlijst een blok **"Pijplijn"**. Het blok toont alle ideeën met status Idee, Concept, Klaar of Gepland (alles behalve Live), met een count en compacte rijen (titel, statusbadge, pillarkleur/soort of "Geen soort"; gearchiveerde soorten met markering). Een klik op een rij opent de bestaande `IdeaEditorDialog`. Live-ideeën blijven buiten het blok, maar staan ongewijzigd in de volledige lijst en tellen mee in het overzicht. De pijplijn is een afgeleide view op de bestaande `usePosts()`-data: geen nieuwe query, serveractie, migratie of schema; de bestaande React Query-cache-updates zorgen dat het blok direct meeverandert. De selectie en staatmatrix zijn pure helpers (`isPipelineStatus`, `selectPipelinePosts`, `pipelineViewState`). Het blok heeft laad-, fout- (met retry), lege en fout-met-data-staten, scrollt intern bij veel items en is toetsenbordbedienbaar en bruikbaar op 375 px.

**Nieuwe bestanden**:
- `src/components/content/PipelineBlock.tsx` — pijplijnblok met kop/count, compacte rijen, staten, retry, interne scroll en testids
- `specs/028-content-ideas-pipeline/` — spec, plan, research, data-model, contracts, quickstart, tasks

**Aangepaste bestanden**:
- `src/components/content/ContentView.tsx` — `pipelinePosts` via `selectPipelinePosts`; `PipelineBlock` tussen composer en lijst
- `src/lib/content/ideas.ts` — `isPipelineStatus`, `selectPipelinePosts`, `pipelineViewState`
- `tests/e2e/content-ideas-logic.spec.ts` — 9 extra unit-tests (selectie + staatmatrix); totaal 30/30
- `tests/e2e/content-ideas.spec.ts` — 6 extra E2E-tests (blok, live/gepland/verwijderen, soort wijzigen, staten, mobiel/toetsenbord, lange titel); totaal 17 tests, login-gated

**Test**: `tests/e2e/content-ideas-logic.spec.ts` 30/30 groen. `npx tsc --noEmit`, `npm run lint` en `npm run build` groen (content-route 11.5 kB). Volledige Playwright-suite: 146 passed / 84 skipped (login-gated) / 0 failed. De 17 content-E2E-tests zijn login-gated en in deze omgeving overgeslagen. Fitness-check: FAIL:0 WARN:2 PASS:11 SKIP:5; de warns zijn pre-existing (F-03 createClient-telling, F-15 historisch commitformaat) en de skips zijn MCP-afhankelijk (F-01/F-10/F-16/F-17) of hook-afhankelijk (F-18).

## content-ideeën (2026-11-03)

**Spec**: `specs/026-content-ideas-views/spec.md`
**Branch**: `026-content-ideas-views`

De content-feature is losgekoppeld van de kalender en omgevormd tot een ideeënbank met twee views op `/content`. "Ideeën" (default) heeft een compact vastlegformulier (titel verplicht; soort, idee-tekst, bron-URL en notities optioneel) met Enter/Ctrl+Cmd+Enter, plus een lijst van alle bewaarde ideeën, nieuwste bovenaan. "Overzicht" toont per contentsoort het aantal ideeën, inclusief 0-soorten, archiefmarkering, "Geen soort" en een totaal. De kalender (maandraster, weekslots, slepen, verlopen-markeringen) is verwijderd; Format, Datum, Tijd en LinkedIn-URL komen niet meer in de UI voor. Bestaande data blijft behouden: migratie `025_content_ideas.sql` dropt alleen de datum/tijd-constraint, verwijdert de DELETE-policy op `kk_content_pillars` (archiveren is de enige weg) en voegt een index toe. De migratie is via Supabase MCP toegepast op project `ythjnatklbnjtvvgpwlr`; constraint en delete-policy zijn weg, de index bestaat en RLS staat aan op alle drie content-tabellen. `buildPostWritePayload` is de whitelist die voorkomt dat insert/update ooit een legacy-kolom raakt. Status blijft een optioneel label; alleen de datum/tijd/URL-eisen vervallen. De preservatietest gebruikt `tests/fixtures/legacy-content.sql`.

**Nieuwe bestanden**:
- `supabase/migrations/025_content_ideas.sql` — constraint-drop, pillar-DELETE-policy-drop, index `(user_id, created_at DESC)`; idempotent en toegepast
- `src/lib/content/ideas.ts` — pure logica: tellen per soort, statusregels, whitelist, tekenteller/hook-preview, datumlabel
- `src/components/content/IdeaComposer.tsx`, `IdeaList.tsx`, `ContentOverview.tsx`, `IdeaEditorDialog.tsx`
- `tests/e2e/content-ideas-logic.spec.ts` — 21 unit-tests
- `tests/e2e/content-ideas.spec.ts` — 11 E2E-tests met login-skip-guards
- `tests/fixtures/legacy-content.sql` — deterministische preservatiefixture

**Aangepaste bestanden**:
- `src/components/content/ContentView.tsx` — twee toegankelijke tabbladen, composer/lijst/overzicht, dialogs
- `src/components/content/PillarsDialog.tsx` — soortenbeheer zonder weekdagen/tijden, kleur bewerken, archiveren
- `src/lib/content/queries.ts` — `fetchPillars`/`fetchPosts` (alle posts, paginering in batches van 1.000, geen datumfilter)
- `src/hooks/useContent.ts` — usePillars/usePosts + 6 mutaties met cache-update en invalidatie
- `src/actions/content.ts` — createPost/updatePost via whitelist; server-side archiefcontrole; slot-/move-actions verwijderd
- `src/app/(dashboard)/content/page.tsx` — SSR-prefetch pillars + posts
- `src/components/layout/AppShell.tsx` — Content-icoon naar Lightbulb
- `src/components/ui/select.tsx` — id/aria/data-attributen doorgeven
- `src/types/database.types.ts` — legacy-kolommen gedocumenteerd
- Verwijderd: MonthGrid, DayCell, SlotPlaceholder, PostChip, IdeasPanel, PostEditorDialog, `calendar.ts`, oude kalendertests

**Test**: `tests/e2e/content-ideas-logic.spec.ts` 21/21 groen. `tests/e2e/content-ideas.spec.ts` 11 tests geschreven; zonder login-sessie overgeslagen. `npx tsc --noEmit`, `npx eslint src/ --max-warnings 0` en `npm run build` groen. Volledige Playwright-suite: 137 passed / 75 skipped / 0 failed. Fitness-check: FAIL:0 WARN:2 PASS:11 SKIP:5 (F-03 createClient-telling en F-15 historisch commit-formaat zijn pre-existing).

## crud-categorie-beheer (2026-11-03)

**Spec**: `specs/027-crud-categorie-beheer/spec.md`
**Branch**: `027-crud-categorie-beheer`

Categorieën op het CRUD-tabblad worden centraal beheerd in plaats van per tab. In de paginakop staat naast "Nieuwe CRUD" een knop "Categorieën beheren" (altijd zichtbaar, geen hover) die een beheerpaneel opent met alle categorieën in aanmaakvolgorde, elk met naam en het aantal overzichten. In dat paneel maak je categorieën aan, hernoem je ze inline (Enter/Escape, validatie op lege/whitespace-namen) en verwijder je ze via een bevestigingsweergave **binnen hetzelfde paneel** die de categorienaam en het gevolg noemt; overzichten blijven bestaan onder "Alle" (`ON DELETE SET NULL`). Verwijder je de actieve categorie, dan valt de pagina terug op "Alle". De tabrij is daarna puur navigatie (geen `+`, potlood- of prullenbakiconen meer) en blijft één horizontale, scrollbare rij met "Alle" vooraan; het `?category=<id>`-filter en de voorinvulling bij "Nieuwe CRUD" zijn ongewijzigd. Het paneel is volledig touch-bedienbaar (375 px getest), scrollt intern bij veel categorieën en toont lange namen zonder de acties te verbergen. Geen migratie en geen nieuwe packages: de bestaande tabellen/RLS en server actions (`createCrudCategory`, `renameCrudCategory`, `deleteCrudCategory`) worden hergebruikt; tellingen worden server-side afgeleid uit de al geladen overzichten (geen extra query). De gedeelde `Dialog` kreeg `role="dialog"` + `aria-modal="true"` voor correcte modal-semantiek en betrouwbare testselectors.

**Nieuwe bestanden**:
- `src/components/crud/CategoryManagerDialog.tsx` — trigger-knop + beheerpaneel (lijst met tellingen, aanmaken, inline hernoemen, bevestigde verwijdering, toast + router.refresh)
- `specs/027-crud-categorie-beheer/` — spec, plan, research, data-model, contracts, quickstart, tasks

**Aangepaste bestanden**:
- `src/app/(dashboard)/crud/page.tsx` — `overviewCount` per categorie via één Map-pass; responsive kop met actiegroep (Beheren + Nieuwe CRUD)
- `src/components/crud/CategoryTabs.tsx` — server component, alleen navigatie; `+`-knop en hover-beheeracties verwijderd
- `src/components/ui/dialog.tsx` — `role="dialog"` + `aria-modal="true"`
- `tests/e2e/crud-categorieen.spec.ts` — herschreven zonder hover-helpers; 9 tests incl. 375 px-viewport en tellingstest

**Test**: `tests/e2e/crud-categorieen.spec.ts` (9 e2e, login-gated; in deze omgeving 9 skipped wegens geen sessie). `npx tsc --noEmit`, `npx eslint … --max-warnings 0` en `npm run build` groen. RLS-basis geverifieerd via Supabase MCP: RLS aan op `kk_crud_categories` + `kk_crud_overviews`, 4 user-scoped policies, FK `ON DELETE SET NULL`. Handmatige 375 px-check en commit volgen nog.

## crud-categorie-sync (2026-10-29)

**Spec**: `specs/025-crud-categorie-sync/spec.md`
**Branch**: `025-crud-categorie-sync`

Twee uitbreidingen op het CRUD-tabblad. (1) Categorieën: groepeer je CRUD overzichten onder horizontale categorietabs (`kk_crud_categories`, RLS + 4 policies, idempotente migratie `024_crud_categories.sql` — nog handmatig via SQL Editor te draaien; nullable `category_id` op `kk_crud_overviews` met `ON DELETE SET NULL`, dus categorie verwijderen houdt alle overzichten als ongecategoriseerd behouden). De overzichtspagina toont een tabrij "Alle" + één tab per categorie (één horizontale rij, scrollbaar bij ruimtegebrek, nooit verticaal gestapeld); categoriewissel verloopt via URL-parameter `?category=<id>` met server-side filtering (de pagina is door searchParams dynamisch i.p.v. ISR — categoriewijzigingen zijn direct zichtbaar). Categorie aanmaken via "+", hernoemen en verwijderen via hover-menu per tab (bevestiging noemt dat overzichten blijven bestaan), verplaatsen van overzichten via het kaart-menu (FolderInput-icoon), en het aanmaakdialoog van nieuwe overzichten heeft een categorie-select vooringevuld met de actieve tab. (2) Supabase-sync: knop "Synchroniseren" op de CRUD-detailpagina haalt de actuele tabelstructuur op via de bestaande metadata-RPC's, saneert kolominstellingen (verborgen kolommen, volgorde, filters) tegen de actuele kolommen — alleen bewaard bij wijziging — en revalideert de detailroute: schemawijzigingen zijn zichtbaar na één klik, zonder het overzicht te verwijderen en opnieuw aan te maken. Feedback via toast ("Structuur bijgewerkt (n toegevoegd, m verwijderd)" / "Structuur is actueel"); bij fouten (tabel weg/onbereikbaar) verandert er niets. De sync-action ontvangt `knownColumns` (de door de pagina gerenderde kolommen) uitsluitend voor de diff-feedback; de pruning is server-autoritair.

**Nieuwe bestanden**:
- `supabase/migrations/024_crud_categories.sql` — tabel kk_crud_categories + RLS + 4 policies, indexen, updated_at-trigger, category_id op kk_crud_overviews (SET NULL); nog handmatig via SQL Editor te draaien (023 is gereserveerd voor 024-post-bijlagen)
- `src/actions/crud-categories.ts` — createCrudCategory (positie MAX+1), renameCrudCategory, deleteCrudCategory
- `src/lib/crud/schema-sync.ts` — pure helpers diffColumns + pruneColumnSettings (filters via bestaande pruneStaleFilters)
- `src/components/crud/CategoryTabs.tsx` — horizontale tabrij met aanmaak-, hernoem- en verwijder-dialogen
- `src/components/crud/SyncSchemaButton.tsx` — sync-knop met spinner + toast-feedback + router.refresh()
- `tests/e2e/crud-schema-sync-logic.spec.ts` — 11 unit-tests (diff + pruning incl. hernoemde-kolom edge case, mutatie-vrijheid)
- `tests/e2e/crud-categorieen.spec.ts` — 6 e2e-tests met login-skip-guards (tabrij, filter, hernoemen persisteert, preselect, verwijderen houdt overzichten, sync-knop + feedback)

**Aangepaste bestanden**:
- `src/actions/crud-overviews.ts` — category_id in get/create + setCrudOverviewCategory + syncCrudOverviewSchema (meta → prune → persist bij wijziging → revalidatePath detail + overzicht → added/removed)
- `src/app/(dashboard)/crud/page.tsx` — categorieën + overzichten parallel laden, ?category-filter, tabrij; revalidate-export vervallen (dynamisch door searchParams)
- `src/app/(dashboard)/crud/[crudId]/page.tsx` — SyncSchemaButton in beide actiebalk-varianten
- `src/components/crud/CreateCrudButton.tsx` + `CreateCrudDialog.tsx` — categorie-props, categorie-select ("Geen categorie" + lijst), category_id meegegeven aan createCrudOverview
- `src/components/crud/CrudOverviewCard.tsx` — hover-menu met Verplaatsen naar categorie (dialog met categorielijst, huidige gemarkeerd) naast bestaand verwijderen
- `src/types/database.types.ts` — CrudCategory-interface + kk_crud_categories-mapping + CRUDOverview.category_id

**Test**: `tests/e2e/crud-schema-sync-logic.spec.ts` (11 unit) + `tests/e2e/crud-categorieen.spec.ts` (6 e2e, login-gated). Volledige suite: 141 passed / 69 skipped (login-gated) / 0 failed. tsc + eslint groen. Fitness-check: FAIL:0 WARN:2 PASS:11 SKIP:5; migratie nog uitvoeren via SQL Editor (zie FITNESS.md).

## content-kalender (2026-10-14)

**Spec**: `specs/023-content-kalender/spec.md`
**Branch**: `023-content-kalender`

LinkedIn content-kalender onder nieuw nav-item "Content" (direct onder Uren): plan, schrijf en houd LinkedIn-posts bij voor het persoonlijke profiel — Knockout publiceert niets zelf, de status "Gepland" zet je handmatig na het inplannen in LinkedIn. Drie nieuwe tabellen (`kk_content_pillars`, `kk_content_slots`, `kk_content_posts`) met RLS in idempotente migratie `022_content_calendar.sql` (handmatig te draaien via SQL Editor). Alle kalenderlogica staat in pure module `src/lib/content/calendar.ts` (unit-testbaar): maandraster van hele weken, slotvoorkomens (alleen actieve slots van niet-gearchiveerde soorten, pas vanaf de Amsterdamse aanmaakdag), slotmatching per ISO-week + contentsoort (i-de post op volgorde vult het i-de voorkomen — verplaatsing binnen de week laat het slot dus gevuld), gemist/open-status, verlopen-markering, emoji-veilige tekentelling, hook-preview (derde regeleinde of 210 tekens), statusguards (Klaar/Gepland/Live vereisen niet-lege tekst ≤ 3.000, Gepland/Live datum+tijd, LinkedIn-URL-prefix) en de tijdregel bij slepen (slottijd > bestaande tijd > 08:00). Datalaag exact als /uren (SSR-prefetch + browser-reads, geen revalidatePath, SC-004): server actions in `src/actions/content.ts` valideren dezelfde statusregels server-side (API-bypass onmogelijk), het inplan-moment (`scheduled_on_linkedin_at`) wordt bij Gepland vastgelegd en bij terugkeer naar een lagere status gewist. UI: maandkalender met lege slots (klik = Concept-post met datum/tijd/soort, editor opent), ideeënbak met quick-add naast het raster, drag & drop (idee → dag, post → andere dag — gepland met toast "Pas de datum ook aan in LinkedIn", post → ideeënbak alleen bij Idee/Concept/Klaar, live niet sleepbaar, rollback + toast bij serverfout), post-editor (tekenteller rood > 3.000, hook-preview, Kopieer tekst, Ctrl/Cmd+S, in-app bevestigingen bij sluiten-met-wijzigingen en verwijderen), beheer-dialog "Soorten & slots" (naam/doelgroep/beschrijving/8 kleuren, archiveren, 7 dag-chips met tijd) en mobiele daglijst onder 768 px met de ideeënbak eronder.

**Nieuwe bestanden**:
- `supabase/migrations/022_content_calendar.sql` — 3 tabellen, RLS + 4 policies per tabel, indexen, updated_at-triggers, `unique (pillar_id, weekday)`, DB-check gepland/live ⇒ datum+tijd; nog handmatig via SQL Editor te draaien
- `src/lib/content/calendar.ts` — pure kalender- en slotlogica (geen React/Supabase)
- `src/lib/content/queries.ts` — contentKeys (pillars/month/ideas) + fetchers, maandquery over het volledige raster, fouten gooien
- `src/actions/content.ts` — 10 server actions (createPillar t/m deletePost), server-side validateStatusChange, geen revalidatePath
- `src/hooks/useContent.ts` — useQuery-hooks + mutaties; useMovePost optimistisch met snapshot-rollback + toast
- `src/components/content/` — ContentView (header, DndContext + DragOverlay, mobiele lijst), MonthGrid + MobileDayList, DayCell (+data-date), PostChip, SlotPlaceholder, IdeasPanel, PostEditorDialog, PillarsDialog, colors.ts (8 kleur-mapping met dark:)
- `src/app/(dashboard)/content/page.tsx` — SSR-prefetch (pillars, month, ideas) + HydrationBoundary
- `tests/e2e/content-calendar-logic.spec.ts` — 25 unit-tests (alle 12 quickstart-gevallen)
- `tests/e2e/content-calendar.spec.ts` — 5 e2e-tests met login-skip-guards

**Aangepaste bestanden**:
- `src/components/layout/AppShell.tsx` — nav-item "Content" (CalendarDays) direct na Uren, zelfde zichtbaarheid
- `src/types/database.types.ts` — ContentPillar/ContentSlot/ContentPost + Database-mapping + unies

**Test**: `tests/e2e/content-calendar-logic.spec.ts` (25 unit-tests) + `tests/e2e/content-calendar.spec.ts` (5 e2e). Volledige suite: 130 passed / 63 skipped (login-gated) / 0 failed. Fitness-check: FAIL:0 WARN:1 PASS:12 SKIP:5; migratie nog uitvoeren via SQL Editor (zie FITNESS.md).

## command-center-starred-kanban (2026-10-06)

**Spec**: `specs/022-command-center-starred-kanban/spec.md`
**Branch**: `022-command-center-starred-kanban`

De platte "Gesterde items"-lijst op het command center is vervangen door een kanban bord met precies de vaste kolommen Backlog / Doing / Done. Het bord is een weergave-aggregatie: elke kaart is de bestaande, gesterde top-level kaart uit één van de borden (geen kopie), gelabeld met het bronbord (uppercase klein label) en gesorteerd per kolom op bronbordnaam dan positie. Kolomtoewijzing via hoofdletterongevoelige match op de bronkolomnaam (fallback Backlog). Sleep een kaart naar een andere kolom → nieuwe server action `moveStarredCardByColumn` zoekt de gelijknamige kolom op het bronbord, berekent de append-positie en roept de bestaande RPC `kk_move_card` aan (Done-regel blijft: ster wordt uitgezet, kaart verdwijnt dan uit het CC-bord) gevolgd door `revalidatePath` op `/command-center` én `/boards/<id>` — mutatie persistent op beide weergaven. Omgekeerde sync: bronbord-mutaties (`moveCard`) revalideren nu ook `/command-center`, en de CC-kolom wordt bij elke load uit de actuele kolomnaam afgeleid. Kaartklik opent de bestaande `CardDetailModal` (subtasks + de drie kolommen van het bronbord). Lege staat behoudt de bestaande uitleg-tekst.

**Nieuwe bestanden**:
- `src/components/command-center/StarredKanbanSection.tsx` — CC-bord: 3 droppable kolommen, draggable kaarten met bronbord-label, DndContext + DragOverlay, optimistische update met rollback + toast, CardDetailModal-integratie
- `tests/e2e/command-center-kanban.spec.ts` — 4 e2e-tests (kolomstructuur Backlog/Doing/Done in volgorde, lege staat, kaart-in-kolom + bronbord-label, drag-sync naar bronbord persistent) met login-skip-guards

**Aangepaste bestanden**:
- `src/app/(dashboard)/command-center/page.tsx` — nieuwe query: gesterde top-level kaarten (`is('parent_id', null)`) met kolom+board join, subtasks per kaart, kolommen per bronbord; exports `StarredKanbanCard`/`StarredBoardColumns` types
- `src/components/command-center/CommandCenterClient.tsx` — `StarredKanbanSection` i.p.v. `StarredSection`
- `src/actions/starred.ts` — `moveStarredCardByColumn` action (guards + ILIKE-kolomlookup + append-positie + `kk_move_card` RPC + dubbele revalidatePath); `UntypedClient`-workaround verwijderd (hergebruik `getAuthenticatedClient()`)
- `src/actions/cards.ts` — `moveCard` revalideert nu ook `/command-center` (omgekeerde sync)
- `tests/e2e/kanban.spec.ts` — `/command-center route` describe herschreven naar bord-weergave (kolomkop-assertions i.p.v. platte-lijst/link-assertions)

**Test**: `tests/e2e/command-center-kanban.spec.ts` — 4 tests + herschreven kanban.spec.ts. Volledige suite: 98 passed / 1 failed (pre-existing, `decimal-helper.spec.ts:156`, niet gerelateerd) / 58 skipped (login-gated). Geen schema-wijzigingen; F-01 RLS ongewijzigd.

## standardize-board-columns (2026-10-06)

**Spec**: `specs/021-standardize-board-columns/spec.md`
**Branch**: `021-standardize-board-columns`

Alle borden krijgen de vaste kolomstructuur Backlog / Doing / Done. (1) Case-bugfix: de collapse-initialisatie in `KanbanColumn.tsx` vergeleek `column.name === 'done'` (case-sensitive) terwijl de kolom `Done` heet — de Done-kolom startte daardoor nooit ingeklapt; nu `trim().toLowerCase() === 'done'`, consistent met de `ILIKE 'done'`-semantiek van de bestaande RPC's. Done start bij elk bordbezoek ingeklapt (titel + aantal zichtbaar), handmatig uit-/inklappen blijft mogelijk, herladen reset naar ingeklapt. (2) `createBoard` maakt nieuwe borden met exact Backlog(0)/Doing(1)/Done(2) — Review vervalt. (3) Migratie `021_standardize_board_columns.sql` normaliseert bestaande borden: case-varianten canoniseren, duplicaat-kolommen mergen (kaarten naar canonieke kolom), kaarten uit niet-standaard kolommen (bijv. Review) naar Doing verplaatsen met behoud van volgorde, subtasks volgen de parent-kolom, posities hernormaliseren — atomair en idempotent, geen kaartverlies. (4) Kolom-CRUD verwijderd (`columns.ts`, `AddColumnForm.tsx` en de usage in `KanbanBoard.tsx`) zodat de vaste structuur niet breekbaar is; drag-and-drop van kaarten tussen de drie kolommen blijft ongewijzigd werken.

**Nieuwe bestanden**:
- `supabase/migrations/021_standardize_board_columns.sql` — éénmalige normalisatie (uitgevoerd op productie via SQL Editor op 2026-10-06, incl. 42P20-runtime-fix: window functions verplaatst naar numbered CTEs, commit `fdfd264`)
- `tests/e2e/board-standard-columns.spec.ts` — 4 e2e-tests (nieuw bord = exact Backlog/Doing/Done, geen "Kolom toevoegen"-knop, Done ingeklapt→uitklapbaar→reset na herladen, kaartteller zichtbaar) met login-skip-guards

**Aangepaste bestanden**:
- `src/actions/boards.ts` — `createBoard` insert 3 kolommen i.p.v. 4 (Review weg)
- `src/components/kanban/KanbanColumn.tsx` — case-bugfix collapse-initialisatie
- `src/components/kanban/KanbanBoard.tsx` — AddColumnForm/createColumn-import, `handleAddColumn` en dode `refreshBoard` verwijderd
- `tests/e2e/regression.spec.ts` — kolomvolgorde-test naar Backlog/Doing/Done + exact-3-kolommen assert; verouderde "kolom aanmaken"-test verwijderd
- `tests/e2e/kanban.spec.ts` — comment bijgewerkt (geen Review meer)

**Verwijderde bestanden**:
- `src/actions/columns.ts` — createColumn (en dode updateColumn/deleteColumn/reorderColumns)
- `src/components/kanban/AddColumnForm.tsx`

**Test**: `tests/e2e/board-standard-columns.spec.ts` — 4 tests. Migratie uitgevoerd; post-checks: elk bord exact 3 kolommen (Backlog/Doing/Done, posities 0/1/2), RLS enabled, 0 kaartverlies. Volledige suite na alle fixes: 105 passed / 58 skipped / 0 failed (decimal-helper-suite hersteld in `9c629ac`).

## extern-exact-link (2026-09-23)

**Spec**: `specs/020-extern-exact-link/spec.md`
**Branch**: `020-extern-exact-link`

Externe link naar het Exact-accountingportaal toegevoegd onder de "Extern"-header in de sidebar. Nieuw item "Exact" met URL `https://portaal.hrsg.nl/`, calculator-icoon, opent in een nieuw tabblad (`rel="noopener noreferrer"`) — visueel consistent met de 12 bestaande externe links (Amfico, Darwin, Grafana, etc.). Zichtbaar in zowel de desktop-sidebar als de mobiele drawer.

**Nieuwe bestanden**:
- `tests/e2e/extern-exact-link.spec.ts` — 3 e2e-tests (zichtbaarheid onder Extern-header, href + target=_blank + popup-URL, mobiele drawer) met login-skip-guards

**Aangepaste bestanden**:
- `src/components/layout/AppShell.tsx` — `Calculator` toegevoegd aan lucide-react import + één item in `externalLinks`-array

**Test**: `tests/e2e/extern-exact-link.spec.ts` — 3 tests (geskipt zonder sessie, conform bestaand patroon). Volledige suite: 98 passed / 1 failed (pre-existing, `decimal-helper.spec.ts:156`, niet gerelateerd) / 51 skipped (login-gated).

## auth-signup-disabled (2026-09-22)

**Spec**: geen (bugfix, zie `decisions/2026-09-22-registratie-uitgeschakeld.md`)
**Branch**: `019-crud-column-order-new-record`

Registratie definitief uitgeschakeld (defense in depth, single-user app):
1. Supabase Auth-instelling `disable_signup=true` op productieproject `ythjnatklbnjtvvgpwlr` (geverifieerd via `GET /auth/v1/settings`) — blokkeert signUp en magic-link-signup server-side.
2. DB-trigger `kk_block_new_signups` (BEFORE INSERT op `auth.users`, migration 019) — backstop die ook admin.createUser, invites en dashboard "Add user" weigert. Bestaande accounts (wachtwoord, magic link, wachtwoord-reset) raken `auth.users` niet met INSERT en blijven werken.
3. `shouldCreateUser: false` in `signInWithOtp` (LoginForm.tsx) + neutrale toast-melding ("Als dit adres bekend is, ontvang je een inloglink.") voor succes én error — geen account-enumeration; echte fouten alleen naar console.

**Nieuwe bestanden**:
- `supabase/migrations/019_block_new_signups.sql` — trigger-backstop (toegepast op productie via SQL Editor op 2026-09-22)
- `tests/e2e/auth-signup-disabled.spec.ts` — 2 tests: API (disable_signup===true) + UI (neutrale melding, geen "Signups not allowed")
- `decisions/2026-09-22-registratie-uitgeschakeld.md` — beslissing + procedure voor tijdelijk account toevoegen

**Aangepaste bestanden**:
- `src/components/auth/LoginForm.tsx` — `shouldCreateUser: false` + neutrale melding + console.error i.p.v. error-toast
- `.gitignore` — `test-results/` + `playwright-report/` toegevoegd (was UTF-16-corrupt, nu hersteld)
- `.gitattributes` — `*.sh eol=lf` (fitness-check.sh brak op CRLF)
- `knowledge/auth/` + `quality/auth/criteria.md` — knowledge architecture entry

**Test**: `tests/e2e/auth-signup-disabled.spec.ts` — 2/2 groen. Volledige suite: 97 passed / 1 failed (pre-existing, `decimal-helper.spec.ts:156`, niet auth-gerelateerd) / 43 skipped (login-gated).

## crud-column-order-new-record (2026-09-22)

**Spec**: `specs/019-crud-column-order-new-record/spec.md`
**Branch**: `019-crud-column-order-new-record`

De per-gebruiker opgeslagen kolomvolgorde (drag-and-drop in tabelkoppen, feature 015) wordt nu ook toegepast in het aanmaak- en bewerkformulier van records. Eerder gebruikte het formulier de ruwe database-volgorde, terwijl de tabelweergave de gesleepte volgorde toonde. Nu geeft `GenericTable` dezelfde memoized `orderedColumns`-array (via `applyColumnOrder`) door aan `DynamicForm`, zodat velden in het formulier in exact dezelfde volgorde staan als de tabelkolommen. Omdat aanmaken en bewerken één gedeeld formulier-component gebruiken, geldt de volgorde automatisch voor beide flows. Nieuwe kolommen verschijnen achteraan; verborgen kolommen blijven uitgesloten; zonder opgeslagen volgorde geldt de standaard database-volgorde.

**Nieuwe bestanden**:
- `tests/e2e/crud-form-order.spec.ts` — 3 e2e-tests (aanmaakformulier = tabelkopvolgorde, bewerkformulier = aanmaakformulier, terugval zonder opgeslagen volgorde) met login-skip-guards

**Aangepaste bestanden**:
- `src/components/db-explorer/GenericTable.tsx` — één regel: `<DynamicForm columns={orderedColumns}>` i.p.v. `columns={columns}`

**Test**: `tests/e2e/crud-form-order.spec.ts` — 3 tests (subsequence-check kopvolgorde vs. formuliervelden, create/edit-consistentie, fallback). Onderliggende `applyColumnOrder`-suite: 17/17 groen.

## crud-column-filters (2026-09-22)

**Spec**: `specs/018-crud-column-filters/spec.md`
**Branch**: `018-crud-column-filters`

Filterbare kolommen in CRUD-overzichten met stateful (persistente) filters. Per kolom een filterpopover in de kolomkop met kolomtype-bewuste operatoren: tekst (bevat/gelijk, case-insensitive), getal (vergelijkingen + tussen), datum (vergelijkingen + tussen), boolean (ja/nee). Meerdere filters combineren met EN. Filters worden per gebruiker per CRUD-overzicht opgeslagen in `kk_crud_overviews.column_filters` (JSONB) en server-side toegepast via PostgREST, zodat paginatie en totaaltelling correct blijven. Verwijderde kolommen worden automatisch uit opgeslagen filters gepruned; filters op verborgen kolommen blijven actief met zichtbare indicatie. "Wis alle filters"-knop + leegstaat met wis-actie bij nul resultaten.

**Nieuwe bestanden**:
- `src/lib/column-filters.ts` — pure filter-engine: `filterKindForColumn`, `availableOps`, `isFilterComplete`, `matchesFilter`, `filterRows`, `pruneStaleFilters`, `countActiveFilters`, `isActiveFilterOnHiddenColumns`
- `src/components/crud/ColumnFilterPopover.tsx` — per-kolom filterbesturing (op-selectie, waarde-input, tussen tweede waarde, wissen/klaar)
- `supabase/migrations/018_crud_overviews_column_filters.sql` — `column_filters JSONB NOT NULL DEFAULT '{}'` op `kk_crud_overviews`
- `tests/e2e/column-filters.spec.ts` — 30 unit-tests voor de filter-engine

**Aangepaste bestanden**:
- `src/types/database.types.ts` — `CRUDOverview.column_filters` + `ColumnFilter`/`ColumnFilterOp` types
- `src/actions/crud-overviews.ts` — `column_filters` in select + `updateCrudOverview`
- `src/actions/local-db.ts` — `getLocalTableRecords` accepteert `filters` + `columns`, past PostgREST-operators server-side toe (`ilike`, `eq`, `gt/gte/lt/lte`, between via gte+lte)
- `src/components/db-explorer/GenericTable.tsx` — `filters`/`onFiltersChange` props, filterknoppen in kolomkoppen, herlaad bij filterwijziging, reset naar pagina 1, "Wis filters (n)"-knop, verborgen-filter-indicatie, gefilterde leegstaat
- `src/components/db-explorer/DraggableTableHeader.tsx` — optionele `renderFilter` per kolomkop (naast drag-handle)
- `src/components/db-explorer/LocalDynamicTable.tsx` — `filters`/`onFiltersChange` doorgeven, `columns` aan `getLocalTableRecords`
- `src/components/crud/CrudTableWrapper.tsx` — `handleFiltersChange` persisteert via `updateCrudOverview`
- `src/app/(dashboard)/crud/[crudId]/page.tsx` — leest `column_filters`, prune't stale filters, laadt initiële pagina gefilterd bij opgeslagen filters

**Test**: `tests/e2e/column-filters.spec.ts` — 30 tests (filter-kind detectie, operatoren per type, completeness, matching incl. between/case-insensitiviteit, EN-combinatie, pruning, hidden-kolom-detectie). Volledige suite: 94 passed.

## fix-dark-dropdown-text (2026-09-22)

**Spec**: `specs/017-fix-dark-dropdown-text/spec.md`
**Branch**: `017-fix-dark-dropdown-text`

In dark mode werden `<option>` elementen in alle dropdowns onleesbaar: witte tekst (geërfd van `--foreground`) op een browser-native uitklaplijst-achtergrond. Fix: expliciete `color: black` + `backgroundColor: white` op elk `<option>` element in de herbruikbare `Select`-component. Het gesloten `<select>` veld behoudt thema-styling (donkere bg + lichte tekst in dark mode). Geldt voor alle 6+ locaties waar `Select` wordt gebruikt: thema-selector, uren-invoer, uren-geschiedenis, client-beheer, db-explorer, current section.

**Nieuwe bestanden**: geen

**Aangepaste bestanden**:
- `src/components/ui/select.tsx` — inline `style` op `<option>` elementen (color + backgroundColor)

**Test**: `tests/e2e/dark-dropdown.spec.ts` — 4 tests (dark mode optie-leesbaarheid, gesloten veld thema-styling, light mode geen regressie, uren-formulier dropdown)

## crud-date-defaults (2026-08-29)

**Spec**: `specs/014-crud-date-defaults/spec.md`
**Branch**: `014-crud-date-defaults`

Bij het openen van een "Nieuw record"-formulier in de CRUD-interface worden datum-, timestamp- en time-velden automatisch gevuld met de huidige datum/tijd, tenzij de kolom al een expliciete database-`DEFAULT` heeft. Bij bewerken van bestaande records blijven de oorspronkelijke waarden staan. Time-velden krijgen nu ook een `<input type="time">` in plaats van een plain text-input.

**Nieuwe bestanden**:
- `src/lib/date-defaults.ts` — pure helpers: `isDateColumn`, `isTimestampColumn`, `isTimeColumn`, `todayISO`, `nowLocalDateTime`, `nowLocalTime`, `buildDateDefaults`
- `tests/e2e/date-defaults.spec.ts` — 18 unit-tests voor de helper-module

**Aangepaste bestanden**:
- `src/components/db-explorer/DynamicForm.tsx` — merge `buildDateDefaults(columns)` in initial `values` bij create-mode (lege `initialValues`)
- `src/components/db-explorer/FormFieldMapper.tsx` — nieuwe `isTime`-branch met `<Input type="time">` voor `time`/`timetz`-kolommen

**Test**: `tests/e2e/date-defaults.spec.ts` — 18 tests (alle groen)

## save-success-checkmark (2026-08-17)

**Spec**: `specs/013-save-success-checkmark/spec.md`
**Branch**: `013-save-success-checkmark`

Groen vinkje na opslaan in de kaartdetail-dialoog (`CardDetailModal`). Zodra de gebruiker op "Opslaan" klikt en de `updateCard`-call slaagt, verandert de knop direct in een groen vinkje met label "Opgeslagen" op dezelfde positie. Na 2000ms verandert het vinkje automatisch terug naar de knop. Bij een nieuwe veldwijziging verdwijnt het vinkje direct. Bij een mislukte opslag blijft de knop zichtbaar en verschijnt een foutmelding. Bij sluiten van de dialoog vóór voltooiing van de opslag verschijnt er geen vinkje bij heropenen.

**Nieuwe bestanden**: geen

**Aangepaste bestanden**:
- `src/components/kanban/CardDetailModal.tsx` — `isSaved`-state + `savedTimerRef`, `Check`-icoon, `handleSave`-succes-branch met `if (!open) return`, knop/vinkje-swap, reset-`useEffect` bij veldwijziging, cleanup-`useEffect` bij unmount, reset bij nieuwe kaart
- `tests/e2e/regression.spec.ts` — 3 nieuwe regressietests: "kaart opslaan toont groen vinkje", "vinkje verdwijnt bij nieuwe wijziging", "mislukte opslag toont geen vinkje"

**Test**: `tests/e2e/regression.spec.ts` — 3 nieuwe tests binnen `test.describe('kaart bewerken', ...)`

## command-center-priorities (2026-07-28)

**Spec**: `specs/011-command-center-priorities/spec.md`
**Branch**: `011-command-center-priorities`

Top 3 bewerkbare prioriteiten op het command center. Drie vrije-tekst velden, per gebruiker opgeslagen in Supabase. Sectie staat boven de gesterde items met een "Opslaan"-knop die alleen actief is bij wijzigingen.

**Nieuwe bestanden**:
- `supabase/migrations/013_command_center_priorities.sql` — kk_priorities tabel + RLS
- `src/actions/priorities.ts` — getPriorities + savePriorities server actions
- `src/hooks/usePriorities.ts` — TanStack Query hooks
- `src/components/command-center/PrioritiesSection.tsx` — 3 velden + opslaan

**Aangepaste bestanden**:
- `src/types/database.types.ts` — Priority interface + kk_priorities tabel
- `src/components/command-center/CommandCenterClient.tsx` — PrioritiesSection boven StarredSection

## uren-deferred-endtime (2026-07-28)

**Spec**: `specs/010-uren-deferred-endtime/spec.md`
**Branch**: `011-uren-deferred-endtime`

Voorwaardelijke eindtijd bij uren-invoer: sla een urenregel op met alleen starttijd (geen eindtijd) en vul de eindtijd later aan via de bewerkmodus. Lopende regels zijn herkenbaar aan een gele "Eindtijd open" badge en tellen niet mee in dashboard/omzet totdat ze zijn afgerond.

**Nieuwe bestanden**:
- `supabase/migrations/012_hours_allow_zero.sql` — laat `hours = 0` toe (CHECK >= 0 i.p.v. > 0)

**Aangepaste bestanden**:
- `src/actions/hours.ts` — `createEntry` en `updateEntry` ondersteunen `end_time = null` + `hours = 0`; dashboard/omzet tellen alleen `hours > 0` mee
- `src/components/hours/HoursEntryForm.tsx` — eindtijd optioneel, label "Eindtijd (optioneel)", placeholder "Eindtijd ontbreekt"
- `src/components/hours/HoursHistory.tsx` — "Eindtijd open" badge + gele accent voor lopende regels, bewerkmodus eindtijd-aanvullen
- `tests/e2e/hours.spec.ts` — regressietest "eindtijd-label toont optioneel"

## uren-privacy-toggle (2026-07-28)

**Spec**: `specs/009-uren-privacy-toggle/spec.md`
**Branch**: `011-uren-privacy-toggle`

Privacy-toggle in de uren-tab waarmee alle euro-bedragen (omzet, uurtarieven, regeltotalen) met één klik verborgen worden. In plaats van elk bedrag toont het systeem een doorgestreept €-symbool. Voorkeur wordt per browser bewaard (localStorage via Zustand persist).

**Nieuwe bestanden**:
- `src/store/privacyStore.ts` — Zustand store met persist
- `src/components/hours/EuroSymbol.tsx` — helper: toont €-bedrag of doorgestreept €
- `src/components/hours/PrivacyToggle.tsx` — toggle-knop voor in uren-tab header

**Aangepaste bestanden**:
- `src/components/hours/HoursView.tsx` — toggle in header
- `src/components/hours/HoursDashboard.tsx` — RevenueCard via EuroSymbol
- `src/components/hours/HoursHistory.tsx` — dagtotalen + regeltotalen via EuroSymbol
- `src/components/hours/ClientManageDialog.tsx` — uurtarief-weergave via EuroSymbol

**Test**: `tests/e2e/hours.spec.ts` — regressietest "privacy-toggle verbergt en toont euro-bedragen"
