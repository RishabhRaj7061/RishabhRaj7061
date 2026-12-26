# Regex Basics

- `.` any character, `*` zero or more, `+` one or more, `?` optional.
- `\d` digit, `\w` word character, `\s` whitespace; capitals negate them.
- Anchor with `^` and `$` when the whole string must match.
- Prefer simple patterns plus normal code over one giant expression.

```python
import re
assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", "2026-12-26")
```

Test patterns against strings that should fail, not only ones that should pass.
