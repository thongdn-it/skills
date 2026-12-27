# Mobile advertising networks

Reviewed 2026-12-27. Verify current country, store, SDK and account eligibility
before setup. Mediation coordinates demand sources and requires compatible
adapters. Avoid initializing competing mediation stacks for the same inventory.

| Service | Setup and checks |
|---|---|
| AppLovin MAX | Create a publisher account, add the app and ad units, integrate the SDK and selected adapters, connect network accounts and verify with the integration tools. [Getting started](https://support.applovin.com/en/max/getting-started) |
| Unity LevelPlay | Create an account, add the app, configure ad units and privacy settings, connect networks and test integration. Check platform-specific SDK requirements. [Setup](https://docs.unity.com/en-us/grow/levelplay/platform/get-started/start) |
| Meta Audience Network | Determine the supported mediation partner or in-house bidding path. Verify app eligibility and configure the partner integration before serving. [Integration paths](https://audiencenetwork.atmeta.com/getting-started/partner-integration/) |
| Mintegral | Obtain publisher approval, add the app and placements, connect the supported bidding adapter and validate with test ads. Keep API credentials out of reports. [Publisher platform](https://www.mintegral.com/en/monetization) · [MAX network guides](https://support.applovin.com/en/max/mediated-network-guides/sdk-bidder-network-guides) |
| Pangle | Verify supported markets and store listing, add the app and choose a placement format. Check approval and SDK or mediation compatibility. [App setup](https://www.pangleglobal.com/knowledge/set-up-apps) · [Monetization](https://www.pangleglobal.com/knowledge/monetize-on-pangle) |

For each integration verify consent before requests, test devices, no-fill,
frequency limits and task completion. Rewarded ads require voluntary choice
and duplicate-safe reward delivery. Confirm live changes and submissions
according to [scoped authorization](../scoped-patches.md).
