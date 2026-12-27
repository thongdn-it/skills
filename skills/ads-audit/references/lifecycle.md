# Advertising lifecycle

[Reference implementation](../assets/templates/lifecycle.mjs) defines a small
adapter contract. Adapt it to the SDK and platform lifecycle. The caller owns
consent, environment, route exclusions, per-session caps and the kill switch
through the allowed predicate. Invalidate pending loads on navigation or consent
changes. The SDK adapter owns load, show and dispose. Resolve show only when
the display is complete. Record impressions from SDK callbacks.

Use separate placement instances for separate caps. Handle no-fill and errors
without blocking the core task. Persist caps when required by the product.
Remote configuration must have safe defaults and an expiry policy. Verify
consent again before display. Test loading, denial, invalidation and cooldown
with synthetic adapters before integrating test ads.

For revenue estimates use `scripts/forecast_revenue.py` with explicit daily
opportunities, fill rate, display rate, eCPM and currency for each scenario.
Record sources and assumptions. The monthly and annual estimates assume 30
and 365 days respectively at a constant daily rate.
