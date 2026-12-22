# Implementation Plan: Vier vaste bordkolommen met een statusveld per kaart

**Branch**: `032-board-status-columns` | **Date**: 2026-12-22 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/032-board-status-columns/spec.md`

## Summary

Elk bord krijgt vier vaste kolommen — Backlog, Doing, Waiting, Done — en elke kolom krijgt een vaste status (Nog te doen, Onderhanden, Wachten op reactie, Gedaan). De status van een kaart is geen eigen veld: hij volgt uit de kolom waarin de kaart ligt en is in de UI alleen leesbaar. Het deadline-veld verdwijnt uit alle kaartweergaven en -formulieren; de bestaande databasedekolom blijft staan (0 van de 159 kaarten heeft een waarde).

Technisch: één migratie voegt `status` toe aan `kk_columns`, backfilled bestaande kolommen op naam, voegt Waiting toe tussen Doing en Done en hernummert de posities naar 0/1/2/3 — atomair en idempotent, zonder kaarten te verplaatsen. De frontend leest de status mee uit de kolom, toont hem in het kolomhoofd en in het kaartdetailvenster, en laat deadline overal vallen. `createBoard` maakt nieuwe borden met vier kolommen. Het command center gaat van drie naar vier kolommen. Geen nieuwe dependencies, geen wijziging aan de bestaande RPC's of RLS.

## Technical Context

**Language/Version**: TypeScript 5.x op Node 20, React 18, Next.js 15 (App Router, server actions)

**Primary Dependencies**: `@supabase/ssr` + `@supabase/supabase-js` v2, `@dnd-kit/core` + `@dnd-kit/sortable`, Tailwind CSS, shadcn/ui, `next/cache` (`revalidatePath`)

**Storage**: Supabase PostgreSQL — tabellen `kk_boards`, `kk_columns`, `kk_cards`; RLS per gebruiker; migraties in `supabase/migrations/`

**Testing**: Playwright e2e (`tests/e2e/`, config `playwright.config.ts`), typecheck via `npx tsc --noEmit`

**Target Platform**: web (Netlify), hedendaagse desktopbrowsers; drag-and-drop met pointer, touch en toetsenbord

**Project Type**: web-applicatie (single project: `src/app` + `src/components` + `src/actions`)

**Performance Goals**: bordpagina blijft bij twee parallelle queries (board→columns→cards + bordenlijst); geen extra query of N+1 voor de status; status is een kolomeigenschap die al in de bestaande join meekomt; statuswissel door slepen blijft optimistisch en binnen 2 seconden zichtbaar (SC-003)

**Constraints**: geen nieuwe npm-dependencies; RLS en toegangsregels ongewijzigd; migratie idempotent en zonder kaartverlies; `deadline` blijft in de database staan maar verdwijnt uit code en UI; bestaande Done-sterregel in de RPC's blijft leidend

**Scale/Scope**: 8 borden / 24 kolommen / 159 kaarten in de huidige database; ~14 bronbestanden, 1 migratie, 5 e2e-specs

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

`.specify/memory/constitution.md` is nog een oningevuld template (geen geratificeerde principes). De gates zijn daarom afgeleid van `AGENTS.md` (project-master) en `knowledge/kanban/rules.md`.

| Gate | Bron | Status |
|------|------|--------|
| RLS blijft aan op elke tabel; geen policy-wijziging nodig | AGENTS.md #1 | PASS — `kk_columns`/`kk_cards` RLS blijft ongemoeid; nieuwe kolom erft tabelpolicy |
| Geen secrets in clientcode | AGENTS.md #2 | PASS — geen nieuwe secrets of env-variabelen |
| Priviligede operaties alleen in Edge Functions | AGENTS.md #3 | PASS — geen service-role nodig; migratie via MCP/SQL Editor |
| TypeScript strict, geen `any` zonder verklaring | AGENTS.md #7 | PASS — status krijgt een expliciete union; `tsc --noEmit` als gate |
| Regressietest-regel: elke wijziging aan Supabase-acties/queries krijgt een test | AGENTS.md §Regression Test Rule | PASS — 4 bestaande specs bijgewerkt + 1 nieuwe spec |
| R1 vaste kolommen, geen kolom-CRUD | knowledge/kanban/rules.md | PASS — uitgebreid naar vier kolommen, kolom-CRUD blijft afwezig |
| R2 case-insensitive done-match | knowledge/kanban/rules.md | PASS — done-detectie in de UI gaat van naam naar `status === 'done'`, waarmee de case-gevoeligheid structureel verdwijnt |
| R3 migratiepatroon (bestand + pre/post-check) | knowledge/kanban/rules.md | PASS — `028_board_status_columns.sql` met pre-check en post-check in quickstart |

Geen violaties; Complexity Tracking blijft leeg.

## Project Structure

### Documentation (this feature)

```text
specs/032-board-status-columns/
├── plan.md              # Dit bestand
├── research.md          # Phase 0 — technische keuzes
├── data-model.md        # Phase 1 — entiteiten, constraints, transities
├── quickstart.md        # Phase 1 — migratie + verificatie
├── contracts/
│   └── status-contract.md   # Phase 1 — DB-, type- en UI-contracten
├── checklists/
│   └── requirements.md  # Spec-kwaliteit (al aanwezig)
└── tasks.md             # Phase 2 (/speckit.tasks)
```

### Source Code (repository root)

```text
supabase/migrations/
└── 028_board_status_columns.sql        # nieuw: status-kolom, Waiting, posities 0..3

src/
├── lib/kanban/
│   └── status.ts                       # nieuw: ColumnStatus-type, labels, DEFAULT_BOARD_COLUMNS
├── types/database.types.ts             # KColumn.status toevoegen; Card.deadline verwijderen
├── actions/
│   ├── boards.ts                       # createBoard: vier kolommen met status
│   ├── cards.ts                        # deadline-param uit createCardInColumn/createCard
│   └── starred.ts                      # StarredTargetColumn uitbreiden met 'Waiting'
├── hooks/useKanbanDrag.ts              # done-detectie via kolomstatus i.p.v. naam
├── components/kanban/
│   ├── KanbanBoard.tsx                 # status doorgeven aan kolom en modal
│   ├── KanbanColumn.tsx                # statustekst in kolomhoofd; inklappen op status
│   ├── KanbanCard.tsx                  # deadline-regel weg
│   └── CardDetailModal.tsx             # Deadline → Status (read-only badge)
├── components/command-center/
│   └── StarredKanbanSection.tsx        # vier kolommen, status doorgeven, deadline weg
├── components/tasks/
│   └── QuickCaptureWidget.tsx          # deadline-veld weg
└── app/(dashboard)/command-center/
    └── page.tsx                        # status uit join halen, deadline uit select

tests/e2e/
├── board-standard-columns.spec.ts      # bijwerken: vier kolommen
├── command-center-kanban.spec.ts       # bijwerken: vier kolommen
├── kanban.spec.ts                      # bijwerken: kolomnamen
├── regression.spec.ts                  # bijwerken: kolomvolgorde-assert
└── board-status-field.spec.ts          # nieuw: status zichtbaar, deadline weg, status volgt kolom
```

**Structure Decision**: bestaande single-project structuur van de Next.js App Router blijft ongewijzigd. De nieuwe statuslogica krijgt één gedeelde plek (`src/lib/kanban/status.ts`) zodat bord, command center en kaartdetailvenster niet elk hun eigen naam-matching krijgen. Er komen geen nieuwe mappen buiten `src/lib/kanban/` en `specs/`.

## Complexity Tracking

> Geen Constitution Check-violaties; dit onderdeel is bewust leeg.

## Phase 0 — Research

Zie [research.md](./research.md). Alle technische onbekenden zijn daar beslecht (statusopslag, labelmapping, deadline-scope, migratiestrategie, teststrategie).

## Phase 1 — Design

Zie [data-model.md](./data-model.md), [contracts/status-contract.md](./contracts/status-contract.md) en [quickstart.md](./quickstart.md).

**Post-design Constitution Check**: ongewijzigd — alle gates blijven PASS. De nieuwe kolom `kk_columns.status` is een niet-nul kolom met default en CHECK-constraint; bestaande rijen worden in dezelfde migratie gevuld, dus geen `NOT NULL`-violatie en geen periode met onduidelijke status. RLS blijft van toepassing op de tabel als geheel.

## Uitvoeringsvolgorde (voor /speckit.tasks)

1. Migratie 028 schrijven en uitvoeren (status + Waiting + posities), post-check draaien.
2. `src/lib/kanban/status.ts` + `src/types/database.types.ts`.
3. Server actions (`boards.ts`, `cards.ts`, `starred.ts`).
4. Bord-UI (`KanbanBoard`, `KanbanColumn`, `KanbanCard`, `CardDetailModal`).
5. Command center (`page.tsx`, `StarredKanbanSection`).
6. Snel vastleggen (`QuickCaptureWidget`).
7. E2E-specs bijwerken + nieuwe spec, volledige suite groen.
8. `FEATURES.md` + `FITNESS.md` bijwerken, committen.
