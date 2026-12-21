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

## References

Source topics: vercel-react-best-practices, vercel-composition-patterns, react, web-design-guidelines.
