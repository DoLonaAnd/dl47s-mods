# -*- coding: utf-8 -*-
import json, re, html, subprocess
D = json.load(open('/home/claude/site/out/data.json', encoding='utf-8'))
byId = {i['id']: i for i in D['items']}
mods = {m['id']: m for m in D['mods']}
E = html.escape


def img(k, cls='ic'):
    return f'<img class="{cls}" src="data:image/png;base64,{D["icons"][k]}">'


def ref(id):
    i = byId[id]
    return f'<span class="ref">{img(i["icon"])}{E(i["name"])}</span>'


def recipe(i):
    r = i['recipe']
    if not r:
        return '<span class="mute">クラフト不可</span>'
    if r['type'] == 'shaped':
        rows = (r['rows'] + ['   '] * 3)[:3]
        cells = ''
        for row in rows:
            for c in row.ljust(3):
                x = r['key'].get(c)
                cells += f'<div class="c">{(img(byId[x["item"]]["icon"], "ci") if "item" in x else img(x["vi"], "ci")) if x else ""}</div>'
        leg = '<br>'.join(f'{img(byId[x["item"]]["icon"] if "item" in x else x["vi"], "li")}{E(byId[x["item"]]["name"] if "item" in x else x["v"])}' for k, x in r['key'].items())
        kind = ''
    else:
        cells = ''.join(f'<div class="c">{img(byId[x["item"]]["icon"] if "item" in x else x["vi"], "ci")}</div>' for x in r['items'])
        cells += '<div class="c"></div>' * (9 - len(r['items']))
        seen = []
        for x in r['items']:
            k = x.get('item') or x['v']
            if k not in seen: seen.append(k)
        leg = '<br>'.join(f'{img(byId[k]["icon"] if k in byId else next(x["vi"] for x in r["items"] if x.get("v") == k), "li")}{E(byId[k]["name"] if k in byId else k)}' for k in seen)
        kind = '<div class=mute>' + ('かまどで焼く' if r['type'] == 'smelt' else '並べ方は自由') + '</div>'
    cnt = f'<br><b>→ {r["count"]}個できる</b>' if r.get('count', 1) > 1 else ''
    return f'{kind}<div class="rc"><div class="g">{cells}</div><div class="rl">{leg}{cnt}</div></div>'


man = ''
for c in D['manual']:
    body = re.sub(r'\{icon:([a-z0-9_]+)\}', lambda m: ref(m.group(1)) if m.group(1) in byId else '', c['html'])
    color = mods.get(c['mod'], {}).get('color', '#3d7a2a' if c['mod'] == 'all' else '#6a6ad8')
    man += f'<section style="--k:{color}"><h2>{E(c["title"])}</h2>{body}</section>'

cat = ''
for m in D['mods']:
    its = [i for i in D['items'] if i['mod'] == m['id']]
    rows = ''
    for i in its:
        st = '<br>'.join(f'<span class="mute">{E(a)}</span> {E(b)}' for a, b in i['stats'])
        rows += f'<tr><td class="icn">{img(i["icon"], "big")}</td><td><b>{E(i["name"])}</b><div class="mute">{E(i["cat"])}</div><p>{E(i["desc"])}</p>{"<p class=st>" + st + "</p>" if st else ""}</td><td class="rcp">{recipe(i)}</td></tr>'
    cat += f'<section class="pb" style="--k:{m["color"]}"><h2>図鑑：{E(m["name"])}（{E(m["version"])}）</h2><p>{E(m["body"])}</p><table class="cat">{rows}</table></section>'

cover_icons = ''.join(img(byId[x]['icon'], 'cv') for x in ['rf_sword', 'tractor', 'solar_panel_ultimate', 'rf_helmet', 'sushi', 'strawberry', 'generator_wind', 'feeder', 'chip_fire', 'anchor_list'])
doc = f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><style>
@page {{ size:A4; margin:14mm 13mm; }}
body {{ font-family:'Noto Sans CJK JP',sans-serif; font-size:10pt; color:#1b1d21; line-height:1.6; }}
h1 {{ font-size:30pt; margin:0; color:#1d2a1a; }}
h2 {{ font-size:15pt; color:#fff; background:var(--k); padding:4px 10px; margin:0 0 8px; page-break-after:avoid; }}
h4 {{ font-size:11.5pt; margin:12px 0 4px; color:var(--k); page-break-after:avoid; }}
section {{ margin-bottom:12px; }}
table {{ border-collapse:collapse; width:100%; margin:6px 0; }}
th,td {{ border:1px solid #c8c2b4; padding:3px 6px; vertical-align:top; text-align:left; }}
th {{ background:#eee9dc; }}
img {{ image-rendering:pixelated; }}
.ic {{ width:22px; height:22px; vertical-align:middle; margin-right:3px; }}
.ref {{ display:inline-block; border:1px solid #c8c2b4; border-radius:4px; padding:1px 6px 1px 2px; margin:2px; font-size:9.5pt; }}
.grid2 {{ margin:4px 0; }}
.note {{ background:#fff6d8; border-left:4px solid #e0a800; padding:5px 10px; margin:8px 0; page-break-inside:avoid; }}
code {{ background:#eee9dc; padding:0 3px; }}
.cover {{ text-align:center; padding-top:55mm; page-break-after:always; }}
.cv {{ width:44px; height:44px; margin:3px; border:2px solid #3d7a2a; background:#c6c6c6; }}
.sub {{ color:#555; font-size:12pt; margin-top:6px; }}
.pb {{ page-break-before:always; }}
.cat td {{ font-size:9pt; }} .cat p {{ margin:2px 0; }} .cat tr {{ page-break-inside:avoid; }}
.icn {{ width:52px; text-align:center; }} .big {{ width:44px; height:44px; background:#c6c6c6; border:2px solid #8b8b8b; }}
.rcp {{ width:190px; }}
.rc {{ display:flex; gap:6px; align-items:flex-start; }}
.g {{ display:grid; grid-template-columns:repeat(3,18px); gap:1px; background:#8b8b8b; padding:2px; flex:none; }}
.c {{ width:18px; height:18px; background:#c6c6c6; font-size:8pt; font-weight:bold; text-align:center; line-height:18px; }}
.ci {{ width:16px; height:16px; margin:1px; }} .li {{ width:14px; height:14px; vertical-align:middle; margin-right:2px; }}
.rl {{ font-size:8pt; line-height:1.35; }}
.mute {{ color:#6b665c; }} .st {{ font-size:8.5pt; }}
ul,ol {{ margin:4px 0 6px; padding-left:20px; }}
</style></head><body>
<div class="cover"><div>{cover_icons}</div><h1 style="margin-top:16px">DL47s MOD 説明書</h1>
<div class="sub">Minecraft 1.12.2 ／ Forge 14.23.5</div>
<div class="sub">RedPower 2.2.0 ・ Farmers 1.1.0 ・ Anchor Points 1.1.0 ・ Mega Stacks 1.0.4 ・ GUI Scale Plus 1.0.1 ・ Player Locator 1.0.0</div>
<div class="sub" style="margin-top:20px;font-size:10pt">前半が説明書、後半がアイテム・ブロックの図鑑（レシピつき）です。</div></div>
{man}{cat}</body></html>'''
open('/home/claude/site/out/manual_print.html', 'w', encoding='utf-8').write(doc)
subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                '--print-to-pdf=/home/claude/site/out/DL47s_manual.pdf', 'file:///home/claude/site/out/manual_print.html'],
               capture_output=True, timeout=120)
print('ok')
