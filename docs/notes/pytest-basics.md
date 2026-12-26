# Pytest Basics

- Test files start with `test_`, and so do test functions.
- Plain `assert` statements give detailed failure output.
- `pytest.raises` checks that invalid input raises the expected error.
- Fixtures share setup; parametrize runs one test over many inputs.

```bash
pytest -q            # quiet summary
pytest -k scaling    # only tests matching 'scaling'
```

A failing test should be reproducible with a single command.
