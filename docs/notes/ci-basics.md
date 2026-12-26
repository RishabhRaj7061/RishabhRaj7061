# Continuous Integration Basics

CI runs tests automatically on every push and pull request.

- Keep the pipeline fast; slow CI gets ignored or skipped.
- Cache dependencies between runs where the platform allows it.
- A red build blocks merging; fix or revert, never merge around it.
- Pin action and runtime versions so failures mean code changed, not the environment.
