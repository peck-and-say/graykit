# Changelog

## 0.1.11 (31-Dec-2026)
- New wording rule (README, "Name the action, not the gesture"): instructions never say "tap", "click", "touch" or "press"; name the control, the action or the result. "Hold" and "drag" are fine, "press" is only for physical buttons, and a setting that controls a gesture may name it ("Tap or Drag").
- `.gk-scrim` is navy in dark, `rgba(16,22,36,.45)`, instead of brown. Light is unchanged. Apps that override it can drop their own rule. No shadow change: dark has no brown shadows here.
- New guidance for an optional wide layout on phones and PC windows (README, "Wide layout"), from Super Solver 0.5.50. One change from its values: the line under the title is never under 13 real px (was 12.5 units), the smallest text size in Graykit.

## 0.1.10 (29-Dec-2026)
- Cards inside cards now follow the nested corner rule: setting cards (`.gk-set`) in the Settings sheet and card tiles (`.gk-tile`) on a `.gk-sheet` go from 20px to 18.7px. Tiles and setting cards anywhere else stay 20px. Text fields, buttons and pills are unchanged.
- `.gk-sheet` and the Settings sheet now set `--gk-outer-radius` and `--gk-gap`, so `.gk-nested` works on them without extra setup. If an app changes a sheet's padding, it should change `--gk-gap` too.
- README: the rule is mainly for cards inside cards; other items inside rounded corners are decided case by case.

## 0.1.9 (29-Dec-2026)
- New nested corner rule (README, "Nested corners"): inner radius = the larger of (outer radius - gap) and (outer radius x 2/3), where the gap is the full distance between the two edges, including any border. For a rounded box that sits inside another and follows its corners. Buttons and pills keep their own radius.
- New class `.gk-nested` applies it, from `--gk-outer-radius` and `--gk-gap`. No existing corners changed.

## 0.1.8 (28-Dec-2026)
- Rotate prompt wording is now a shared rule (README, "Rotate prompt wording"): heading "Rotate Your iPhone" / "Rotate Your iPad" / "Rotate Your Device", note "[App Name] only works in landscape orientation." Replaces "Turn Your … Sideways" and "… is made for landscape." From Peck & Say 0.3.11. Docs and token sample only; no CSS changes.

## 0.1.7 (15-Dec-2026)
- New doc `docs/STATUS-BAR.md`: the status bar setup that works (Peck & Say 0.3.4, copied by Super Solver). `apple-mobile-web-app-status-bar-style` black-translucent; `theme-color` meta and manifest `theme_color` + `background_color` #1F2A42; html, body and a full-bleed layer behind the app switch live between #EDEAE5 (light) and #1F2A42 (dark); no extra top strip and no early color paint. Warns that iPadOS reads the status bar meta and manifest only when the icon is added: test every change with backup, remove icon, add again, restore.
- New fixed color tokens `--page-light` (#EDEAE5) and `--page-dark` (#1F2A42), the page colors for both themes, set on `:root` so code can read both at once. They equal `bg` in each theme.
- Stage fit guidance (in the same doc): height = min(innerHeight, visualViewport.height, the screen's short side in landscape), refit on orientationchange. From Super Solver 0.1.21 (fixed the bottom cut off on iPhone 16 Pro Max).
- README: the scaled-stage section no longer lists an iPad status-bar fill.

## 0.1.6 (14-Dec-2026)
- New `.gk-scrim--stage` for apps that scale a fixed stage: the scrim sits inside the stage, so its card (About, PIN) scales with it, and bleeds `--gk-bleed` (default 100vmax) past the stage edges, so the bars around the stage dim too. Reported from Super Solver: moving `.gk-scrim` under `<body>` stopped the card scaling.
- New README section "Scaled stage": what goes inside the 1133 x 744 stage, what goes under `<body>`, and where scrims go.

## 0.1.5 (14-Dec-2026)
- Documented the shared theme setting: Light / Dark / Follow System (follows `prefers-color-scheme`; say "System", never a device name), as shipped in Peck & Say 0.3.0. Docs only; no CSS or token changes.

## 0.1.4 (14-Dec-2026)
- Same contents as 0.1.3 below, released under a new number. The 0.1.3 tag on GitHub points at the 0.1.2 commit; use 0.1.4.

## 0.1.3 (14-Dec-2026, tag is stale: use 0.1.4)
- New color token `icon-bg` for round icon buttons (`.gk-icon`: Back, theme, gear, music): light #E3DED6 (same as `tab`), dark #3A4867 (same as `soft`). In dark, `tab` on `bg` was only 1.1:1, so the buttons looked like floating icons. Tracks (toggle, segmented, closed tabs) keep `tab`. Reported from Super Solver.
- `.gk-scrim` note: it is `position: fixed; inset: 0`, so it covers the whole viewport only when it sits outside any transformed or scaled box. Render it under `<body>` (or a portal there), not inside a letterboxed game area.

## 0.1.2 (14-Dec-2026)
- New shared grown-up screen: **About** (`.gk-scrim`, `.gk-about`, `.gk-close`), taken from Peck & Say 0.2.74. Slots: lockup (logotype, then icon), tagline, "Designed by", version and release date, credits (12px), and the note "Large language models (LLMs) were used to assist development." Opened by a 2 second hold, no PIN; red X or tap outside closes.

## 0.1.1 (13-Dec-2026)
- New type styles to match Peck & Say: `page-title` 32px (the "Settings" screen title) and `dialog-title` 28px ("Enter Your PIN"). `display` 26px is for section titles inside a sheet.
- Settings shell gets the 32px "Settings" title (`.gk-page-title`) and "Back to Board".
- Rotate prompt note is 17px, matching the app.

## 0.1.0 (13-Dec-2026)
- First version, taken from Peck & Say 0.2.68.
- Color roles for light (warm neutral) and dark (navy), type scale, spacing, radius, shadows, sizes and durations.
- Changes from Peck & Say 0.2.68: `faint` text darkened to pass 4.5:1 (light #6C6760, dark #A0AABF; the old values live on as `faint-mark` for marks only); radius snapped to 16 / 20 / 24 / 28 plus pills; the rotate prompt now uses the base colors.
- Base components: Button, IconButton (hold gate), Toggle, Segmented, CardTile, SentenceStrip, CategoryTabs, Spinner, Popover, TextField, PinPad, NavRow, SettingsShell, RotatePrompt, Footer.
