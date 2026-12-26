# Environment Variables

Configuration and secrets belong in environment variables, not in code.

- Commit a `.env.example` listing variable names with placeholder values.
- Add `.env` to `.gitignore` before creating the real file.
- In Python, read with `os.environ.get("API_KEY")` and fail loudly if a required value is missing.
- If a secret is ever committed, rotate it; deleting the commit is not enough.
