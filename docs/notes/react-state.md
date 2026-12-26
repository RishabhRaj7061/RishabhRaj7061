# React State

- State lives in the lowest component that needs it; lift it only when siblings share it.
- Derive values during render instead of storing copies in state.
- Update state immutably: new arrays and objects, not mutations.
- `useEffect` is for synchronising with external systems, not for transforming data.

If two states always change together, they are probably one state.
