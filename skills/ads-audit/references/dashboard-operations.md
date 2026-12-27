# Dashboard operations

1. Verify the owner, account, app, environment and authorized action. Read
   current settings and record a redacted snapshot before proposing changes.
2. Map each placement to a format and network. Check for an existing unit
   before creating one. Request approval according to
   [dashboard permissions](dashboard-permissions.md).
3. Use the authorized API or dashboard. Record the unit mapping without
   credentials. After a timeout, read back the state before retrying to avoid
   duplicates. If access is unavailable, provide manual steps.
4. Verify the created unit and application configuration. Test with test ads
   in a nonproduction environment. Check consent, no-fill and placement caps.
5. For live changes, confirm the exact change and rollback with the owner.
   Restore the saved configuration only after authorization and verify it.
   Record the result and unresolved checks.

Never store passwords, OTP, tax or bank data. Leave identity verification and
payment changes to the account owner.

The optional `scripts/dashboard_policy.py` models authorization and timeout
readback for synthetic checks. Its inputs must come from verified account
access and explicit approval. It cannot grant access or execute writes.
