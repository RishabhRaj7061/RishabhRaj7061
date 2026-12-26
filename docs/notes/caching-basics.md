# Caching Basics

Cache results that are expensive to compute and safe to reuse briefly.

- Always set a TTL; an entry without expiry becomes a stale-data bug.
- Cache keys must include every input that changes the result, including the user when data is personal.
- Invalidation is the hard part: prefer short TTLs over clever invalidation.

Measure hit rate before adding a cache layer; guessing wastes complexity.
