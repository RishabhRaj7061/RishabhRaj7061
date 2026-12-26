# JavaScript Fetch

```js
const res = await fetch("/api/houses");
if (!res.ok) throw new Error(`request failed: ${res.status}`);
const houses = await res.json();
```

- `fetch` only rejects on network failure; HTTP errors still resolve, so check `res.ok`.
- Show loading and error states; a blank page is not a state.
- Abort stale requests with `AbortController` when inputs change quickly.
