# Python Virtual Environments

```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

- One environment per project keeps package versions from colliding.
- Never commit `.venv/`; commit `requirements.txt` instead.
- `pip freeze > requirements.txt` records exact versions after installing something new.

If imports behave strangely, first check `which python` points inside `.venv`.
