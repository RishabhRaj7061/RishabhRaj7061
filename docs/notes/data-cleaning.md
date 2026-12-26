# Data Cleaning

- Profile first: shape, dtypes, missing counts, duplicate rows, value ranges.
- Standardise text categories (trim, consistent case) before grouping.
- Parse dates and numbers explicitly; silent coercion hides bad rows.
- Keep a record of every row dropped and why.

```python
print(df.shape)
print(df.isna().sum())
print(df.duplicated().sum())
```
