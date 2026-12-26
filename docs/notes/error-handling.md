# Error Handling

- Catch specific exceptions; a bare `except:` hides bugs including typos.
- Handle errors where you can do something useful: retry, fall back, or tell the user.
- Otherwise let it propagate with context added, rather than swallowing it.
- Validate input at the boundary so core logic can trust its data.

```python
try:
    price = float(raw)
except ValueError:
    raise ValueError(f"price is not a number: {raw!r}") from None
```
