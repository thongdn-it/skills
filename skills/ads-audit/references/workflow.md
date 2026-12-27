# Evidence and review

1. Establish scope and revision. Scan only the authorized local directory.
2. Inspect platform and SDK hints. Check adapters, placement calls, consent
   initialization, dynamic flags and Free/Pro gates in context. Record file and
   line; distinguish configuration from observed requests.
   Trace initialization and preload calls back to their callers. Check whether
   the applicable consent state is evaluated before each call. A
   non-personalized request setting alone does not establish consent.
3. On authorized test environments, exercise consent granted, denied and
   withdrawn; Free and Pro; offline, slow and no-fill; foreground and navigation.
   Check actual requests, rendering, close controls and accessibility.
   On client-side navigation, inspect previously attached ad scripts as well as
   the current render gate. Record script presence separately from observed
   network activity. A disabled render flag does not prove requests stopped.
   At responsive breakpoints, check whether CSS-hidden slots still mount,
   enqueue requests or insert scripts. Measure the slot and its clipping
   ancestors, including sticky containers. Verify consent signals separately
   for each format and record the actual viewability events.
   For embedded third-party content, record the frame's effective origin
   and sandbox permissions. A same-origin srcdoc frame with both
   allow-scripts and allow-same-origin can access the parent. A cross-origin
   frame retains its own origin with allow-same-origin. In an isolated test,
   use synthetic parent DOM and storage markers to check access. Review
   postMessage origin validation and verify referrer policy using synthetic
   URLs and request headers. Distinguish simulated access from observed
   disclosure.
   For ad-reporting controls, test successful delivery, server failure and
   offline behavior with synthetic reports. Compare the response, local
   persistence, visible feedback and banner state. Local storage alone does
   not establish server receipt. Check retry and duplicate handling where
   implemented, and record untested paths.
   For manually measured viewport snapshots, see [Viewport geometry](viewport.md).
4. Compare current policy and network terms with the actual product. Record
   applicability and unknowns. Never infer compliance from a dependency match.
5. Review revenue by consistent time window, currency and denominator. Track
   latency, accidental interaction and retention guardrails alongside revenue.
   Define experiment stop criteria and rollback before rollout.
6. Give each finding an ID, evidence, confidence, impact, proposed fix and
   verification. Record NOT RUN for missing checks. After approved changes,
   rerun the affected checks and report remaining issues.

Scanner output may contain sensitive relative paths. Redact before sharing.
It skips dependencies, hidden directories, large files and symlinks; custom
wrappers, generated code and runtime settings may be missed.

## Routing and authorization

Use [routing](routing.md) to select the requested workflow. Audit modes inspect
authorized sources without changing project files or dashboard settings.
Implementation requires explicit scope and branch approval. Record the
approved actions and stop when a proposed change exceeds that scope.
