# Changelog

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
