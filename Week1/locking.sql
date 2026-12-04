--Session 1
BEGIN;
UPDATE inventory SET stock = stock - 10 WHERE item_id = 1;

--Session 2
BEGIN;
UPDATE inventory SET stock = stock - 5 WHERE item_id = 1;

--Session 3
SELECT pid, state, wait_event_type, wait_event, query
FROM pg_stat_activity WHERE datname = 'postgres';

SELECT pid, pg_blocking_pids(pid) AS blocked_by, query
FROM pg_stat_activity WHERE cardinality(pg_blocking_pids(pid)) > 0;

SELECT locktype, relation::regclass, mode, granted, pid
FROM pg_locks WHERE relation = 'inventory'::regclass OR NOT granted;

--Session 1
COMMIT

--Session 2
COMMIT