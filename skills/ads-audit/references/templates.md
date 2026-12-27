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

[React Native and Expo](../assets/templates/react-native/useAdPlacement.js)
provides a loading hook for an app-owned SDK adapter. Supply stable callbacks
and update eligibility on consent and foreground changes. The adapter must
check consent again before showing, apply frequency caps and release resources.
The hook returns `{ ready, show, invalidate }`. Call
`show(context, canShow, onError)` to consume the preloaded instance without
loading it again. Call `invalidate()` when eligibility changes. For non-hook
use, retain a `createAdPlacement` controller per placement and pass it to
`showPlacement`. This replaces the earlier boolean hook return value and
the standalone adapter-based show call.
Use a native development build when the SDK requires native modules. Test on
iOS and Android with test ads. Grant a voluntary reward only on the SDK reward
callback and deduplicate it in the app.

[Flutter](../assets/templates/flutter/ad_slot.dart) supplies a widget with an
app-owned adapter. Pass current eligibility through allowed and replace the
adapter when the placement changes. The widget discards stale loads and
releases resources. Add SDK-specific consent, foreground checks, caps and
layout constraints. Verify with widget tests and test devices before release.

The web slot accepts an AbortSignal and replaces an existing slot in the
same container. Call cleanup immediately on consent withdrawal. The mobile
[placement policy](../assets/templates/react-native/placementPolicy.js) illustrates
foreground, notification, exam and reward gates. Persist reward receipts
transactionally in the backend; the in-memory example is not durable.

## Platform verification

The repository includes synthetic fixtures in tests/fixtures/next and
tests/fixtures/flutter. For Next, copy the fixture into a temporary project,
copy the React and Web templates into its templates directory, run npm ci and
npm run build, then start Next locally and verify the test ad mounts without
browser errors. For Flutter, create a temporary Flutter project, copy
ad_slot.dart into lib and the fixture into test. Change the fixture import to
package:<project_name>/ad_slot.dart, then run flutter analyze and flutter test.
These checks use fake adapters. Test real SDK integration and device behavior
with the project's approved test ad configuration before release.
