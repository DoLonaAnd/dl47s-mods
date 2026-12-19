import sys, zipfile, os, json
# usage: pack12.py <outdir> <jarpath> <mcmod-source-json-or-jar> [manifest extra lines...]
out, jar, info = sys.argv[1], sys.argv[2], sys.argv[3]
extra = sys.argv[4:]
os.chdir(out)
if info.endswith('.jar'): txt = zipfile.ZipFile(info).read('mcmod.info').decode('utf-8')
else: txt = open(info, encoding='utf-8').read()
import re
txt = re.sub(r'"mcversion":\s*"[^"]*"', '"mcversion": "1.12.2"', txt)
open('mcmod.info', 'w', encoding='utf-8').write(txt)
ver = re.search(r'"version":\s*"([^"]*)"', txt).group(1)
os.makedirs('META-INF', exist_ok=True)
open('META-INF/MANIFEST.MF', 'w').write('Manifest-Version: 1.0\nImplementation-Version: %s\n%s\n' % (ver, ''.join(l + '\n' for l in extra)))
os.makedirs(os.path.dirname(jar), exist_ok=True)
z = zipfile.ZipFile(jar, 'w', zipfile.ZIP_DEFLATED)
z.write('META-INF/MANIFEST.MF')
for r, _, fs in os.walk('.'):
    for f in fs:
        p = os.path.join(r, f)[2:]
        if p != 'META-INF/MANIFEST.MF' and p != 'pack.mcmeta': z.write(p, p)
        m = re.match(r'(assets/[^/]+/lang/)([a-z]{2})_([a-z]{2})\.lang$', p)
        if m: z.write(p, '%s%s_%s.lang' % (m.group(1), m.group(2), m.group(3).upper()))
if any(n.startswith('assets/') for n in z.namelist()):
    z.writestr('pack.mcmeta', '{\n "pack": {\n  "description": "mod resources",\n  "pack_format": 3\n }\n}\n')
z.close()
print(jar, len(zipfile.ZipFile(jar).namelist()), 'entries, version', ver)
