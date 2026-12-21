# Viewport geometry

Use the geometry tool to measure a manually observed snapshot. Collect coordinates
in a single consistent pixel coordinate system, relative to the viewport origin.
Record the device, orientation, screen state and collection method in your evidence.
The tool does not capture a screen, observe runtime behavior or assess compliance.

Save a JSON file such as the following.

```json
{
  "device": "mobile_web",
  "viewport": {"width": 100, "height": 100},
  "ads": [{"id": "ad1", "x": 0, "y": 0, "width": 100, "height": 50}],
  "controls": [{"id": "button1", "x": 50, "y": 40, "width": 20, "height": 20}]
}
```

From the skill directory, run

```sh
python scripts/viewport_geometry.py snapshot.json
```

Device values are `desktop_web`, `mobile_web` and `app`. Each rectangle needs
a unique ID and integer coordinates and dimensions. Rectangles are clipped to
the viewport and overlapping ad areas are counted once. The output includes
coverage and control overlap. An empty list means you observed no rectangles
in that group. If data is unavailable, record it as unknown in the audit and
do not substitute an empty list. Assess accessibility, timing and applicable
rules separately using runtime evidence.

The tool clips only to the viewport. It cannot detect scroll containers,
fixed navigation, overlapping layers or whether a creative has loaded. Record
whether coordinates describe the full ad section, the creative or a fallback.
When measuring visible area, account for scroll-container boundaries and
confirmed opaque overlays before entering rectangles. Split a visible region
into separate rectangles if necessary and give each a unique ID. Keep the
original bounds and clipping method in the audit. Split rectangles count
separately in the output, so retain their shared slot identity in the audit.
For translucent or unknown layers, report the uncertainty and check visual and
pointer behavior separately.
