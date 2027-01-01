# Knockout opnieuw opbouwen

Van lege accounts naar een werkende app. Wat de repo bewust **niet** bevat: geheimen en de inhoud van de database (uren, klanten, kaarten, ritten). Zonder back-up komt die inhoud niet terug; zie [Gegevens](#7-gegevens).

## Huidige omgeving

| Onderdeel | Waar |
|---|---|
| Code | `Japemanner/knockout`, hoofdbranch `001-multi-kanban-workspace` |
| Hosting | Netlify-project `knockout-jape` |
| Database en auth | Supabase-project `ythjnatklbnjtvvgpwlr` (`jaaphoeve.com`, eu-north-1, Postgres 17) |
| Automatisering | Twee flows op Jaaps n8n, zie [n8n/README.md](n8n/README.md) |

Het Supabase-project wordt gedeeld met andere toepassingen. Van Knockout zijn alleen de tabellen en functies met `kk_`, plus `list_tables`, `get_table_columns`, `get_all_table_columns`, `get_table_foreign_keys`, `get_user_org_id`, `handle_new_user` en `update_updated_at`. De overige tabellen, de Edge Functions en de storage-bucket horen niet bij deze repo. Het CRUD-scherm kan die tabellen wel tonen; overzichten daarop werken na een herbouw pas als die tabellen er ook zijn.

## 1. Code

```bash
git clone https://github.com/Japemanner/knockout.git && cd knockout
npm ci          # Node 20 of hoger
git config core.hooksPath .githooks
```

## 2. Database

1. Maak een Supabase-project aan en zet het **nog niet** in gebruik.
2. Voer alle migraties uit:

   ```bash
   npx supabase db push --db-url "<connection string uit Supabase, Connect>"
   ```

   Zonder CLI: plak de bestanden uit `supabase/migrations/` op nummervolgorde in de SQL Editor.
3. Vergelijk het resultaat met productie: draai `supabase/verify/fingerprint.sql` in de SQL Editor en leg de uitkomst naast `supabase/verify/fingerprint.expected.txt`.

Gebruik `db push` niet tegen de bestaande productiedatabase. De migratiehistorie daar is niet volledig (veel migraties zijn via de SQL Editor of MCP gedraaid), dus de CLI zou alles opnieuw willen uitvoeren.

Ontbrekende nummers (017, 023) zijn nooit gebruikt.

## 3. Account aanmaken

Migratie 019 weigert elk nieuw account, ook via het dashboard. Voor het eigenaaraccount moet dat slot er even af:

1. SQL Editor: `drop trigger kk_block_new_signups on auth.users;`
2. Dashboard, Authentication, Users, Add user. Het profiel en de organisatie ontstaan automatisch.
3. SQL Editor: draai `supabase/migrations/019_block_new_signups.sql` opnieuw.
4. SQL Editor: draai `supabase/bootstrap.sql` voor het Inbox-bord.

## 4. Auth-instellingen

Deze staan alleen in het Supabase-dashboard, onder Authentication:

- Nieuwe registraties uit (`disable_signup = true`). Achtergrond: `decisions/2026-09-22-registratie-uitgeschakeld.md`.
- Site URL: het adres van de app.
- Redirect URLs: `<adres>/auth/callback` (magic link) en `<adres>/reset-password` (wachtwoord herstellen), plus dezelfde twee voor `http://localhost:3000`.

De Site URL en Redirect URLs zijn afgeleid uit de code, niet uitgelezen uit productie.

## 5. Omgevingsvariabelen

Lokaal in `.env.local`, in productie in Netlify onder Project configuration, Environment variables. Nooit in de repo.

| Variabele | Waar te halen | Nodig voor |
|---|---|---|
| `NEXT_PUBLIC_SUPABASE_URL` | Supabase, Project Settings, API | App |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | Idem | App |
| `SUPABASE_SERVICE_ROLE_KEY` | Idem, geheim | App, alleen server |
| `ENCRYPTION_KEY` | Zelf maken, zie onder | App, versleutelt opgeslagen databaseverbindingen |
| `SUPABASE_ACCESS_TOKEN` | Supabase, Account, Access Tokens | Alleen lokaal: Supabase MCP en `scripts/rls-verify.mjs` |
| `CONTEXT7_API_KEY` | context7.com, dashboard | Alleen lokaal: Context7 MCP in opencode |
| `GITHUB_TOKEN`, `SNYK_API_KEY` | GitHub en Snyk | Alleen lokaal: MCP-servers in opencode |

`ENCRYPTION_KEY` is **64 hexadecimale tekens**. Base64, zoals hier eerder stond, werkt niet: `src/lib/db/encrypt.ts` leest hex.

```bash
node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"
```

Met een nieuwe sleutel zijn eerder opgeslagen databaseverbindingen onleesbaar; voer ze dan opnieuw in.

Zet in Netlify ook `SECRETS_SCAN_OMIT_KEYS`, met als waarde de namen van de twee `NEXT_PUBLIC_`-variabelen hierboven, gescheiden door een komma. Anders blokkeert de secrets-scanner de build op die publieke waarden. Schrijf de samengevoegde waarde niet letterlijk in de repo: de scanner ziet die zelf ook als geheim en laat de build falen.

## 6. Netlify en n8n

1. Netlify: Add new project, Import from Git, kies de repo en zet de production branch op `001-multi-kanban-workspace`. Buildcommando, publicatiemap, plugin en Node-versie komen uit `netlify.toml`.
2. Zet de eerste vier variabelen hierboven plus `SECRETS_SCAN_OMIT_KEYS` en start een deploy.
3. n8n: importeer de flows volgens [n8n/README.md](n8n/README.md).

Controleer daarna: inloggen, een kaart maken en verslepen, een urenregel opslaan en op `/uren` terugzien.

## 7. Gegevens

Het Supabase-project draait op het Free-plan. Supabase maakt automatische dagelijkse back-ups alleen op betaalde plannen en raadt Free-gebruikers aan zelf te exporteren ([documentatie](https://supabase.com/docs/guides/platform/backups)).

Handmatige back-up, buiten de repo bewaren (deze repo is openbaar en de dump bevat klant- en omzetgegevens):

```bash
npx supabase db dump --db-url "<connection string>" --data-only --schema public -f knockout-data.sql
```

De dump bevat ook de tabellen van de andere toepassingen in het project. Terugzetten na een herbouw is niet beproefd. Let op: `user_id` verwijst naar `auth.users`, dus een nieuw account heeft een ander id dan in de dump.

## Databasewijzigingen

Elke wijziging krijgt een genummerd bestand in `supabase/migrations/`, in dezelfde PR, ook als hij via het dashboard, MCP of n8n is uitgevoerd. Daarna:

```bash
bash scripts/db-rebuild-test.sh            # bouwt alles van nul op en vergelijkt
bash scripts/db-rebuild-test.sh --update   # legt een bedoelde wijziging vast
```

Het script vraagt een lokale Postgres en raakt productie niet.
