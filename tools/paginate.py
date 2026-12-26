"""Write skip pages for apps that load catalogs 40 titles at a time (NuvioTVOS).
Run after any catalog change: python3 tools/paginate.py"""
import glob, json, os, shutil
P = 40
for d in glob.glob('catalog/*/*/'):
    shutil.rmtree(d)
n = 0
for f in glob.glob('catalog/*/*.json'):
    metas = json.load(open(f))['metas']
    d = f[:-5]
    os.makedirs(d)
    for s in [*range(P, len(metas), P), len(metas)]:
        json.dump({'metas': metas[s:s + P]}, open(f'{d}/skip={s}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
        n += 1
print(n, 'pages')
