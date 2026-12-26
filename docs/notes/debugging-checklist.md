# Debugging Checklist

1. Reproduce it reliably with the smallest input possible.
2. Read the actual error message, all of it.
3. Check what changed recently: `git log`, new data, new versions.
4. Print or log the values at the boundary where behaviour goes wrong.
5. Form one hypothesis, test it, repeat.

Changing three things at once fixes the bug and teaches nothing.
