"""Construye una demo: _fuente/demos/<slug>/index.tpl.html -> demos/<slug>/index.html
Uso: python3 _fuente/demos/construir.py xival"""
import sys, pathlib, shutil
raiz = pathlib.Path(__file__).resolve().parents[2]
slug = sys.argv[1]
src = raiz / '_fuente/demos' / slug
dst = raiz / 'demos' / slug
dst.mkdir(parents=True, exist_ok=True)
logo = (raiz / '_fuente/demos/scala-logo.svg').read_text()
html = (src / 'index.tpl.html').read_text().replace('{{LOGO_SVG}}', logo)
assert '{{' not in html, 'quedó un marcador sin reemplazar'
assert 'noindex' in html, 'la demo debe llevar noindex'
(dst / 'index.html').write_text(html)
if (src / 'data.js').exists():
    shutil.copy(src / 'data.js', dst / 'data.js')
print('listo:', dst / 'index.html')
