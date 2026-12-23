# FastAPI Learning Notes

- Define request and response shapes with Pydantic models so invalid input fails early with a clear error.
- Keep route handlers thin: parse input, call a service function, return the result.
- Use `/docs` during development to try endpoints without writing a frontend first.
- Return proper status codes: 201 for created resources, 404 for missing ones, 422 for validation errors.
- Separate configuration (API keys, ports) from code using environment variables.
