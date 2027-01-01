# Graykit Layered Theme

A calm, wireframe-simple base for kids' iPhone and iPad apps. Every new app starts on the Graykit base, adds an Accent to tell it apart, and adds a Skin only if it calls for a detailed theme. Peck & Say is the first app on it and uses the base plus an Accent. Super Solver is next.

A later sibling, Graykit Pro, will cover more adult interfaces. Nothing here applies to it yet.

## The three layers

| | Graykit base | Accent | Skin |
|---|---|---|---|
| What it is | Neutral structure everyone shares | The app's distinguishing touch | Real materials and illustration |
| Layout, sizes, hit areas, spacing | Owns | No | No |
| Type sizes, Title Case UI, lowercase card labels | Owns | No | No |
| Font family | Geometric default, Rounded and Friendly options | May pick the default | No |
| Motion, spinner, tap feedback, progress | Owns | No | No |
| Neutral surfaces | Owns (light and dark) | Slight hue shift only | Paints over them through skin slots |
| Content colors (word classes, pack colors) | Slots only | Owns | No |
| Ornament (corner pieces, characters) | None | No | Owns, never over labels or symbols |
| Grown-up screens | Owns | No | No: always plain base |

**Skin slots.** Each component names the parts a Skin may paint: **face** (fill or texture), **edge** (bevel, rim, drop), **frame** (surround) and **ornament** (decoration). The base paints them flat. A Skin is never just a recolor or an added border: it is a real material layer such as wood, paper or felt.

## Content fundamentals

- American English everywhere: color, gray, "right away".
- UI headings, buttons and labels in Title Case: "Say It", "Save Backup", "Check for Updates".
- Card labels always lowercase and one line: "peanut butter", "all done". Long labels shrink to fit (26px down to 11px). They never wrap.
- Speak to grown-ups plainly and briefly. Settings pages stay lean: one line per row. Explanations go behind an (i) popover and warnings behind a (!) popover, never in inline text blocks.
- Dates read DD-MMM-YYYY ("13-Dec-2026").

### Name the action, not the gesture

Instructions never tell the reader to "tap", "click", "touch" or "press". Name the control, the action or the result, and stop there. This covers everything a person reads, and labels read by screen readers.

| Not this | This |
|---|---|
| Update Ready · Tap to Install | Install Update |
| Tap the red button to record | Ready to Record |
| Press and hold the lock for 2 seconds. A quick tap does nothing, so little fingers can't get in. | Hold the lock for 2 seconds. Letting go early does nothing, so little fingers can't get in. |
| Press-and-Hold Time | Hold Time |

- "Hold" and "drag" are fine: they are the action itself.
- "Press" is only for a physical button, such as the iPad's top button.
- Exception: a setting that controls a gesture may name it. "Tap or Drag" and "Drag Only" are good option names, and the setting's (i) popover may use the same words.
- Don't describe what the reader can already see (colors, shapes, where a button is).

## Visual foundations

- **Color.** Named by job, not hue. Light is a slightly warm neutral (`bg` #EDEAE5, `sheet` #F8F6F3, `card` #FFFFFF). Dark is navy (`bg` #1F2A42 with a soft radial light from `bg-glow` to `bg-deep`), never black. Neither theme uses pure white or pure black as a background. `go` (#3D6B4C) is the one action color.
- **Depth.** Light uses two soft warm shadows (`elev-1`, `elev-2`). Dark uses no shadows: surfaces step up in tone (`bg`, `sheet`, `card`, `soft`).
- **Type.** Geometric (Futura on Apple devices, Jost elsewhere) is the default, because its simple "a" and "g" match the letters children learn to write. Rounded (Nunito) and Friendly (Fredoka) are options. Never Comic Sans or Papyrus. Smallest text is 13px. Inputs are 16px so iOS never zooms.
- **Shape.** Everything is soft. Buttons, toggles and chips are pills. Tiles and rows use `radius-md` (tiles and setting cards on a sheet follow the nested corner rule below), the strip `radius-lg`, and sheets `radius-xl`.
- **Touch.** At least 44px on grown-up screens (`target-min`) and 48px for anything a child can reach (`target-kid`).
- **Contrast.** Text is 4.5:1 or better on its surface in both themes. `faint-mark` and `warn` are for marks and icons only, never small text.

### Nested corners

When a rounded box sits inside another rounded box and follows its corners, the inner radius is the larger of (outer radius - gap) and (outer radius x 2/3):

```css
border-radius: max(calc(var(--gk-outer-radius) - var(--gk-gap)), calc(var(--gk-outer-radius) * 2 / 3));
```

- `--gk-outer-radius` is the outer box's radius, for example `var(--radius-lg)`.
- `--gk-gap` is the full distance between the two edges, including any border.
- Buttons and pills keep their own radius.
- The rule is mainly for cards inside cards. For other items inside rounded corners, treat it as a guide and decide case by case.

The `.gk-nested` class in `graykit-components.css` applies the rule. Set both variables on the outer or the inner box. `.gk-sheet` and the Settings sheet already set them (28px radius, 24px gap), so card tiles and setting cards on a sheet are 18.7px. If you change a sheet's padding, change `--gk-gap` too. For a third box inside the second, set them again.

```html
<div style="border-radius: var(--radius-lg); padding: var(--space-8); --gk-outer-radius: var(--radius-lg); --gk-gap: var(--space-8)">
  <div class="gk-nested">…</div> <!-- 24 - 8 = 16px -->
</div>
```

## Motion and feedback

- Every tap sounds or moves right away. Nothing may feel broken or silent.
- Anything in progress shows progress somewhere. The spinner is a fixed green arc turning at one steady speed (`spin-turn`). Never use the Material-style arc that grows and shrinks.
- While a card's sound plays, the card shows a 20px spinner badge and further sound taps wait.
- A theme change is one clean fade (`fade`, 300ms).
- Theme setting (shared Settings › Appearance): three choices, **Light / Dark / Follow System**. Follow System tracks the device's appearance (`prefers-color-scheme`). Say "System", never a device name. The board header's sun/moon button switches Light and Dark in one tap.
- Grown-up gates need a press-and-hold (`hold`, 2s by default) with a filling ring, then a PIN.
- Reduced Motion slows the spinner and drops fades.

## Iconography

- Card symbols follow the OpenMoji style: flat color with a dark outline. Custom drawings match its outline weight.
- UI icons are simple 2px line drawings in `ink` or `muted`. No emoji in the interface.
- The clear button is a trash can, never an X.

## Shared grown-up screens

The PIN pad, rotate prompt, Settings shell, update button, version footer and About screen are identical in every app and always use the plain base, whatever Skin the app wears. Each app's repo logs every change to them in `docs/SHARED-SCREENS.md`, so the other apps can sync.

### Rotate prompt wording

Every app shows the same two lines, with its own device and app name filled in:

- Heading (Title Case, one line): **Rotate Your iPhone** / **Rotate Your iPad** / **Rotate Your Device** (any other device).
- Note: **"[App Name] only works in landscape orientation."** For example, "Peck & Say only works in landscape orientation."

Device test: user agent iPhone/iPod = iPhone; iPad, or Macintosh with touch = iPad; anything else = Device. The drawing follows the same test. Never say "sideways".

## Scaled stage (fixed-size apps)

Both apps draw a fixed 1133 × 744 stage (iPad mini landscape) and scale it to fit the screen. On an iPhone, or any screen with a different shape, side or top bars are left around it.

- **Inside the stage** (scales with it): the board, tabs, strip, tiles, sheets, and the cards and dialogs on top of them (About, PIN pad, Add Card). Size them in stage pixels.
- **Outside the stage, under `<body>`** (covers the real screen, never scales): the page background and bars (`bg`), and the rotate prompt. There is no separate status-bar fill: see [docs/STATUS-BAR.md](docs/STATUS-BAR.md).
- **Scrims dim the whole screen but their card scales with the stage.** Put the scrim inside the stage with `.gk-scrim.gk-scrim--stage`. It bleeds `--gk-bleed` (default `100vmax`) past every stage edge, so the bars dim too, and the card stays a child of the stage. Plain `.gk-scrim` (`position: fixed`) only covers the whole screen when it is not inside a transformed box. A transform turns "fixed" into "fixed to that box".
- Nothing between the scrim and `<body>` may clip it: no `overflow: hidden` on the stage or its parents (clip inside the board instead).
- Scale with `transform: scale()` on the stage only, never on a parent of `<body>`-level layers.

### Wide layout (optional)

On screens much wider than an iPad, an app may draw its kid screens on a second, wider stage, so they fill the screen. The iPad layout doesn't change, and the arrangement stays the same on every screen: only sizes and spacing change. Super Solver has used these values since 0.5.50 (`js/wide.js` and `css/wide.css` in super-solver/app).

| What | Value |
|---|---|
| Starts at | Width at least 1.7 times the height. iPads are 1.33 to 1.53; most phones and PC windows are 1.77 and up |
| Stage | 440 units tall, as wide as the screen. k = free screen height / 440 |
| Side margins | The larger of `env(safe-area-inset-left)` and `env(safe-area-inset-right)`, plus 3px, used on both sides; never under 14 units |
| Round buttons | `clamp(46, 44 / k, 64)` units, so never under 44 real px |
| Header text | Title 23 units. The line under it `max(13, 13 / k)` units, so never under 13 real px |
| Not changed | Settings, PIN pad, Grown-Ups Only and About keep the 1133 × 744 stage |

## Status bar and page color

Home screen web apps use one tested setup for the status bar, `theme-color`, the manifest colors and the page color (`--page-light` / `--page-dark`). It is in [docs/STATUS-BAR.md](docs/STATUS-BAR.md), with the stage fit code. iPadOS reads the status bar meta and the manifest only when the icon is added, so test every change by backing up, removing the icon, adding it again and restoring.

## Using it in an app

Apps are plain HTML, CSS and JS with no build step. Copy a tagged version of these files into the app (for example into `graykit/`) and load them first:

```html
<link rel="stylesheet" href="graykit/graykit.css">
<link rel="stylesheet" href="graykit/graykit-components.css"> <!-- optional: gk- component classes -->
<link rel="stylesheet" href="css/app-accent.css">            <!-- the app's own Accent (and Skin) -->
```

Set the theme on the root: `<html data-theme="light">` or `data-theme="dark"`.

- `graykit.css`: every token as a CSS custom property (`--bg`, `--ink`, `--go`, `--space-16`, `--radius-md`, `--font-geo` …), light and dark, plus the fonts. Generated from `tokens.json`; never edit by hand.
- `graykit-components.css`: the base components (`gk-btn`, `gk-tile`, `gk-strip`, `gk-pin` …), built only from tokens.
- An app's Accent and Skin go in the app's own stylesheet, loaded after these. They set content tokens or paint skin slots and never change sizes, spacing, type or motion.

## Changing Graykit

1. Edit `tokens.json` (or `graykit-components.css`).
2. Run `python3 tools/build-css.py` to regenerate `graykit.css`.
3. Note the change in `CHANGELOG.md` and bump the version. Pushing to main with a new top version in `CHANGELOG.md` makes the tag and GitHub release automatically (`.github/workflows/release.yml`, no "v" in tag names).
4. Each app copies the new version in when it is ready.

## Files

| File | What |
|---|---|
| `tokens.json` | The single source of truth for every token |
| `graykit.css` | Generated tokens and fonts |
| `graykit-components.css` | Base components |
| `fonts/`, `licenses/` | Jost, Nunito, Fredoka (SIL Open Font License) |
| `tools/build-css.py` | Rebuilds `graykit.css` |
| `docs/STATUS-BAR.md` | Status bar, page color and stage fit setup for home screen web apps |
## Fonts

Jost, Nunito and Fredoka are included under the SIL Open Font License (see `licenses/`). Futura is the system font on Apple devices and is not shipped.
