# Reading Python Tracebacks

Read a traceback from the bottom up:

1. The last line names the exception and its message, e.g. `KeyError: 'price'`.
2. The frame just above it is where your code triggered the error.
3. Earlier frames show the call chain that got there.

Fix the first error only, then rerun; later errors often disappear with it. Copying the exact exception name into a search beats searching the whole traceback.
