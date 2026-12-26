# Docker Basics

- An image is the packaged app plus its environment; a container is a running image.
- Keep images small: use slim base images and a `.dockerignore` for `.venv`, `.git`, and caches.
- Pin versions in the Dockerfile so builds are reproducible.
- Environment variables inject config at run time; never bake secrets into an image.

```bash
docker build -t my-app .
docker run --rm -p 8000:8000 my-app
```
