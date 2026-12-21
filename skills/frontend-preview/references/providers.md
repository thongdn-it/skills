# Preview provider checklist

Record commit, authorized account and project, target, deployment ID, URL and
status. Never record secret values. Check the home page, direct navigation to
a nested route, and filter failure and retry.

## Vercel

Confirm team, project and root in the authorized account. Match framework,
install and build settings to the lockfile. Check preview variable names and
scope. Build locally. Use the provider's preview deployment flow without
production flags. Stop on missing project linkage or authorization.

## Cloudflare

Use Pages for a static build with an appropriate output directory and route
fallback. For SSR or API routes verify the framework adapter and its supported
runtime before selecting Workers. Check required bindings in the preview
environment. Test locally with the matching runtime; fail closed on missing
bindings. Deploy only to an authorized preview target and verify the returned
URL. Do not change DNS.

## Failure

Keep the last known working preview. Diagnose using redacted build logs,
configuration names and the exact commit. Rebuild after correction. A local
build cannot establish that a hosted deployment succeeded.
