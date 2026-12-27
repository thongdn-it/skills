# Platform templates

Adapt templates to the existing application and SDK. They are starting points
and require network-specific consent, test IDs and integration testing.

[Web slot](../assets/templates/web/slot.mjs) reserves space and returns a cleanup
function. Call cleanup on navigation and consent withdrawal. The load callback
must check eligibility before any network request and return a cleanup function.
Avoid mounting hidden slots. Label advertising and keep it clear of controls.
Test narrow viewports, failed loads and navigation before release.
