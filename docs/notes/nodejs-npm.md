# Node.js and npm

```bash
npm install          # install from package.json + lockfile
npm run dev          # run a script
npm outdated         # see stale dependencies
```

- Commit `package-lock.json` so installs are reproducible.
- `dependencies` ship with the app; `devDependencies` are build/test only.
- Check a package's maintenance and size before adding it for one small function.
