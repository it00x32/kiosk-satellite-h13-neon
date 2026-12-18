# H13 Neon – Kiosk Satellite Native Dashboard Skins

No-code skin plugin for [Kiosk Satellite](https://github.com/jxlarrea/kiosk-satellite) Native Dashboards (requires **2026.12.3** or later).

## Included Skins

1. **H13 Neon** – Deep dark navy (`#06080f`) with subtle hairline inactive cards (`#121621`). Active `tile` and `button` cards dynamically tint their thin `1.2 px` border, top-left corner sheen, and icon disc in each entity's own Home Assistant color (e.g. warm amber for lights, cyan for sensors/alarms/switches) with zero color clash.
2. **H13 Neon Cyan** – Same dark palette with a full **cyan outer neon glow** (`#20e4ff`) and crisp `#208497` border on all active cards.
3. **H13 Neon Amber** – Same dark palette with a full **warm amber outer neon glow** (`#d9934c`) and crisp `#8f7749` border on all active cards.

Designed for smooth rendering on wall tablets (no blurred text shadows, no frosted-glass card blur, single soft outer shadow on active cards).

## Included Cards

- **Forecast Chart** (`Information → Forecast Chart`) – Current weather header (condition icon, condition text, location name, temperature, humidity) above a 3–7 day forecast with smooth high/low temperature curves, value labels, precipitation bars, and an optional weather-aware sky gradient background. Supports optional separate temperature and humidity sensors (e.g. a local outdoor station).

## Install from GitHub (recommended)

1. Open **Plugin Manager** on your Kiosk Satellite device or in Remote Admin (port `2324`).
2. Install from GitHub repository: `it00x32/kiosk-satellite-h13-neon`.
3. Enable **H13 Neon**, then choose **H13 Neon**, **H13 Neon Cyan**, or **H13 Neon Amber** under **Settings → Native Dashboards → User Interface → Skin** (or per dashboard).

## Local build / ZIP install

```sh
python3 tools/build.py
```

Upload the resulting `dist/h13-neon-*.zip` via **Plugin Manager → Developer Tools → Install from ZIP**.
