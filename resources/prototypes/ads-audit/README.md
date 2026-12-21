# Platform detection prototype

These historical prototypes are retained for reference. The distributable
implementation and current usage instructions live in `skills/ads-audit/`.
Prototype behavior may differ from the packaged skill.

This is a standalone, read-only prototype, not the original Ads Audit skill and
not a release artifact. Run it with Python 3.11+:

```sh
python resources/prototypes/ads-audit/detect_platforms.py /path/to/project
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

## Static ad-signal prototype

Run `python resources/prototypes/ads-audit/scan_signals.py /path/to/project` for selected
SDK/dependency, mediation, placement, consent, dynamic-flag, Remote Config and
tier-related hints. Results contain only a category, relative path and line number;
source lines and identifiers are not printed. Review paths before sharing. The
program does not fetch a project, follow symlinks, execute code, call an SDK, send
traffic, change files or decide whether ads are displayed or lawful.

The pattern set is intentionally incomplete and language-independent. It can miss
renamed wrappers, generated files, indirect dependencies, alternate spellings and
runtime values; matches in strings, inline comments or multi-line comments can be
false positives. It ignores files over 1 MB, hidden/dependency/build directories
and many file types. Treat each hit as a review lead, never as a compliance finding;
review the real code privately. A missing hit is not proof of absence.

The synthetic answer key covers a small set of static cases, including a clean
negative control and a consent call. Exact matching on that set is useful regression
evidence only; it does not estimate accuracy on real projects or other SDKs. The
original personal Ads Audit skill remains unavailable, so the prototype is not yet
integrated or independently tested.

Run `python resources/prototypes/ads-audit/evaluate_signals.py` to compare the prototype with
the curated fixture answer key and report true positives, false positives and false
negatives per signal kind. Exit 0 means no mismatches in that set, 1 means a mismatch
and 2 means the evaluation could not be completed. Counts are not rates for a real
population and should not be used as evidence about production accuracy. The tool
reports counts rather than source contents or individual paths. It refuses to score
fixture sets when the scanner reports skipped or unreadable files.

Standalone multi-line `/* ... */` comments are ignored as a limited heuristic;
this is not a language parser. Inline comments, quoted strings, nested comments,
template syntax and other constructs can still lead to incorrect hints. Always
inspect evidence in context.
