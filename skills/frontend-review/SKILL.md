---
name: frontend-review
description: Review React or Next.js changes for correctness, security, performance and SEO. Use for a PR or diff review; skip when asked only to implement a feature.
---

# Frontend Review

1. Read the diff and acceptance criteria. Inspect affected callers and tests.
2. Check data validation, authorization, secret exposure, error handling and race conditions. Examine rendering and bundle changes; inspect metadata and canonical URLs where relevant.
3. Reproduce findings using focused commands. Report severity, file and line, impact, reproduction and suggested regression test.
4. Compare performance using the same environment and workload before and after; label unmeasured claims.
5. Recommend changes or acceptance based on evidence. State limits and check the fixed diff again.

## Inputs and outputs

Provide a diff, acceptance criteria and relevant application files.

The result includes findings with file, line, impact and reproduction, plus a review recommendation.

## Activation examples

Use for “Review this Next.js PR for data exposure and SEO issues.”

Skip for “Implement a new feature without reviewing a diff.”

## References

Source topics: vercel-react-best-practices, vercel-composition-patterns, react, web-design-guidelines.
