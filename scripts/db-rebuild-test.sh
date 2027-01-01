#!/usr/bin/env bash
# Bouwt het databaseschema van nul op uit supabase/migrations en vergelijkt het
# met de vingerafdruk van productie. Raakt productie niet: gebruikt een lokale
# Postgres (16 of hoger) en een wegwerpdatabase.
#
#   bash scripts/db-rebuild-test.sh                        # lokale Postgres via psql
#   PGHOST=localhost PGUSER=postgres bash scripts/db-rebuild-test.sh
set -euo pipefail
cd "$(dirname "$0")/.."
case "${PGHOST:-}" in
  ''|localhost|127.0.0.1|/*) ;;
  *) echo "Weigert: PGHOST=$PGHOST is niet lokaal" >&2; exit 2 ;;
esac
db="knockout_rebuild_test_$$"
psql -qX -d postgres -c "create database $db" 
out=$(mktemp)
trap 'psql -qX -d postgres -c "drop database if exists $db"; rm -f "$out"' EXIT
run() { psql -qX -d "$db" -v ON_ERROR_STOP=1 "$@"; }

dubbel=$(ls supabase/migrations/*.sql | xargs -n1 basename | cut -d_ -f1 | sort | uniq -d)
[ -z "$dubbel" ] || { echo "FOUT: dubbel migratienummer: $dubbel" >&2; exit 1; }

run < supabase/verify/local-stub.sql
n=0
for f in supabase/migrations/*.sql; do
  PGOPTIONS='-c client_min_messages=warning' run -1 < "$f" || { echo "FOUT in $f" >&2; exit 1; }
  n=$((n + 1))
done
run -At < supabase/verify/fingerprint.sql > "$out"
if [ "${1:-}" = "--update" ]; then
  cp "$out" supabase/verify/fingerprint.expected.txt
  echo "Vingerafdruk bijgewerkt na $n migraties. Controleer hem tegen productie."
  exit 0
fi
diff -u supabase/verify/fingerprint.expected.txt "$out" || { echo "FOUT: schema wijkt af van de vastgelegde vingerafdruk" >&2; exit 1; }
echo "OK: $n migraties uitgevoerd, schema gelijk aan de vastgelegde vingerafdruk"
