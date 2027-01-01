-- 029_hour_entries_amount_due.sql
-- Legt een kolom vast die wel in productie staat maar in geen enkele migratie
-- zat (gevonden bij de proefherbouw van 2027-01-01). De app leest hem niet;
-- hij staat hier zodat een herbouw hetzelfde schema oplevert als productie.
-- In productie doet deze migratie niets.

ALTER TABLE kk_hour_entries
  ADD COLUMN IF NOT EXISTS amount_due numeric GENERATED ALWAYS AS (hours * hourly_rate) STORED;
