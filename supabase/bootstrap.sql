-- Eenmalig na een herbouw, nadat het eigenaaraccount is aangemaakt (zie DEPLOYMENT.md).
-- De app maakt zelf geen Inbox-bord aan, terwijl snel vastleggen (kk_create_card_in_inbox)
-- er een nodig heeft. Doet niets als het account al een Inbox heeft.
with nieuw as (
  insert into public.kk_boards (user_id, name, is_inbox, position)
  select p.id, 'Inbox', true, 0
  from public.kk_profiles p
  where not exists (select 1 from public.kk_boards b where b.user_id = p.id and b.is_inbox)
  returning id
)
insert into public.kk_columns (board_id, name, position, status)
select nieuw.id, k.name, k.position, k.status
from nieuw
cross join (values ('Backlog', 0, 'todo'), ('Doing', 1, 'in_progress'), ('Waiting', 2, 'waiting'), ('Done', 3, 'done')) as k(name, position, status);
