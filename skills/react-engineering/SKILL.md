---
name: react-engineering
description: Implement or refactor React and TypeScript features, hooks and typed API clients. Use for React list filters, state, loading and error handling; skip for unrelated backend work.
---

# React Engineering

1. Inspect package.json, lockfile, router, TypeScript settings and nearby conventions. State acceptance criteria before editing.
2. Model API data as unknown at the boundary; validate required fields and narrow errors. Keep transport separate from rendering.
3. Keep state near its owner; derive filtered values. For remote filters, cancel superseded requests and ignore late responses even when cancellation fails. Preserve the latest query on retry.
4. Render loading, empty, error and success states. Keep controls usable during requests; use stable keys and semantic labels.
5. Run the project's lint, typecheck, tests and build. Report commands, failures and files changed.

## Inputs and outputs

Provide a React project and a request to filter a remote list.

The result includes changed components and API types, with lint and test results.

## Activation examples

Use for “Add a filter to the React product list.”

Skip for “Calculate a monthly invoice total in a backend service.”

## References

React and TypeScript guidance from react-agent-skills: react, typescript, feature-arch, tanstack-query, zod.
