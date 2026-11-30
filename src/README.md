# Sumber dashboard PPIC Control Board Folding

Folder ini hanya untuk Claude di chat baru (tidak ikut di-deploy Vercel, lihat .vercelignore).

Cara pakai di chat baru:
1. Salin ke workspace: `mkdir -p /home/claude/work/art /home/claude/work/pp1 && cp src/{template.html,extra.css,build.py,vercel_config.json} /home/claude/work/art/ && cp src/pp1/* /home/claude/work/pp1/`
2. Ubah template.html / extra.css, lalu `cd /home/claude/work/art && python3 build.py`
   - hasil: control-board.html (publish ke artifact slug e1462d46-db27-43f8-bec9-e8afaf229e18 sebagai index.html)
   - dan index.html viewer disalin ke repo ini bila repo di-clone di /home/claude/ppic-folding-viewer
3. Salin ulang template.html/extra.css ke src/, commit & push (Vercel deploy otomatis).
