# NumPy Broadcasting

Broadcasting lets arrays of different shapes combine without explicit loops.

- Dimensions are compared from the right; each pair must be equal or one of them 1.
- Subtracting a per-column mean from a matrix is the classic example: `(1000, 5) - (5,)` works.
- When shapes clash, NumPy raises instead of guessing, which catches real bugs.

```python
import numpy as np
x = np.arange(6).reshape(2, 3)
print(x - x.mean(axis=0))
```
