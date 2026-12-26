# JSON Basics

JSON has objects, arrays, strings, numbers, booleans, and null. No comments, no trailing commas.

```python
import json
payload = json.loads('{"price": 250000, "sold": false}')
print(payload["price"])
print(json.dumps(payload, indent=2))
```

- Keys are always strings after parsing.
- Dates travel as ISO strings; parse them explicitly.
- Validate incoming JSON shape before trusting field types.
