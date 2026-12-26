# Database Indexes

An index is a sorted lookup structure that trades write speed and disk for read speed.

- Index columns used in `WHERE`, `JOIN`, and `ORDER BY` on large tables.
- A composite index helps queries filtering on its leftmost columns first.
- Every index slows inserts; measure with `EXPLAIN` before and after.

An index on a tiny table, or on a column with two distinct values, rarely helps.
