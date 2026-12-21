---
name: frontend-testing
description: Design and run frontend unit, integration and browser tests using Vitest, MSW and Playwright. Use for filter behavior, API failures and retries; skip deployment tasks.
---

# Frontend Testing

1. Inspect test configuration and map acceptance criteria to unit, integration and browser cases.
2. Test pure filtering with empty, boundary and mixed case inputs. Use MSW for success, failure and retry; reset handlers between cases.
3. Test loading, no results, retry and out of order responses. Use role based Playwright locators and isolated data.
4. In an isolated fixture introduce a deliberate logic fault, confirm the relevant test fails, restore it and run twice independently.
5. Record commands, outcomes and sanitized traces. Avoid real APIs and record browser prerequisites.

## References

Source topics: vitest, msw, playwright, tdd.
