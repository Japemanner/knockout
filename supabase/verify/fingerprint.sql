-- Vingerafdruk van het kk_-schema: per tabel en objectsoort het aantal en een hash.
-- Alleen lezen. Draai hem in de Supabase SQL Editor en vergelijk met
-- fingerprint.expected.txt; een afwijkende regel wijst de tabel aan die verschilt.
with x as (
select 'COL' k, c.relname::text t, a.attname||' '||format_type(a.atttypid,a.atttypmod)||' '||a.attnotnull::text||' '||coalesce(pg_get_expr(d.adbin,d.adrelid),'')||a.attgenerated::text||a.attidentity::text l from pg_attribute a join pg_class c on c.oid=a.attrelid left join pg_attrdef d on d.adrelid=c.oid and d.adnum=a.attnum where c.relnamespace='public'::regnamespace and c.relkind='r' and c.relname like 'kk\_%' and a.attnum>0 and not a.attisdropped
union all select 'CON', conrelid::regclass::text, conname||' '||pg_get_constraintdef(oid) from pg_constraint where connamespace='public'::regnamespace and conrelid::regclass::text like 'kk\_%' and contype<>'n'
union all select 'IDX', tablename::text, indexdef from pg_indexes where schemaname='public' and tablename like 'kk\_%'
union all select 'TRG', tgrelid::regclass::text, pg_get_triggerdef(oid) from pg_trigger where not tgisinternal and (tgrelid::regclass::text like 'kk\_%' or tgrelid='auth.users'::regclass)
union all select 'POL', tablename::text, policyname||cmd||permissive||roles::text||regexp_replace(coalesce(qual,'-')||coalesce(with_check,'-'),'\s+','','g') from pg_policies where schemaname='public' and tablename like 'kk\_%'
union all select 'RLS', relname::text, relrowsecurity::text from pg_class where relnamespace='public'::regnamespace and relkind='r' and relname like 'kk\_%'
union all select 'FUN', 'functions', p.proname||' '||pg_get_function_identity_arguments(p.oid)||' '||pg_get_function_result(p.oid)||p.prosecdef::text||p.provolatile::text||coalesce(array_to_string(p.proconfig,','),'')||md5(regexp_replace(p.prosrc,'\s+','','g')) from pg_proc p where p.pronamespace='public'::regnamespace and (p.proname like 'kk\_%' or p.proname in ('get_all_table_columns','get_table_columns','get_table_foreign_keys','get_user_org_id','handle_new_user','list_tables','update_updated_at')))
select string_agg(k||' '||t||' '||n||' '||h, E'\n' order by k collate "C",t collate "C") as fingerprint from (select k,t,count(*) n, left(md5(string_agg(l,'|' order by l collate "C")),8) h from x group by k,t) y;
