# Platform detection prototype

This is a standalone, read-only prototype, not the original Ads Audit skill and
not a release artifact. Run it with Python 3.11+:

```sh
python prototypes/ads-audit/detect_platforms.py /path/to/project
```

The JSON output reports platform hints from known manifest filenames and selected
dependencies, along with relative file, line and matched signal. Multiple frameworks
can coexist in a monorepo; React as a dependency does not establish a web app.
Market, audience age, Free/Pro tier, Remote Config values, runtime ads and policy
compliance are explicitly unknown. Absence of a signal is not proof a framework or
ad SDK is absent; warnings indicate skipped or unreadable files. The prototype never
loads dependencies, evaluates project code, accesses an ad network or modifies the
project. It does not inspect ad SDKs, placements, consent, dynamic values or perform
a legal audit.

It skips hidden directories, symlinks, dependencies and common build/output paths,
and only reads recognized manifests up to 1 MB. This bounds exposure and noise but
can miss projects, custom configurations, generated manifests and dependencies.
Malformed package manifests are reported as warnings. Output excludes file contents
and dependency versions but relative paths may themselves be sensitive; review and
redact results before sharing. A framework hint is not proof of an installed,
compiled, shipped or running application.

Synthetic tests cover React, Next.js, Vue, Nuxt, PWA, Flutter, React Native, Expo,
Android and iOS manifest hints. They do not prove detection for every version or
project structure. Integrate only after obtaining the original Ads Audit skill and
reviewing compatibility, privacy, behavior and the full acceptance criteria.
