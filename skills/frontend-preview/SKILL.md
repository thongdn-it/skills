---
name: frontend-preview
description: Prepare authorized Vercel or Cloudflare preview deployments for frontend apps. Use for preview configuration and staging checks; skip production deployments and DNS changes.
---

# Frontend Preview

1. Identify account, team, project, root, framework and exact commit. Stop if the target or authorization is unclear.
2. Inspect build settings and required environment variable names without printing values. Build locally first.
3. For Vercel use a preview deployment only. For Cloudflare choose Pages for static output or a compatible Workers runtime for SSR/API; verify adapter support and bindings.
4. Deploy only with explicit preview permission. Read back deployment ID, URL, status and commit. Check home, deep route reload and filtering.
5. Test missing configuration locally. Record redacted logs and recovery steps. Never change production domains or roll back production without separate approval.

## Inputs and outputs

Provide an authorized preview project, provider, commit and build settings.

The result includes a verified preview URL and deployment ID, or a clear list of missing permissions.

## Activation examples

Use for “Prepare a Vercel preview for the authorized staging project.”

Skip for “Roll back a production domain.”

## References

Source topics: nextjs and feature-arch. Provider checks are described in [references/providers.md](references/providers.md).

The local scripts/preflight.py checks a JSON plan with target, provider, commit,
account, project and root. Pass --authorized only after obtaining preview
permission. This check cannot verify provider credentials or grant access.
