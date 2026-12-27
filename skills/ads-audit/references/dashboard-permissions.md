# Dashboard permissions

Establish the account, application, environment, approved plan and requested
action before opening a dashboard. Verify the signed-in account and available
permissions. If access is missing, provide manual steps.

| Action | Authorization |
|---|---|
| Read reports, policy or settings | Authorized read access |
| Create a new ad unit | Approved plan for the specific app and environment |
| Register through a referral | Confirm the referral and disclosure first |
| Submit or resubmit for review | Confirm each submission |
| Enable production ads | Confirm the production change |
| Delete units or change live settings | Confirm the exact change and rollback |
| Identity, OTP, tax and banking | User completes directly |

Record the approved scope without storing credentials or sensitive identity
data. If a write times out, read back the current state before retrying.
Capture the prior configuration for live changes and verify the result.
