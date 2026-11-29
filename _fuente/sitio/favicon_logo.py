#!/usr/bin/env python3
"""Favicon y logo «y.» en todas las páginas + logo en los datos estructurados.

Pedido de Yinet (28-nov-2026): favicon nuevo (ico, svg, 48, 192, apple-touch 180)
enlazado en el <head> de todas las páginas, y "logo" (512x512, fondo sólido) en la
Organization (Scala Consultorías) y en los negocios que dependen de ella.
Fuente de los íconos: _fuente/sitio/favicon/ (logo-yinet-jimenez.svg, favicon.svg).

Idempotente. Correr después de regenerar el sitio y de menu_fijo_pie.py:
    python3 _fuente/sitio/favicon_logo.py [raíz]
"""
import json, pathlib, re, sys

RAIZ = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2])
V = '3'
FAV = ('<link rel="icon" href="/favicon.ico?v=' + V + '" sizes="48x48">'
       '<link rel="icon" href="/favicon.svg?v=' + V + '" type="image/svg+xml">'
       '<link rel="icon" type="image/png" sizes="48x48" href="/img/favicon-48.png?v=' + V + '">'
       '<link rel="icon" type="image/png" sizes="192x192" href="/img/favicon-192.png?v=' + V + '">'
       '<link rel="apple-touch-icon" sizes="180x180" href="/img/favicon-180.png?v=' + V + '">')
SCALA = 'https://scalaconsultorias.com/#organizacion'
LOGO = {'@type': 'ImageObject', 'url': 'https://yinetjimenez.com/img/logo-yinet-jimenez.png', 'width': 512, 'height': 512}
# Organization propia del sitio (url = la portada): es la que Google usa para el logo en la Búsqueda.
MARCA = {'@type': 'Organization', '@id': 'https://yinetjimenez.com/#marca', 'name': 'Yinet Jiménez',
         'url': 'https://yinetjimenez.com/', 'logo': LOGO, 'founder': {'@id': 'https://yinetjimenez.com/#yinet'},
         'parentOrganization': {'@id': SCALA},
         'sameAs': ['https://www.instagram.com/yinetjimenezh/', 'https://www.linkedin.com/in/yinetjimenezconsultora/', 'https://www.youtube.com/@yinet.jimenez']}
PORTADA = [False]
QUITAR = re.compile(r'<link rel="(?:icon|shortcut icon|apple-touch-icon)"[^>]*>')
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)

def nodos(x):
    if isinstance(x, dict):
        yield x
        for v in x.values(): yield from nodos(v)
    elif isinstance(x, list):
        for v in x: yield from nodos(v)

def ld(m):
    try: data = json.loads(m.group(2))
    except ValueError: return m.group(0)
    cambio = False
    for n in nodos(data):
        es_org = n.get('@id') == SCALA and 'name' in n
        hija = isinstance(n.get('parentOrganization'), dict) and n['parentOrganization'].get('@id') == SCALA
        if (es_org or hija) and n.get('logo') != LOGO:
            n['logo'] = LOGO; cambio = True
    if PORTADA[0] and isinstance(data, dict) and isinstance(data.get('@graph'), list) \
            and not any(isinstance(x, dict) and x.get('@id') == MARCA['@id'] for x in data['@graph']):
        data['@graph'].append(dict(MARCA)); cambio = True; PORTADA[0] = False
    return m.group(1) + json.dumps(data, ensure_ascii=False) + m.group(3) if cambio else m.group(0)

n = 0
for p in sorted(RAIZ.glob('*.html')):
    h = p.read_text(encoding='utf-8')
    if '</head>' not in h: continue  # p. ej. archivo de verificación de Google
    nuevo = QUITAR.sub('', h)
    nuevo = nuevo.replace('</head>', FAV + '</head>', 1)
    PORTADA[0] = p.name == 'index.html'
    nuevo = LD.sub(ld, nuevo)
    PORTADA[0] = False
    if nuevo != h:
        p.write_text(nuevo, encoding='utf-8'); n += 1
print(f'favicon_logo: {n} páginas actualizadas')
