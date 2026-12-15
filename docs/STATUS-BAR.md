# Status bar and page color (home screen web apps)

This is the setup that works on iPad and iPhone home screen web apps. Peck & Say shipped it in 0.3.4, and Super Solver copied it exactly after three attempts of its own failed. Start every new app from it, and change nothing here without the re-add test below.

## Before you test anything: re-add the icon

> **iPadOS and iOS read the status bar meta tag and the manifest only when the icon is added to the Home Screen.** After that they keep the values they saw, even when the app updates. Reloading, updating the service worker or relaunching the app does not pick up a change.

So every change to these values needs the full cycle:

1. In the app, **save a backup** (Settings, Backup).
2. **Remove the icon** from the Home Screen.
3. Open the app in Safari and **add it to the Home Screen again**.
4. Open it from the new icon and **restore the backup**.

Testing a change without this cycle shows the old values and gives misleading results. Most failed attempts at the status bar came from this.

## The setup

| Where | Value |
|---|---|
| `<meta name="apple-mobile-web-app-status-bar-style">` | `black-translucent` |
| `<meta name="theme-color">` | `#1F2A42` (`--page-dark`) |
| manifest `theme_color` | `#1F2A42` (`--page-dark`) |
| manifest `background_color` | `#1F2A42` (`--page-dark`) |
| `html`, `body` and a full-bleed layer behind the app | switch live: `#EDEAE5` (`--page-light`) in light, `#1F2A42` (`--page-dark`) in dark |

With `black-translucent` the page runs up under the status bar, so the color behind the clock and battery is simply the page color. Nothing else paints there.

**Do not add:**

- an extra top strip or status-bar fill (no `#topfill`, no div sized to `env(safe-area-inset-top)` with its own color);
- an early color paint (no inline script or style that paints a color before the app starts);
- other values for `theme-color` or the manifest colors.

## Markup

```html
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">
<meta name="theme-color" content="#1F2A42">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="manifest" href="manifest.webmanifest">
...
<body>
<div id="bg" aria-hidden="true"></div>  <!-- full-bleed page layer, first child of body -->
<div id="stage"></div>
```

```json
"display": "standalone",
"background_color": "#1F2A42",
"theme_color": "#1F2A42"
```

The manifest cannot read CSS variables, so `#1F2A42` is written out there and in the meta tag. Keep it equal to `--page-dark`.

## CSS

```css
html, body { margin: 0; height: 100%; overflow: hidden; overscroll-behavior: none; }
html, body { background: var(--page-light); }
/* taller and wider than the screen, so no strip of another color shows at any edge */
#bg { position: absolute; left: -50px; right: -50px; top: -100px; height: calc(100lvh + 300px);
      z-index: -1; background: var(--page-light); pointer-events: none; }
html[data-theme=dark] #bg { background: var(--page-dark); }
```

## Switching theme live

When the theme changes, set all of these together (Peck & Say does it in one step, inside a single crossfade):

```js
const css = getComputedStyle(document.documentElement);
const page = css.getPropertyValue(dark ? '--page-dark' : '--page-light').trim();
const de = document.documentElement;
de.dataset.theme = dark ? 'dark' : 'light';   // #bg follows by CSS
de.style.background = page;
document.body.style.background = page;
const m = document.querySelector('meta[name=theme-color]');
if (m) setTimeout(() => m.setAttribute('content', page), 150);
```

The `theme-color` meta starts as `#1F2A42` in the HTML. Peck & Say also moves it to the page color 150 ms after a theme change; this is part of the setup Super Solver copied, so keep it.

## Fitting the stage below the status bar

The status bar always shows over home screen web apps on iPad. Keep the stage below it by measuring `env(safe-area-inset-top)` with a hidden probe, and take the height from the smallest of the sizes the browser reports. `innerHeight` alone can be too tall (it cut off the bottom of Super Solver on iPhone 16 Pro Max).

```js
const probe = document.createElement('div');
probe.style.cssText = 'position:fixed;top:0;left:0;height:env(safe-area-inset-top,0px);width:0;visibility:hidden';
document.body.appendChild(probe);
function fit() {
  const top = probe.getBoundingClientRect().height || 0;
  const W = window.innerWidth;
  let vh = window.innerHeight;
  const vv = window.visualViewport;
  if (vv && vv.height) vh = Math.min(vh, vv.height);
  // in landscape, never taller than the screen's short side
  if (W > vh && screen.width && screen.height) vh = Math.min(vh, Math.min(screen.width, screen.height));
  const H = vh - top;
  const s = Math.min(W / 1133, H / 744);
  stage.style.top = (top + H / 2) + 'px';
  stage.style.transform = 'translate(-50%, -50%) scale(' + s + ')';
}
window.addEventListener('resize', fit);
if (window.visualViewport) visualViewport.addEventListener('resize', fit);
// iOS can report the old size when orientationchange fires: fit again once it settles
window.addEventListener('orientationchange', () => { fit(); setTimeout(fit, 300); });
fit();
```

Super Solver ships this from 0.1.21.
