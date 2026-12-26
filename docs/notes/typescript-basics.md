# TypeScript Basics

```ts
interface House { sqft: number; bedrooms: number }
const pricePerSqft = (h: House, price: number): number => price / h.sqft;
```

- Types catch mismatched shapes at compile time instead of runtime.
- Prefer `unknown` over `any` for untrusted data, then narrow it.
- Let inference work; annotate boundaries, not every local variable.
