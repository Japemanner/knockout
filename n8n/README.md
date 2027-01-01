# n8n-flows

Kopieën van de twee flows die in de Knockout-database schrijven, stand 2027-01-01. Credentials, webhook-id's en het adres van de n8n-server zijn weggelaten.

| Bestand | Doet |
|---|---|
| `knockout-mcp.json` | MCP-server waarmee Claude en Nod kaarten zoeken, aanmaken, verplaatsen en afronden |
| `knockout-kaart-vanaf-iphone.json` | Webhook voor een iPhone-opdracht: borden opvragen en een kaart toevoegen |

## Terugzetten

1. Importeer het JSON-bestand in een nieuwe workflow.
2. Koppel de credentials:
   - `knockout-mcp`: een Postgres-credential naar de Supabase-database op de vijf tools. De MCP-trigger logt in met het n8n-account (OAuth).
   - `knockout-kaart-vanaf-iphone`: een Supabase-credential (URL en service role key) op de drie Supabase-nodes, en een Header Auth-credential op de webhook met header `X-Webhook-Secret` en een zelfgekozen geheim.
3. Publiceer de workflow.

Beide flows omzeilen RLS. Ze gaan uit van één gebruiker.

## iPhone-webhook

`POST https://<n8n-adres>/webhook/knockout-kaart` met de header `X-Webhook-Secret`.

- Borden opvragen: `{"action": "list"}`
- Kaart toevoegen: `{"board": "<naam of id>", "title": "...", "column": "...", "description": "...", "url": "..."}`. Alleen `board` en `title` zijn verplicht; zonder `column` komt de kaart in de eerste kolom.

De opdracht op de iPhone zelf staat niet in de repo en moet opnieuw worden gemaakt.
