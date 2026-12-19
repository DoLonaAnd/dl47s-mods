# -*- coding: utf-8 -*-
import base64, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import MODS, ITEMS, V, RP, FA, MISC
from manual import MANUAL

OUT = '/home/claude/site/out'
os.makedirs(OUT, exist_ok=True)


def path(icon):
    pre, rest = icon.split(':', 1)
    return {'rp': RP, 'fa': FA, 'misc': MISC, 'v': '/home/claude/art/van/', 'iso': '/home/claude/art/isoicons/'}[pre] + rest + '.png'


icons = {}


def icon_key(icon):
    if icon not in icons:
        icons[icon] = base64.b64encode(open(path(icon), 'rb').read()).decode()
    return icon


ids = {i['id'] for i in ITEMS}


def ing(tok):
    if tok.startswith('@'):
        t = tok[1:]
        assert t in ids, t
        return {'item': t}
    assert tok in V, tok
    return {'v': V[tok], 'vi': icon_key('v:' + tok)}


items = []
for it in ITEMS:
    r = it['recipe']
    rec = None
    if r:
        if r['type'] == 'shaped':
            rec = dict(type='shaped', rows=r['rows'], key={k: ing(v) for k, v in r['key'].items()}, count=r['count'])
        else:
            rec = dict(type=r['type'], items=[ing(x) for x in r['items']], count=r.get('count', 1))
    items.append(dict(id=it['id'], mod=it['mod'], name=it['name'], cat=it['cat'], icon=icon_key(it['icon']),
                      desc=it['desc'], stats=it['stats'], recipe=rec, tags=it['tags']))
mods = [dict(m, icon=icon_key(m['icon'])) for m in MODS]
data = dict(mods=mods, items=items, manual=MANUAL, icons=icons)
json.dump(data, open(OUT + '/data.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('items', len(items), 'icons', len(icons), 'bytes', os.path.getsize(OUT + '/data.json'))
