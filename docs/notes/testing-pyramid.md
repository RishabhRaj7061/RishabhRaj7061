# The Testing Pyramid

- Many unit tests: fast, focused, pinpoint failures.
- Fewer integration tests: components working together, including the database.
- Very few end-to-end tests: whole user flows, slow but high confidence.

An inverted pyramid (mostly E2E) is slow and flaky. Test behaviour, not implementation details, so refactoring does not break the suite.
