# Logging in Python

```python
import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)
log.info("loaded %d rows", len(rows))
```

- Use levels honestly: DEBUG for development, INFO for milestones, ERROR for failures needing attention.
- Log identifiers and counts, never passwords or tokens.
- `log.exception(...)` inside an except block keeps the traceback.
