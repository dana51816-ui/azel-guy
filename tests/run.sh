#!/bin/bash
# כל הבדיקות מול Postgres אמיתי. דורש: postgres 16, node 20+, python playwright
set -e; cd "$(dirname "$0")/.."; export PGHOST=${PGHOST:-/tmp} PGPORT=${PGPORT:-5432} PGUSER=${PGUSER:-postgres} DB=azel_test PORT=8099
dropdb --if-exists $DB; psql -q postgres -c 'drop role if exists anon' -c 'drop role if exists authenticated' 2>/dev/null || true
createdb $DB; psql -q -v ON_ERROR_STOP=1 $DB -f tests/stub.sql -f supabase/migrations/0001_init.sql
(cd tests && [ -d node_modules ] || npm --prefix tests i); python3 build.py
node tests/server.mjs & S=$!; trap "kill $S" EXIT; sleep 1
node tests/seed.mjs; node tests/security.mjs; node tests/seed.mjs; python3 tests/e2e.py
