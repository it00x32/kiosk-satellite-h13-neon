# H13 Neon – Kiosk Satellite Native Dashboard Skins

No-code skin plugin for [Kiosk Satellite](https://github.com/jxlarrea/kiosk-satellite) Native Dashboards (requires **2026.12.3** or later).

## Included Skins

1. **H13 Neon** – Deep dark navy (`#06080f`) with subtle hairline inactive cards (`#121621`). Active `tile` and `button` cards dynamically render a soft per-entity outer neon glow, diagonal corner sheen, crisp `1.2 px` border, and pinned light text (`#eff1fd`) in each entity's own Home Assistant color (e.g. warm amber for lights, cyan for sensors/alarms/switches) with no dark-text contrast glitches.
2. **H13 Neon Cyan** – Same dark palette with a native **cyan outer neon glow** (`#20e4ff`) and crisp `#24b2cc` border on all active cards.
3. **H13 Neon Amber** – Same dark palette with a native **warm amber outer neon glow** (`#d9934c`) and crisp `#b8914f` border on all active cards.

## Styled Built-in Cards

- **`tile` & `button`:** Pinned dark `#121621` fill (prevents solid-color fills on active switches/automations), crisp light labels, subtle diagonal sheen, and soft active border glow.
- **`separator`:** Clean fading neon gradient line with zero blur passes. When no explicit `color` is set, the three built-in `line_style` options map to neon accents:
  - **Solid:** Neon Cyan (`#20e4ff`)
  - **Dashed:** Warm Amber (`#f5a642`)
  - **Dotted:** Neon Violet (`#b86bff`)

## Privacy & Data

This is a **no-code** plugin. It executes no code, makes no network requests, and sends no data anywhere. It only provides styling JSON files and a plugin icon for Kiosk Satellite's native dashboards.

## Installation

### Community Plugins (Recommended)

H13 Neon is listed in [Community Plugins](https://kiosksatellite.com/plugins/). Use the button below to open it in your Kiosk Satellite and install it.

[![Install in Kiosk Satellite](https://kiosksatellite.com/img/badges/plugin-add.svg)](https://kiosksatellite.com/redirect/plugin/?repository=it00x32/kiosk-satellite-h13-neon)

Or search for `H13 Neon` in **Settings > Plugin Manager > Browse plugins** in Kiosk Satellite.

### Manual

1. Open **Settings > Plugin Manager** in Kiosk Satellite and turn on **Enable Plugins**.
2. Choose **Add plugin**, paste `https://github.com/it00x32/kiosk-satellite-h13-neon` and choose **Preview**.
3. Review the plugin and choose **Trust and install**.
4. Choose **H13 Neon**, **H13 Neon Cyan**, or **H13 Neon Amber** under **Settings > Native Dashboards > User Interface > Skin** (or per dashboard).

## Local build

```sh
python3 tools/build.py
```

Upload the resulting `dist/h13-neon-*.zip` via **Plugin Manager → Developer Tools → Install from ZIP**.
