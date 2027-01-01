# AGENTS.md — Project Master Instructions

## Project Identity

Knockout is Jaap's personal business cockpit: a **Next.js 15 application** on **Netlify**, backed by **Supabase** (Auth and Postgres). Single user. Live at https://knockout-jape.netlify.app.

The default branch is `001-multi-kanban-workspace`. There is no `main`; if someone says "main", they mean this branch. Netlify deploys every push to it.

This file is the single source of truth for every agent. Read it completely before taking any action.

---

## 🔴 De repo is altijd actueel en volledig (Priority 0)

Knockout moet volledig opnieuw op te bouwen zijn vanaf deze repo, ook als het Claude-project en alle andere werkplekken verdwijnen. Werk is pas af als alles wat erbij hoort hier staat:

1. **Database:** elke schemawijziging krijgt een genummerd bestand in `supabase/migrations/`, in dezelfde PR, ook als hij via MCP, het dashboard of n8n is uitgevoerd. Gebruik een nieuw, uniek nummer. Maak een bestaande migratie nooit leeg. Draai daarna `bash scripts/db-rebuild-test.sh`.
2. **Configuratie:** een nieuwe omgevingsvariabele, dashboardinstelling of externe koppeling staat in `DEPLOYMENT.md` en, als het een variabele is, in `.env.example`.
3. **n8n:** wijzigt een flow die met Knockout werkt, werk dan de kopie in `n8n/` bij, zonder credentials.
4. **Ontwerp:** ontwerpbestanden en de scripts die beelden maken staan in `design/`. Scripts gebruiken paden relatief aan de repo.
5. **Besluiten en voorkeuren van Jaap** staan in `decisions/`, bevestigde kennis in `knowledge/`. Projectgeheugen, chats, artifacts en lokale bestanden zijn nooit de enige vindplaats.
6. **Documentatie** die door een wijziging verouderd raakt, gaat mee in dezelfde PR.
7. **Geen geheimen en geen gegevens.** Deze repo is openbaar. Keys, wachtwoorden, tokens en klant- of omzetgegevens horen er niet in; documenteer alleen welke variabele nodig is en waar je hem haalt.

Achtergrond: `decisions/2027-01-01-repo-volledig-herbouwbaar.md`.

---

## Technology Stack

| Layer              | Technology                              |
|--------------------|----------------------------------------|
| Frontend           | Next.js 15 (App Router) + React 18 + TypeScript |
| Styling            | Tailwind CSS v3 + shadcn/ui, theme "16-bit dorp" |
| Auth               | Supabase Auth via `@supabase/ssr` (PKCE) |
| Database           | Supabase PostgreSQL (RLS enabled), tables prefixed `kk_` |
| Backend logic      | Next.js server actions (`src/actions/`) and Postgres functions (RPC) |
| Deployment         | Netlify with `@netlify/plugin-nextjs`  |
| Supabase interface | Supabase MCP                           |
| Testing            | Playwright                             |
| State management   | Zustand, TanStack Query                |

Not used: Vite, Supabase Edge Functions, Supabase Storage. The Supabase project is shared with other applications; never change tables, functions or buckets that are not Knockout's (see `DEPLOYMENT.md`).

---

## Agent Tooling Rules

### 🖊️ Always-On (active while you type)
These run continuously — no manual trigger needed. Always on.

| Tool                   | Why always on                                                                 |
|------------------------|------------------------------------------------------------------------------|
| **Context7 MCP**       | Fetches live docs for every library call. Without this, you're coding from outdated training data. |
| **Supabase MCP**       | Every table, policy, or database function goes through the real DB — never guessed from memory. |
| **Sequential Thinking MCP** | Used before any architecture choice or complex decision. Prevents picking solutions without considering alternatives. |
| **TypeScript (IDE)**   | Real-time type feedback — catches hallucinated properties immediately.       |
| **ESLint (IDE)**       | Catches unsafe patterns inline, not at commit time.                          |

### Context7 MCP (Anti-Hallucination — 🔴 Priority 1)
- Always use Context7 MCP when generating code that uses any library or framework.
- Never write Supabase, Next.js, React, Tailwind, or TypeScript code without fetching current docs via Context7 first.
- Use library ID `/supabase/supabase` for all Supabase API calls.
- Use library ID `/tailwindlabs/tailwindcss` for Tailwind classes.
- Use library ID `/facebook/react` for React hooks and patterns.
- Start with `resolve-library-id`, then `query-docs` with the full question — never single words.

### GitHub MCP
- Read and search actual repository files — never rely on memory or cached code.
- Open issues, create PRs, and comment on code all from the same chat session.
- Verify file contents by reading directly from GitHub, not from local assumptions.

### Supabase MCP
- Use the Supabase MCP to inspect the live schema and to apply migrations.
- Every schema change is also a file in `supabase/migrations/`, in the same PR. See Priority 0.
- Always verify via MCP that RLS is enabled before shipping any table.

### Playwright MCP
- ALL tests are written through the Playwright MCP.
- Never write Playwright tests by hand — invoke the Playwright MCP agent.
- After every new test run, invoke `@playwright-tester` to execute the regression suite.

---

## Non-Negotiable Architecture Rules

1. **RLS on every table.** No exceptions. If a table exists without RLS, stop and fix it before continuing.
2. **No secrets in client code.** Only `NEXT_PUBLIC_SUPABASE_URL` and `NEXT_PUBLIC_SUPABASE_ANON_KEY` may reach the browser bundle. `SUPABASE_SERVICE_ROLE_KEY` and `ENCRYPTION_KEY` are read in server code only.
3. **Privileged operations run on the server**, in a server action or a Postgres function, never in the client.
4. **PKCE auth flow.** This is the default of `@supabase/ssr`. No implicit flow.
5. **No SPA redirect in `netlify.toml`.** The Next.js plugin handles routing.
6. **Netlify limits.** No direct Postgres connections from server code, no edge middleware, no `unstable_cache`. See `knowledge/netlify/rules.md`.
7. **TypeScript strict mode.** `"strict": true` in `tsconfig.json`. No `any` types without a `// @ts-expect-error` comment explaining why.

---

## 🔒 Pre-Commit Hook (automatic on `git commit`)

The hooks are in `.githooks/`. Activate them once per clone with `git config core.hooksPath .githooks`. `pre-commit` runs the checks below, `commit-msg` enforces the commit convention.

| Check                    | What it does                                              | Blocks commit? |
|--------------------------|-----------------------------------------------------------|----------------|
| `tsc --noEmit`           | TypeScript compiles without errors                        | ✅ Yes         |
| `bash scripts/fitness-check.sh` | Runs all grep/file checks (F-02, F-03, F-04, F-05, F-06, F-08, F-09, F-11, F-12, F-13, F-14, F-15) | ✅ Yes on FAIL |
| Gitleaks                 | Secret scanning — no keys in the commit                   | ✅ Yes, if gitleaks is installed |
| ESLint                   | `npx eslint src/ --max-warnings 0`                        | ✅ Yes         |

**Not in pre-commit hook (too slow / needs live connection):**
- F-01 (RLS) and F-10 (Storage bucket policies) — run via `@fitness-checker` after each feature using Supabase MCP.
- F-16 (Snyk SAST) and F-17 (Snyk SCA) — run via `@fitness-checker` after each feature using Snyk MCP.

### Gitleaks (🔴 Mandatory)
- Detects secrets in the working tree before every commit.
- If secrets are found, the commit is blocked. Never bypass this hook.
- Fix: rotate the exposed secret immediately, then commit again.

---

## 🚀 After Every Feature (not every commit)

Heavier checks — runs deliberately after a completed feature, not on every small commit.

| Step | Tool                        | What it does                                |
|------|-----------------------------|---------------------------------------------|
| 1    | `tsc --noEmit`              | TypeScript compiles without errors          |
| 2    | `@feature-tracker`          | Update FEATURES.md with the new feature     |
| 3    | Playwright MCP (write)      | Write new test(s) for this feature          |
| 4    | Playwright MCP (regression) | Run the full test suite                     |
| 5    | `@fitness-checker`          | Run `scripts/fitness-check.sh`, then Supabase MCP (F-01 RLS + F-10 buckets), then Snyk MCP (F-16 SAST + F-17 SCA). Write FITNESS.md. |
| 6    | All checks green → commit with conventional message |                                              |

**Do not proceed to the next feature until all steps pass.**

---

## 🔴 Regression Test Rule — Evaluate On Every Change

**Every code change MUST be evaluated for regression test impact.** This is non-negotiable.

### When to write or update a regression test:

1. **Any server action that touches Supabase is changed** → write or update a test that exercises that action's happy path. The test must verify the mutation persists (e.g., reload the page and check the state survived).

2. **Any page-level data query is changed** (e.g., nested selects, query consolidation, `!inner` joins, `foreignTable` ordering) → write or update a test that verifies the rendered data is correct, not just that the page loads.

3. **Any `revalidatePath` is added or removed** → write a test that verifies the UI shows fresh data after the mutation (the exact scenario where removing `revalidatePath` can cause stale UI).

4. **Any RPC function is added or changed in a migration** → ensure at least one E2E test exercises the RPC end-to-end through the UI.

5. **Any function that affects user-perceived latency** (Supabase round-trips, query waterfalls, N+1 patterns) → write a test that covers the user flow so a future regression that reintroduces the waterfall or N+1 is caught.

### How to evaluate:

Before committing any change, ask: **"Did I modify a function that touches Supabase, a page query, or a revalidation strategy?"**
- If YES → write or update a regression test before committing.
- If NO → no new test needed, but the existing suite must still pass.

### Test quality requirements:

- Tests must **skip gracefully** when no login session is available (use the existing `if (page.url().includes('/login'))` pattern).
- Tests that verify a mutation (create/update/delete) must check that the change is **visible in the UI** after the action completes — not just that no error was thrown.
- Tests that verify data-correctness (e.g., nested join queries) must compare rendered output against expected values, not just check that elements exist.

---

## Mandatory Workflow — After Every Bug Fix

```
[ ] 1. Root cause documented in commit message
[ ] 2. Invoke @playwright-tester → add regression test for the bug
[ ] 3. Invoke @playwright-tester → run full regression suite
[ ] 4. All tests green? Commit.
```

---

## ☁️ CI/CD

Netlify builds every push to the default branch and a preview for every pull request. There is no other CI: tests, lint and scans run locally.

---

## Security Tools Summary

### Snyk MCP (🔴 Mandatory for security)
- Run `snyk_code_scan` on `src/` after every feature (SAST — OWASP Top 10 in React/TypeScript).
- Run `snyk_sca_scan` on `package.json` after adding dependencies (SCA — CVE scanning).
- Run `snyk_iac_scan` on `netlify.toml` and Supabase config after infrastructure changes.
- Configured in `opencode.json` with `SNYK_API_KEY` from `.env.local`.

### SonarQube MCP (🟡 Optional)
- Code quality gates: bugs, code smells, duplication, test coverage, maintainability.
- Configured separately — enable for additional quality layer beyond Snyk.

---

## Commit Convention

```
feat(scope): short description        # new feature
fix(scope): short description         # bug fix
test(scope): short description        # test only
chore(scope): short description       # tooling / config
refactor(scope): short description    # no behavior change
```

Scope examples: `auth`, `db`, `ui`, `deploy`, `test`, or a feature such as `uren`, `km`, `kanban`

---

## File & Folder Structure

See `README.md` for the top-level layout. Within `src/`:

```
src/
├── app/            ← routes: (auth) and (dashboard)
├── actions/        ← server actions
├── components/     ← per feature, plus ui/ (shadcn) and pixel/ (theme)
├── hooks/          ← TanStack Query and UI hooks
├── lib/            ← queries and helpers per feature
│   └── supabase/   ← client.ts (browser), server.ts, middleware.ts
├── store/          ← Zustand stores
└── types/database.types.ts  ← maintained by hand
```

---

## Supabase Clients

Use `createClient` from `src/lib/supabase/client.ts` in the browser (one shared instance) and the helpers in `src/lib/supabase/server.ts` on the server. Do not create clients elsewhere.

---

## Definition of Done

A feature is **Done** when:
- [ ] It functions correctly in the browser
- [ ] TypeScript compiles cleanly
- [ ] FEATURES.md is updated
- [ ] Everything needed to rebuild it is in the repo (Priority 0)
- [ ] At least one Playwright test covers the happy path
- [ ] Regression suite passes
- [ ] Fitness check passes
- [ ] Committed with a conventional commit message

<!-- SPECKIT START -->
For additional context about technologies to be used, project structure,
shell commands, and other important information, read the current plan:
specs/032-board-status-columns/plan.md
<!-- SPECKIT END -->
