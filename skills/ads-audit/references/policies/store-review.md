# Apple App Store and Google Play review draft

Source review date: 2026-12-21. Scope: research checklist for an eventual Ads Audit,
not an automated compliance rule, legal opinion, or finding about any app. Source
pages can change; reopen the full current policy and relevant SDK documentation
before each review. Applicable territory, distribution, audience, data flows, app
and SDK versions, exceptions and effective dates require human assessment. This
checklist applies to the new implementation. The private original was unavailable
for comparison. No application, store declaration, consent decision or test result is implied here.

## Source-based review points

| Topic | Source and review question | Evidence needed; limitation |
| --- | --- | --- |
| Apple tracking / ATT | [Apple user privacy and data use](https://developer.apple.com/support/user-privacy-and-data-use/) defines tracking and describes ATT authorization, including region-specific details. Apple describes an alternative EU prompt from iOS/iPadOS 27.2, with country-specific availability and re-prompt conditions. Confirm OS, storefront and current requirements. [ATT documentation](https://developer.apple.com/documentation/apptrackingtransparency) describes the purpose string, request and status. Determine whether the actual data flow is tracking under Apple's current definition and whether an exception or region-specific rule applies. A third-party consent choice is not automatically an ATT authorization. | Map first- and third-party SDK data, recipients and purposes; inspect `NSUserTrackingUsageDescription` and authorization handling where applicable. Test authorized, denied, restricted and not-determined states. A key or status alone does not establish the absence of tracking. |
| Apple privacy manifest | [Apple third-party SDK requirements](https://developer.apple.com/support/third-party-SDK-requirements/) explains manifests, listed SDK requirements and signatures. Review applicability by SDK/version and distribution context, not just the presence of a file. | Inventory included SDKs and versions, their manifests and Xcode's combined privacy report; compare declared data, tracking domains and required-reason API use with actual behavior and applicable rules. A manifest is an assertion, not runtime proof. |
| Apple privacy labels | [App privacy details](https://developer.apple.com/app-store/app-privacy-details/) includes practices of integrated third-party code. | Compare the published and candidate App Store Connect answers with current app and SDK data flows, linkage, purposes and privacy policy; retain redacted evidence and review exceptions in the full source. Only the developer can verify its actual declaration. |
| Google Play Data safety | [User Data policy](https://support.google.com/googleplay/android-developer/answer/10144311) and [form guidance](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en) cover collection, sharing and relevant third-party code, with specific definitions and exceptions. | Compare declared types, uses, sharing and security practices with app/SDK flows and the current privacy policy. Read the exceptions in context; do not automatically treat every transfer as reportable sharing or every omission as safe. |
| Google Play Families | [Families policies](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en) include target-audience, data, SDK and ads requirements. The full policy distinguishes child-only and mixed-audience cases and has specific ad-format conditions. Its interfering-ad examples include rewarded or opt-in ads that cannot be closed after 5 seconds. Review the exact context and current exceptions. | Verify declared and actual audience, age-screen behavior where applicable, SDK versions and certification, identifier handling, ad content and child-specific timing/interaction rules. Unknown age or unavailable SDK details remain UNKNOWN. Do not apply a general-audience exception as a Families exemption. |
| Interstitial and rewarded | [Google Play Ads policy](https://support.google.com/googleplay/android-developer/answer/9857753?hl=en), “Better Ads Experiences”, restricts unexpected full-screen interstitials and describes closeability and exceptions, including explicitly opted-in rewarded ads. Other disruptive-ad and Families provisions still need separate review. [Apple review guidelines](https://developer.apple.com/app-store/review/guidelines/) include advertising and privacy rules. | Use test ads; record the user action, ad format, timing, opt-in, visible close control and behavior on return. Test interstitial and rewarded separately. Do not apply the general 15-second condition to all rewarded ads, or infer that rewarded format overrides other rules. |

## Runtime test protocol: NOT RUN

Use an authorized test build, test accounts, test devices or emulators, test ads and
SDK-supported debug tools. Define platform/OS, build and commit, country, audience,
SDK version/configuration and test environment; avoid real identifiers and private
content in shared evidence. Confirm the instrumentation can observe relevant SDK
initialization, requests, declared purposes and external flows; encrypted, server-side
or uninstrumented behavior may remain unknown. Obtain permission before inspecting
traffic; do not weaken production protections or bypass platform security.

1. For Apple where ATT applies, establish distinct fresh test conditions for
   `notDetermined`, authorized, denied and restricted where the platform supports
   them. Capture the prompt and status, initialization sequence and data flows
   before and after the response. Exercise restart and settings changes where
   supported. Verify no tracking occurs when authorization is absent, subject to
   the applicable policy and documented exceptions; inability to observe a flow is
   UNKNOWN. A platform or region may limit available states or prompts: record that
   limitation rather than simulate a PASS.
2. For Google Play, test the app's applicable consent and ad-personalization choices,
   including grant, deny/withdraw and restart, and review SDK behavior and Data safety
   declarations. These choices are not ATT and neither platform's permission state is
   a substitute for the other's requirements. Verify child, mixed-age and unknown-age
   paths when relevant, with age-screen and SDK controls reviewed against the full
   Families policy. Do not use real children as test subjects for this checklist.
3. Exercise interstitial and explicitly opted-in rewarded flows separately, including
   choice not to opt in, initial display, close/skip controls, interruption, return,
   no-fill and network failure. Measure visible times and transitions with a redacted
   recording. Assess general and Families rules independently where applicable.
4. For every case record ID, preconditions, expected behavior and authoritative rule,
   actual behavior, timestamp, device/build/SDK, evidence location, reviewer and
   result. Use PASS only for a specifically observed expectation, FAIL for a supported
   mismatch, UNKNOWN for inadequate visibility and NOT RUN for unexecuted cases.
   Re-test after fixes; do not promote a case result into whole-app compliance.

No runtime permission or ad behavior has been tested in this research pass. A human
reviewer must assess the source, applicability and evidence; Antigravity must run
independent tests on the same candidate before owner acceptance. No production or
store configuration changes are authorized by this document.
