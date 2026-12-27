# Platform templates

Adapt templates to the existing application and SDK. They are starting points
and require network-specific consent, test IDs and integration testing.

[Web slot](../assets/templates/web/slot.mjs) reserves space and returns a cleanup
function. Call cleanup on navigation and consent withdrawal. The load callback
must check eligibility before any network request and return a cleanup function.
Avoid mounting hidden slots. Label advertising and keep it clear of controls.
Test narrow viewports, failed loads and navigation before release.

[React and Next.js](../assets/templates/react/AdSlot.jsx) wraps the web slot
in a client component. Keep callbacks stable, include the route key and change
the allowed callback when consent or eligibility changes. The effect cleans
up on unmount and route changes. Render on the client only; do not access
browser globals during server rendering. Verify hydration and navigation.
