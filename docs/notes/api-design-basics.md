# API Design Basics

- Use nouns for resources (`/users/42/orders`) and HTTP verbs for actions.
- Return honest status codes: 201 for created, 404 for missing, 422 for invalid input.
- Error bodies should say what failed in a stable, machine-readable shape.
- Paginate list endpoints; an unbounded list will eventually time out.
- Version the API (`/v1/...`) before external clients depend on it.
