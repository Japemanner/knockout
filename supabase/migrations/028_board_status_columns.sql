-- Migration: 028_board_status_columns.sql
-- Description: Vier vaste bordkolommen (Backlog/Doing/Waiting/Done) met een vaste
--   status per kolom. Status is een eigenschap van de kolom; een kaart erft de
--   status van de kolom waarin hij ligt (geen statuskolom op kk_cards).
--   - status toevoegen aan kk_columns (text, NOT NULL, default 'todo', CHECK)
--   - backfill bestaande kolommen op naam: backlog->todo, doing->in_progress, done->done
--   - Waiting invoegen op positie 2 wanneer die nog ontbreekt (leeg, geen kaarten)
--   - posities hernormaliseren: Backlog 0, Doing 1, Waiting 2, Done 3
--   - deadline op kk_cards blijft bestaan; wordt door de applicatie niet meer gebruikt
-- Atomic: DDL + DO-block in één transactie. Idempotent: borden die al voldoen blijven gelijk.
-- Geen kaarten worden verplaatst (spec SC-002).
-- Date: 2026-12-22

ALTER TABLE public.kk_columns
  ADD COLUMN IF NOT EXISTS status text NOT NULL DEFAULT 'todo';

ALTER TABLE public.kk_columns
  DROP CONSTRAINT IF EXISTS kk_columns_status_check;

ALTER TABLE public.kk_columns
  ADD CONSTRAINT kk_columns_status_check
  CHECK (status IN ('todo', 'in_progress', 'waiting', 'done'));

DO $$
DECLARE
  v_board record;
BEGIN
  FOR v_board IN SELECT id FROM kk_boards LOOP

    -- ---------------------------------------------------------
    -- Stap 1: status backfillen op kolomnaam (case-insensitive,
    -- consistent met de ILIKE-semantiek van de bestaande RPC's)
    -- ---------------------------------------------------------
    UPDATE kk_columns
    SET status = 'todo', updated_at = now()
    WHERE board_id = v_board.id
      AND name ILIKE 'backlog'
      AND status <> 'todo';

    UPDATE kk_columns
    SET status = 'in_progress', updated_at = now()
    WHERE board_id = v_board.id
      AND name ILIKE 'doing'
      AND status <> 'in_progress';

    UPDATE kk_columns
    SET status = 'waiting', updated_at = now()
    WHERE board_id = v_board.id
      AND name ILIKE 'waiting'
      AND status <> 'waiting';

    UPDATE kk_columns
    SET status = 'done', updated_at = now()
    WHERE board_id = v_board.id
      AND name ILIKE 'done'
      AND status <> 'done';

    -- ---------------------------------------------------------
    -- Stap 2: ontbrekende Waiting-kolom leeg aanvullen.
    -- Vóór het hernummeren, zodat Done daarna naar positie 3 kan.
    -- ---------------------------------------------------------
    IF NOT EXISTS (
      SELECT 1 FROM kk_columns
      WHERE board_id = v_board.id AND name ILIKE 'waiting'
    ) THEN
      INSERT INTO kk_columns (board_id, name, position, status)
      VALUES (v_board.id, 'Waiting', 2, 'waiting');
    END IF;

    -- ---------------------------------------------------------
    -- Stap 3: posities hernormaliseren naar 0/1/2/3.
    -- Kolomnamen canoniseren naar de vaste schrijfwijze.
    -- ---------------------------------------------------------
    UPDATE kk_columns
    SET name = 'Backlog', position = 0, status = 'todo', updated_at = now()
    WHERE board_id = v_board.id
      AND name ILIKE 'backlog'
      AND (name <> 'Backlog' OR position <> 0 OR status <> 'todo');

    UPDATE kk_columns
    SET name = 'Doing', position = 1, status = 'in_progress', updated_at = now()
    WHERE board_id = v_board.id
      AND name ILIKE 'doing'
      AND (name <> 'Doing' OR position <> 1 OR status <> 'in_progress');

    UPDATE kk_columns
    SET name = 'Waiting', position = 2, status = 'waiting', updated_at = now()
    WHERE board_id = v_board.id
      AND name ILIKE 'waiting'
      AND (name <> 'Waiting' OR position <> 2 OR status <> 'waiting');

    UPDATE kk_columns
    SET name = 'Done', position = 3, status = 'done', updated_at = now()
    WHERE board_id = v_board.id
      AND name ILIKE 'done'
      AND (name <> 'Done' OR position <> 3 OR status <> 'done');

  END LOOP;
END $$;
