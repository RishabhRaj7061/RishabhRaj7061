# Security Basics

- Hash passwords with a dedicated algorithm (bcrypt/argon2), never plain or fast hashes.
- Parameterise SQL queries; string-built queries invite injection.
- Escape user content when rendering HTML to prevent XSS.
- Keep secrets in environment variables and rotate anything ever committed.
- Update dependencies; known vulnerabilities are the easiest way in.
