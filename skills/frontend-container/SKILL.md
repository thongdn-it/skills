---
name: frontend-container
description: Package a React or Next.js frontend in Docker and verify the local container. Use for reproducible images and health checks; skip production rollout.
---

# Frontend Container

1. Determine whether output is static or needs a server. Inspect lockfile and supported Node runtime.
2. Use multi stage builds, pinned base images and frozen installs. Copy only runtime output; exclude credentials and local environment files.
3. Run as a non root user, expose the app port and add a health check. Fail clearly when required configuration is missing.
4. Build with a commit SHA tag, run locally with test configuration, check health and deep routes, restart and check again.
5. Inspect image contents for private files and record the digest and logs. Stop if Docker is unavailable.

## Inputs and outputs

Provide an app lockfile, runtime requirements and health endpoint.

The result includes a Dockerfile, image digest and local health and restart results.

## Activation examples

Use for “Build and check a local Next.js container.”

Skip for “Deploy a production Kubernetes cluster.”

## References

Container guidance is newly authored for this catalog. See [references/container.md](references/container.md) for a starting point.
