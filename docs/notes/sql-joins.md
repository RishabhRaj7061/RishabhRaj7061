# SQL Joins in Practice

- `INNER JOIN`: only rows that match on both sides.
- `LEFT JOIN`: every row from the left table, with NULLs where the right side has no match.
- Always join on keys, and check row counts before and after: an unexpected jump means duplicate keys multiplied rows.

```sql
SELECT u.name, COUNT(o.id) AS orders
FROM users u
LEFT JOIN orders o ON o.user_id = u.id
GROUP BY u.name;
```

`COUNT(o.id)` (not `COUNT(*)`) keeps users with zero orders at 0.
