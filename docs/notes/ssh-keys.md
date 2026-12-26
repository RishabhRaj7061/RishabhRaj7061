# SSH Keys

```bash
ssh-keygen -t ed25519 -C "you@example.com"
cat ~/.ssh/id_ed25519.pub   # public key: safe to share
ssh -T git@github.com       # test GitHub access
```

- The private key (`id_ed25519`, no `.pub`) never leaves your machine.
- Use a passphrase and let the agent remember it for the session.
- One key per device makes revoking a lost laptop painless.
