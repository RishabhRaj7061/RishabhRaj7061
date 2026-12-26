# Flask Basics

```python
from flask import Flask, jsonify
app = Flask(__name__)

@app.get("/health")
def health():
    return jsonify(status="ok")
```

- Keep routes thin; put logic in plain functions that are easy to test.
- Read config from environment variables, with debug off in production.
- Return JSON errors with proper status codes, not HTML stack traces.
