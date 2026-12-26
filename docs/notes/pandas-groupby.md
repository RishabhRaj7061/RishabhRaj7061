# Pandas GroupBy

Split-apply-combine: group rows, compute per group, combine into a table.

```python
summary = (
    df.groupby("neighbourhood")["price"]
      .agg(["count", "median", "mean"])
      .sort_values("median", ascending=False)
)
```

- Check group sizes first; a median of two houses means little.
- `transform` returns a value per original row, handy for group-relative features.
- Named aggregation keeps output columns readable.
