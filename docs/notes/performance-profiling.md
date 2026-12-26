# Performance Profiling

Measure before optimising; intuition about hot spots is usually wrong.

```bash
python -m cProfile -s cumulative script.py | head -30
```

- Fix the top entry, then measure again; the bottleneck moves.
- Algorithmic wins (better data structure) beat micro-optimisations.
- Keep a timing baseline so improvements are provable, not vibes.
