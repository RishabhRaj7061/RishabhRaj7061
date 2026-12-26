# ML Project Structure

```text
project/
  data/          # raw and processed, never edited by hand
  notebooks/     # exploration
  src/           # reusable training and prediction code
  models/        # saved artefacts
  tests/
  requirements.txt
  README.md
```

Notebooks explore; `src/` holds anything that must run reliably twice. Keep raw data read-only so results stay reproducible.
