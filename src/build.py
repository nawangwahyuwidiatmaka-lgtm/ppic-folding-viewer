import json
t=open('template.html').read(); c=open('extra.css').read()
pp1=open('/home/claude/work/pp1/style.css').read()
base=t.replace('/*__PP1CSS__*/',pp1).replace('/*__EXTRACSS__*/',c).replace('__LOGO__',open('/home/claude/work/pp1/logo.txt').read())
open('control-board.html','w').write(base)
import os as _os
if _os.path.exists('snapshot2.json'):  # snapshot uji opsional (tidak disimpan di repo)
    s=json.load(open('snapshot2.json'))
    for i,l in enumerate(s['logs']): l['row']=600-i
    s['ruleReqs']=[]
    s['masterMap']=None
    snap=json.dumps(s); i=base.index('<script>',base.index('</style>'))
    for role in ['viewer','editor','owner']:
        open(f'test_{role}.html','w').write(base[:i]+f'<script>window.__TEST_SNAPSHOT={snap};window.__TEST_ROLE="{role}";</script>\n'+base[i:])
print(len(base)//1024,'KB')

# ---- situs viewer (Vercel) ----
import os, json as _j
os.makedirs('vercel',exist_ok=True)
cfg=_j.load(open('vercel_config.json')) if os.path.exists('vercel_config.json') else {"feed_url":""}
vb=base.replace('<script>','<script>window.FEED_URL='+_j.dumps(cfg['feed_url'])+';</script>\n<script>',1)
vb=vb.replace('<title>','<meta name="robots" content="noindex,nofollow">\n<title>',1)
open('vercel/index.html','w').write(vb)
open('vercel/vercel.json','w').write(_j.dumps({"cleanUrls":True,"headers":[{"source":"/(.*)","headers":[{"key":"X-Robots-Tag","value":"noindex"},{"key":"Cache-Control","value":"public, max-age=0, must-revalidate"}]}]},indent=2))
print('vercel', len(vb)//1024,'KB')

# ---- salin ke repo viewer (GitHub → Vercel) bila ada ----
if os.path.isdir('/home/claude/ppic-folding-viewer/.git'):
    import shutil; shutil.copy('vercel/index.html','/home/claude/ppic-folding-viewer/index.html'); shutil.copy('vercel/vercel.json','/home/claude/ppic-folding-viewer/vercel.json'); print('repo viewer diperbarui (belum di-push)')
