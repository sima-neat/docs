#!/usr/bin/env python3
"""Generate localized SVGs in the Developer Center software-stack diagram style."""
import argparse
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABELS = ROOT / 'src/components/ElxrFilesystem/labels.json'
DEST = ROOT / 'static/img/firmware-update'


def render(t, locale):
    slug = 'elxr3-' + locale
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 624" width="1440" height="624" role="img" aria-labelledby="{slug}-title {slug}-desc" lang="{locale}">
<title id="{slug}-title">{html.escape(t['title'])}</title>
<desc id="{slug}-desc">{html.escape(t['alt'])}</desc>
<defs>
  <linearGradient id="topAccent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#A4CC2D"/><stop offset="0.5" stop-color="#C0E8DB"/><stop offset="1" stop-color="#76A9F0"/></linearGradient>
  <linearGradient id="sdkGradient" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D9E9FF"/><stop offset="1" stop-color="#EEF6FF"/></linearGradient>
  <clipPath id="slotsClip"><rect x="48" y="280" width="720" height="236" rx="24"/></clipPath>
  <clipPath id="dataClip"><rect x="832" y="280" width="560" height="236" rx="24"/></clipPath>
  <filter id="softShadow" x="-8%" y="-12%" width="116%" height="132%"><feDropShadow dx="0" dy="8" stdDeviation="12" flood-color="#17314B" flood-opacity="0.08"/></filter>
  <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 8 4 0 8Z" fill="var(--subtle)"/></marker>
  <marker id="arrow-accent" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 8 4 0 8Z" fill="var(--blue)"/></marker>
  <marker id="arrow-link" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 8 4 0 8Z" fill="var(--green)"/></marker>
</defs>
<style>
  :root {{ color-scheme: light dark; --bg-start:#ffffff; --bg-end:#f4f8fb; --panel:#ffffff; --panel-soft:#f8fbff; --panel-alt:#f6fbf7; --border:#d9e5ef; --sdk-border:#76a9f0; --devkit-border:#b8d9bd; --text:#07120f; --muted:#334254; --subtle:#667484; --blue:#0969da; --green:#2f7d43; --icon-bg-blue:#edf4ff; }}
  @media (prefers-color-scheme: dark) {{ :root {{ --bg-start:#07131e; --bg-end:#102335; --panel:#102033; --panel-soft:#13283d; --panel-alt:#142b27; --border:#28435c; --sdk-border:#5d94dc; --devkit-border:#5e9a69; --text:#f4f8ff; --muted:#d3dfeb; --subtle:#9eb0c2; --blue:#7bb3ff; --green:#8fd8a0; --icon-bg-blue:#183250; }} }}
  text {{ font-family:'Avenir Next','Segoe UI',Arial,sans-serif; fill:var(--text); font-weight:400; }}
  .muted {{ fill:var(--muted); }}
  .small {{ fill:var(--subtle); }}
  .blue {{ fill:var(--blue); }}
  .green {{ fill:var(--green); }}
  .mono {{ font-family:'IBM Plex Mono',Consolas,monospace; }}
</style>
<rect width="1440" height="624" rx="30" fill="var(--bg-start)"/>
<rect width="1440" height="624" rx="30" fill="var(--bg-end)" opacity="0.34"/>
<circle cx="104" cy="84" r="76" fill="#76A9F0" opacity="0.06"/>
<circle cx="1312" cy="548" r="64" fill="#8FD8A0" opacity="0.08"/>
<!-- Paired storage panels use the same blue/green treatments as the SDK stack. -->
<rect x="48" y="280" width="720" height="236" rx="24" fill="var(--panel)" stroke="var(--border)" stroke-width="1.5" filter="url(#softShadow)"/>
<rect x="48" y="280" width="720" height="6" fill="url(#topAccent)" clip-path="url(#slotsClip)"/>
<rect x="832" y="280" width="560" height="236" rx="24" fill="var(--panel)" stroke="var(--devkit-border)" stroke-width="1.5" filter="url(#softShadow)"/>
<rect x="832" y="280" width="560" height="6" fill="url(#topAccent)" clip-path="url(#dataClip)"/>
<!-- Each input connector has one right-angle bend and enters the root from its side. -->
<path d="M368 336 V144 H448" fill="none" stroke="var(--blue)" stroke-width="2" marker-end="url(#arrow-accent)"/>
<path d="M1088 336 V144 H992" fill="none" stroke="var(--green)" stroke-width="2" marker-end="url(#arrow-link)"/>
<path d="M576 288 V336" fill="none" stroke="var(--subtle)" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#arrow)"/>
<rect x="448" y="112" width="544" height="84" rx="18" fill="var(--panel)" stroke="var(--border)" stroke-width="1.5"/>
<rect x="448" y="216" width="256" height="72" rx="18" fill="var(--panel-soft)" stroke="var(--sdk-border)" stroke-width="1.5"/>
<rect x="72" y="336" width="312" height="152" rx="14" fill="var(--icon-bg-blue)" stroke="var(--sdk-border)" stroke-width="1.5"/>
<rect x="408" y="336" width="336" height="152" rx="14" fill="var(--panel-soft)" stroke="var(--border)" stroke-width="1.5"/>
<rect x="856" y="336" width="256" height="152" rx="14" fill="var(--panel-alt)" stroke="var(--devkit-border)" stroke-width="1.5"/>
<rect x="1136" y="336" width="232" height="152" rx="14" fill="var(--panel)" stroke="var(--border)" stroke-width="1.5"/>
''']

    def text(x, y, value, size=17, weight=400, cls='', anchor='start'):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" class="{cls}" text-anchor="{anchor}">{html.escape(value)}</text>')

    text(720, 44, t['title'], 32, 500, anchor='middle')
    text(720, 80, t['example'], 17, cls='muted', anchor='middle')
    text(720, 144, t['root'] + '  /', 22, 500, anchor='middle')
    text(720, 176, t['merged'], 16, cls='muted', anchor='middle')
    text(72, 316, t['slots'], 22, 500)
    text(856, 316, '/data', 24, 500, 'mono')
    text(1368, 316, t['shared'], 15, cls='small', anchor='end')
    for x, slot, badge, color in [(96, t['slotA'], t['running'], 'blue'), (432, t['slotB'], t['inactive'], 'small')]:
        text(x, 364, badge, 14, 500, color)
        text(x, 396, slot, 24, 500)
        text(x, 428, ' '.join(t['base']), 17, cls='muted')
    text(96, 460, '/oldroot', 15, cls='mono small')
    text(432, 460, ' '.join(t['target']), 15, cls='small')
    text(576, 244, t['bundle'], 20, 500, anchor='middle')
    text(576, 272, 'sima-cli update', 15, cls='mono small', anchor='middle')
    text(872, 372, t['overlay'], 18, 500)
    text(872, 400, '/data/overlay/upper', 15, cls='mono small')
    for i, line in enumerate(t['custom']):
        text(872, 432 + i * 24, line, 17, cls='muted')
    text(1152, 372, t['other'], 18, 500)
    text(1152, 400, '/data/…', 15, cls='mono small')
    text(1152, 428, t['outside'], 15, cls='small')
    text(1152, 456, t['examples'], 15, cls='small')
    text(720, 560, t['reboot'] + ': ' + ' '.join(t['after']), 17, cls='muted', anchor='middle')
    text(720, 596, t['footer'], 15, cls='small', anchor='middle')
    parts.append('</svg>\n')
    return '\n'.join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--html', type=Path, help='Also write a self-contained English HTML preview')
    args = parser.parse_args()
    labels = json.loads(LABELS.read_text())
    DEST.mkdir(parents=True, exist_ok=True)
    for locale, content in labels.items():
        (DEST / f'elxr3-filesystem-{locale}.svg').write_text(render(content, locale))
    if args.html:
        args.html.write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Palette 3.0+ eLxr filesystem</title><style>body{margin:0;background:#fff}main{max-width:1040px;margin:auto}svg{display:block;width:100%;height:auto}</style><main>' + render(labels['en'], 'en') + '</main></html>\n')


if __name__ == '__main__':
    main()
