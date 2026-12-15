#!/usr/bin/env python3
"""Rebuild graykit.css from tokens.json. Run: python3 tools/build-css.py"""
import json, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t = json.load(open(os.path.join(root, 'tokens.json')))
themes = [th['id'] for th in t['color']['themes']]
first = themes[0]
def val(tok, th):
    v = tok['value']
    return v if isinstance(v, str) else v.get(th, v[first])
out = ['/* Graykit Layered Theme v%s: generated from tokens.json by tools/build-css.py. Do not edit by hand. */' % t.get('version', 1)]
for f in t['type']['fonts']:
    out.append("@font-face{font-family:'%s';font-weight:%s;font-style:normal;font-display:swap;src:url(%s) format('woff2')}" % (f['family'], f['weight'], f['file']))
themed = t['color']['tokens'] + t.get('shadow', {}).get('tokens', [])
for th in themes:
    sel = ':root, [data-theme="%s"]' % th if th == first else '[data-theme="%s"]' % th
    out.append(sel + ' {\n' + '\n'.join('  --%s: %s;' % (k['name'], val(k, th)) for k in themed) + '\n}')
plain = ['  --%s: %s;' % (k['name'], k['value']) for k in t['color'].get('fixed', [])]
for fam in ('spacing', 'radius', 'size', 'duration'):
    plain += ['  --%s: %s;' % (k['name'], k['value']) for k in t.get(fam, {}).get('tokens', [])]
plain += ['  --font-%s: %s;' % (k, v) for k, v in t['type']['families'].items()]
out.append(':root {\n' + '\n'.join(plain) + '\n}')
for g in t['type']['groups']:
    for s in g['styles']:
        out.append('.gk-type-%s{font-family:var(--font-%s);font-size:%s;line-height:%s;font-weight:%s}' % (s['name'], s.get('family', g['family']), s['fontSize'], s['lineHeight'], s['fontWeight']))
open(os.path.join(root, 'graykit.css'), 'w').write('\n'.join(out) + '\n')
print('wrote graykit.css')
