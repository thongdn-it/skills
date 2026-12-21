# Review exercise

The synthetic defective.patch in tests/fixtures/frontend/review removes the
late response guard. The clean control is shared/FilterPanel.tsx as committed.
Apply the patch only in an isolated copy. Expected finding: a request that
finishes after a newer query can replace the current results, including when
an API ignores cancellation. Restore the current guard and run the browser
late response case. The existing browser test covers cancellation; also test a
fetch implementation that resolves after abort to exercise the guard itself.

Review security boundaries in the Next route and client component. The fixture
uses public synthetic fruit data and contains no authentication. Production
authorization, SEO for actual public routes, and bundle budgets require project
specific evidence. Record measurements before making performance claims.
