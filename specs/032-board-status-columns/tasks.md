# Tasks: Vier vaste bordkolommen met een statusveld per kaart

**Input**: Design documents from `/specs/032-board-status-columns/`

**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md), [research.md](./research.md), [data-model.md](./data-model.md), [contracts/status-contract.md](./contracts/status-contract.md), [quickstart.md](./quickstart.md)

**Tests**: inbegrepen — `AGENTS.md` §Regression Test Rule verplicht tests bij wijzigingen aan Supabase-acties, queries en `revalidatePath`. Playwright e2e met de bestaande `skipIfNotLoggedIn`-guard.

**Organization**: taken gegroepeerd per user story zodat elke story apart implementeerbaar en testbaar is.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: parallel uitvoerbaar (ander bestand, geen afhankelijkheid van onvoltooide taken)
- **[Story]**: US1 / US2 / US3 uit spec.md
- Paden zijn repository-relatief

## Path Conventions

Single project (Next.js App Router): `src/`, `supabase/migrations/`, `tests/e2e/`, docs in `specs/032-board-status-columns/`.

---

## Phase 1: Setup

**Purpose**: nulmeting vastleggen zodat kaartverlies aantoonbaar is uitgesloten (quickstart §0)

- [X] T001 Voer pre-checks 1–3 uit quickstart §0 uit via Supabase MCP (`execute_sql`, project `ythjnatklbnjtvvgpwlr`) en noteer de uitkomst (8 borden / 24 kolommen / 159 kaarten) in `specs/032-board-status-columns/quickstart.md` onder "Uitgangssituatie"

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: de statuskolom in de database en de gedeelde statusdefinitie waar alle drie de user stories op steunen

**⚠️ CRITICAL**: geen user story kan beginnen voordat deze fase klaar is

- [X] T002 [P] Schrijf `supabase/migrations/028_board_status_columns.sql`: `status text NOT NULL DEFAULT 'todo'` op `kk_columns` + CHECK-constraint op `('todo','in_progress','waiting','done')`, backfill van bestaande kolommen op naam (case-insensitive `backlog→todo`, `doing→in_progress`, `done→done`), Waiting invoegen op positie 2 als die ontbreekt, posities hernummeren naar Backlog 0 / Doing 1 / Waiting 2 / Done 3 — atomair `DO`-blok per bord, idempotent, géén kaarten verplaatsen
- [X] T003 [P] Maak `src/lib/kanban/status.ts` met `ColumnStatus` (`'todo' | 'in_progress' | 'waiting' | 'done'`), `COLUMN_STATUS_LABELS`, `DEFAULT_BOARD_COLUMNS` (vier regels: naam/positie/status) en `statusLabel(status)` met fallback naar het `todo`-label
- [X] T004 Voeg `status: ColumnStatus` toe aan `KColumn` in `src/types/database.types.ts` (import uit `src/lib/kanban/status.ts`)
- [X] T005 Voer migratie 028 uit (`supabase/migrations/028_board_status_columns.sql`) via Supabase MCP `apply_migration`, anders de SQL Editor, en draai post-checks 1–5 uit quickstart §2; verwacht 32 kolommen, 159 kaarten, 0 ongeldige statussen, RLS aan
- [X] T006 Draai `npx tsc --noEmit` over `src/lib/kanban/status.ts` en `src/types/database.types.ts` en los eventuele typefouten uit T003/T004 op

**Checkpoint**: database heeft vier kolommen met status; de app compileert; user stories kunnen beginnen

---

## Phase 3: User Story 1 - Elk bord heeft vier vaste kolommen (Priority: P1) 🎯 MVP

**Goal**: elk bord, bestaand en nieuw, toont exact Backlog / Doing / Waiting / Done met het statuslabel onder de kolomnaam; Done start ingeklapt, Waiting uitgeklapt; geen kolombeheer

**Independent Test**: open een bestaand en een nieuw bord en controleer vier kolommen in volgorde, de statusteksten, de inklapstand, en dat er nergens een kolom toe te voegen, te hernoemen of te verwijderen is

### Tests for User Story 1 ⚠️

> Schrijf deze tests eerst en laat ze falen op de huidige drie kolommen

- [X] T007 [P] [US1] Werk `tests/e2e/board-standard-columns.spec.ts` bij: exact vier kolommen in volgorde Backlog/Doing/Waiting/Done, statustekst zichtbaar per kolom, Done start ingeklapt, Waiting start uitgeklapt, geen "Kolom toevoegen"-knop
- [X] T008 [P] [US1] Werk `tests/e2e/kanban.spec.ts` bij: de bordpagina-test assert de vier kolomnamen in volgorde (de command-center-asserts in hetzelfde bestand volgen in T022, omdat die van US3 afhangen)
- [X] T009 [P] [US1] Werk `tests/e2e/regression.spec.ts` bij: de kolomvolgorde-test (feature 021) assert vier namen inclusief Waiting

### Implementation for User Story 1

- [X] T010 [US1] Werk `src/actions/boards.ts` bij: `createBoard` insert de vier kolommen uit `DEFAULT_BOARD_COLUMNS` (naam, positie, status) in plaats van drie hardcoded rijen
- [X] T011 [US1] Werk `src/components/kanban/KanbanColumn.tsx` bij: prop-type uitbreiden met `status`, initiële inklapstand op `column.status === 'done'` (naamvergelijking weg), statuslabel onder de kolomnaam tonen via `statusLabel` wanneer de kolom uitgeklapt is
- [X] T012 [US1] Werk `src/components/kanban/KanbanBoard.tsx` bij: `columns`-proptype uitbreiden met `status` zodat `KanbanColumn` en `useKanbanDrag` de kolomstatus krijgen (`deadline: null` in de optimistische kaart blijft staan tot T027, omdat het `Card`-type het veld nog verplicht heeft)
- [X] T013 [US1] Werk `src/hooks/useKanbanDrag.ts` bij: `isDoneColumn` bepalen met de status van de doelkolom (`columns`-prop krijgt `status`) in plaats van `name.toLowerCase() === 'done'`
- [X] T014 [US1] Draai `npx playwright test board-standard-columns kanban regression` en `npx tsc --noEmit` over `src/components/kanban/` en `src/hooks/useKanbanDrag.ts`; beide groen

**Checkpoint**: vier kolommen werken en zijn getest; deadline staat hier nog op de kaarten (US2)

---

## Phase 4: User Story 2 - Status in plaats van deadline op een kaart (Priority: P1)

**Goal**: het kaartdetailvenster en het snel vastleggen tonen geen deadline meer; het detailvenster toont een read-only status met het label van de kolom; de kaarttegel toont geen datum meer

**Independent Test**: open een kaart in Backlog → rij "Status: Nog te doen", geen deadline-veld; sleep naar Waiting → status wordt "Wachten op reactie"; herlaad → status klopt; snel vastleggen vraagt geen deadline

### Tests for User Story 2 ⚠️

- [X] T015 [US2] Maak `tests/e2e/board-status-field.spec.ts` met login-skip-guard: (a) detailvenster toont `data-testid="card-status"` met het label van de kolom en géén "Deadline"-label of `input[type="date"]`, (b) kaarttegel toont geen datum, (c) slepen naar Waiting wijzigt de status en die blijft na herladen, (d) snel vastleggen heeft geen deadline-veld

### Implementation for User Story 2

- [X] T016 [US2] Werk `src/components/kanban/CardDetailModal.tsx` bij: `deadline` uit de `card`-prop en uit de state/effecten, deadline-input vervangen door een read-only statusrij (`Badge` met `data-testid="card-status"` en `statusLabel(card.status)`), deadline-regel bij subtaken verwijderen, `deadline` uit de `updateCard`-payload halen
- [X] T017 [P] [US2] Werk `src/components/kanban/KanbanCard.tsx` bij: beide deadline-blokken verwijderen (hoofdkaart en `SubtaskCard`)
- [X] T018 [P] [US2] Werk `src/components/tasks/QuickCaptureWidget.tsx` bij: deadline-state, deadline-veld, kalendericoon en de `deadline`-parameter in `createCard` verwijderen
- [X] T019 [P] [US2] Werk `src/actions/cards.ts` bij: `deadline` uit de signatures van `createCardInColumn` en `createCard` en uit de `p_deadline`-parameters van beide RPC-aanroepen (RPC-default vangt dit op)
- [X] T020 [US2] Werk `src/components/kanban/KanbanBoard.tsx` bij: geef aan `CardDetailModal` de `status` van de kolom van de geselecteerde kaart mee (`columns.find(c => c.id === card.column_id)?.status ?? 'todo'`) en verwijder `deadline` uit de props (depends op T016)
- [X] T021 [US2] Draai `npx playwright test board-status-field kanban` en `npx tsc --noEmit` over `src/components/kanban/` en `src/actions/cards.ts`; beide groen

**Checkpoint**: US1 + US2 leveren de volledige gebruikersvraag; deadline is uit de interface verdwenen

---

## Phase 5: User Story 3 - Status blijft overal consistent (Priority: P2)

**Goal**: het kanban-overzicht op het command center toont dezelfde vier kolommen en statussen; verplaatsen in het command center werkt ook naar Waiting en blijft synchroon met het bronbord

**Independent Test**: sleep een gesterde kaart in het command center naar Waiting → het bronbord toont dezelfde kolom en status; omgekeerd idem; een kaart naar Done verliest zijn ster

### Tests for User Story 3 ⚠️

- [X] T022 [P] [US3] Werk `tests/e2e/command-center-kanban.spec.ts` bij: vier kolommen in volgorde, drag-sync naar Waiting in plaats van Doing, en het bestaande Done-gedrag blijft gedekt; werk in `tests/e2e/kanban.spec.ts` de command-center-kolomasserts bij naar vier kolommen (Waiting toevoegen bij de `h3:has-text(...)`-regels en de `for (const name of [...])`-lus)

### Implementation for User Story 3

- [X] T023 [P] [US3] Werk `src/actions/starred.ts` bij: `StarredTargetColumn` uitbreiden met `'Waiting'` (de `ilike('name', targetColumn)`-lookup in `moveStarredCardByColumn` blijft ongewijzigd)
- [X] T024 [US3] Werk `src/app/(dashboard)/command-center/page.tsx` bij: `status` toevoegen aan de nested select (`kk_columns!inner(id, name, position, status, ...)`) en aan `StarredKanbanCard`/`StarredCardRow`, `deadline` uit beide interfaces en uit de mapping halen
- [X] T025 [US3] Werk `src/components/command-center/StarredKanbanSection.tsx` bij: `COLUMN_NAMES` en de gegroepeerde record naar vier kolommen, `mapToCcColumn` Waiting laten herkennen, `status` doorgeven aan `CardDetailModal`, deadline-weergave en `deadline` in `handleCardUpdated`/de modal-props verwijderen
- [X] T026 [US3] Draai `npx playwright test command-center-kanban` en `npx tsc --noEmit` over `src/app/(dashboard)/command-center/page.tsx` en `src/components/command-center/StarredKanbanSection.tsx`; beide groen

**Checkpoint**: alle drie de user stories werken onafhankelijk en de status is op beide schermen identiek

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: dode deadline-resten opruimen, documentatie en kwaliteitsgate

- [X] T027 [P] Verwijder `deadline` uit het `Card`-interface in `src/types/database.types.ts` en haal de dan overbodige `deadline: null` uit de optimistische kaart in `src/components/kanban/KanbanBoard.tsx` (alle consumenten zijn nu weg)
- [X] T028 Controleer met `Select-String -Path src\**\*.ts,src\**\*.tsx -Pattern "deadline"` dat er geen enkele verwijzing meer in `src/` staat; los resten op (depends op T027)
- [X] T029 Draai `npx tsc --noEmit` en de volledige suite `npx playwright test`; verwacht 0 failures
- [X] T030 [P] Werk `FEATURES.md` bij met feature 032 (kolommen, statusveld, deadline-verwijdering, testdekking)
- [X] T031 [P] Werk `knowledge/kanban/knowledge.md` en `knowledge/kanban/rules.md` bij: vier kolommen, status als kolomgegeven, done-detectie op status in plaats van naam
- [X] T032 Werk `FITNESS.md` bij na `scripts/fitness-check.sh` (indien aanwezig) + Supabase MCP-controle op RLS van `kk_columns`/`kk_cards`
- [ ] T033 Doorloop de handmatige verificatie 1–8 uit `specs/032-board-status-columns/quickstart.md` §4
- [X] T034 Commit met `feat(kanban): vier vaste kolommen met status per kolom` (conventionele commit, root cause en impact in de body)

---

## Phase 7: Follow-up na oplevering

**Purpose**: correctie op basis van gebruikersfeedback (2026-12-22)

- [X] T035 [US2] Verwijder de statusbadge uit `src/components/kanban/CardDetailModal.tsx` en de `status`-prop uit beide aanroepers (`KanbanBoard.tsx`, `StarredKanbanSection.tsx`): de gebruiker wil op de kaart zelf geen deadline én geen status; de status blijft in het kolomhoofd
- [X] T036 [US2] Werk `tests/e2e/board-status-field.spec.ts` bij: het detailvenster bevat geen deadline én geen status; de drag-test verifieert de status via het kolomhoofd in plaats van via het venster
- [X] T037 Werk `spec.md`, `contracts/status-contract.md`, `knowledge/kanban/knowledge.md`, `FEATURES.md` en `FITNESS.md` bij met de bijstelling (status alleen in het kolomhoofd)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: start direct
- **Foundational (Phase 2)**: na Setup — **blokkeert alle user stories**; T005 hangt af van T002, T006 van T003+T004
- **User Stories (Phase 3–5)**: na Foundational; US1 → US2 → US3 in prioriteitsvolgorde
- **Polish (Phase 6)**: na US1–US3; T027 → T028 → T029

### User Story Dependencies

- **US1 (P1)**: alleen afhankelijk van Foundational
- **US2 (P1)**: afhankelijk van Foundational; raakt `KanbanBoard.tsx` dat US1 al heeft aangepast (T012 → T020), dus na US1 uitvoeren
- **US3 (P2)**: afhankelijk van Foundational + T016/T025-modalcontract; raakt `command-center/page.tsx` en `StarredKanbanSection.tsx`, onafhankelijk van US1-bestanden

### Within Each User Story

- Tests eerst (T007–T009, T015, T022) en aantoonbaar rood op de oude situatie
- Daarna implementatie, dan de story-specifieke testrun

### Parallel Opportunities

- **Foundational**: T002 en T003 naast elkaar (ander bestand); T004 wacht op T003
- **US1 tests**: T007, T008, T009 tegelijk (drie spec-bestanden)
- **US2 implementatie**: T017, T018, T019 tegelijk (drie losse bestanden)
- **US3 start**: T022 en T023 tegelijk (spec-bestand vs. server action)
- **Polish**: T027, T030, T031 tegelijk (types vs. documentatie)

---

## Parallel Example: User Story 2

```bash
# Start alle drie de losse bestandswijzigingen tegelijk:
Task: "T017 KanbanCard.tsx — deadline-blokken verwijderen"
Task: "T018 QuickCaptureWidget.tsx — deadline-veld verwijderen"
Task: "T019 src/actions/cards.ts — deadline-parameter verwijderen"
```

## Parallel Example: User Story 1 (tests)

```bash
Task: "T007 board-standard-columns.spec.ts — vier kolommen"
Task: "T008 kanban.spec.ts — kolomnamen"
Task: "T009 regression.spec.ts — kolomvolgorde"
```

---

## Implementation Strategy

### MVP First

De gebruikersvraag omvat twee P1-stories. Minimale werkende oplevering = **Foundational + US1 + US2**:
1. Phase 1 + Phase 2 (migratie + types + statuslib)
2. Phase 3 (US1) → valideer vier kolommen
3. Phase 4 (US2) → valideer status in plaats van deadline
4. **STOP en valideer** met quickstart §4 stap 1–5, 7 en 8
5. Daarna Phase 5 (US3) voor het command center, dan Phase 6

### Incremental Delivery

1. Foundational klaar → database en types kloppen, app compileert
2. US1 klaar → vier kolommen overal, deadline nog aanwezig (tussenstand, niet deployen)
3. US2 klaar → volledige gebruikersvraag, deadline weg (hier is de feature zinvol deploybaar)
4. US3 klaar → command center consistent
5. Phase 6 → documentatie, fitness, commit

### Risico's om in de gaten te houden

- **T005 is onomkeerbaar in de zin dat de statuskolom blijft staan**; de migratie is idempotent en verplaatst geen kaarten, dus opnieuw draaien is veilig.
- **T004 vóór T022–T026**: zolang het `Card`-type nog `deadline` heeft, faalt `tsc` niet — daarom controleert T028 met een grep in plaats van te vertrouwen op de compiler.
- **T025 raakt de modal-props**: `CardDetailModal` heeft `status` nodig; zonder T025 blijft het command center een lege status tonen (fallback `todo`), wat de test in T022 laat falen.

---

## Notes

- [P] = ander bestand, geen afhankelijkheid van onvoltooide taken
- Iedere story-spec draait zelfstandig en slaat zichzelf over zonder login-sessie
- Commit na elke logische groep; de definitieve commit is T034
- Stop bij elke checkpoint om de story zelfstandig te valideren
