# Git Workflow I Use

- One branch per change, named after the work: `docs/model-notes`, `fix/login-redirect`.
- Small commits with messages that say why, not just what: `fix: keep session after refresh`.
- Check `git diff` before committing so debug prints and stray files stay out.
- Pull before pushing; resolve conflicts locally where tests can run.

A clean history makes it easy to find when a bug was introduced with `git bisect`.
