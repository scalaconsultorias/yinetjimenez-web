# Mapa del sitio para visitantes (mapa-del-sitio.html). Corre al final, después de quien.py.
import html as _h
def _info(slug):
    t = open(OUT + slug + '.html').read()
    ti = re.search(r'<title>(.*?)</title>', t, re.S).group(1)
    ti = _h.unescape(ti.split(' | ')[0]).strip()
    de = re.search(r'<meta name="description" content="([^"]*)"', t)
    return ti, _h.unescape(de.group(1)) if de else ''
_GR = [
    ('Empieza aquí', [('index', 'Inicio'), ('quien-es-yinet-jimenez', '¿Quién es Yinet Jiménez?'), ('servicios', 'Servicios'), ('planes', 'Planes'), ('contacto', 'Contacto')]),
    ('Servicios', [(p['slug'], p['menu']) for p in PAGINAS] + [('eventia', 'Tablero Eventia de muestra')]),
    ('Ciudades del Bajío', [('marketing-digital-bajio', 'Marketing digital en el Bajío')] + [('marketing-digital-' + c['slug'], 'Marketing digital en ' + c['nom']) for c in CIUDADES_BAJIO]),
    ('Blog y recursos', [('blog', 'Blog'), ('newsletter', 'Newsletter'), ('comunidad', 'Comunidad de ventas por WhatsApp')] + [(a['slug'], a['TITULO']) for a in LISTA['arts']]),
    ('Legal', [(a['slug'], a['TITULO']) for a in LISTA['legs']]),
]
_ms = ''
for g_t, items in _GR:
    li = ''
    for slug, nombre in items:
        if not os.path.exists(OUT + slug + '.html'): continue
        _, de = _info(slug)
        de = de if len(de) < 150 else de[:de.rfind(' ', 0, 140)].rstrip('.,;:') + '…'
        li += f'<li><a href="{slug}.html"><b>{nombre}</b><span>{de}</span></a></li>'
    _ms += f'<section class="blk ms-g" style="padding-top:8px"><div class="blk-w"><h2>{g_t}</h2><ul class="ms">{li}</ul></div></section>'
_css = '<style>.ms-g.blk{padding-bottom:24px}.ms-g h2{font:600 clamp(24px,3vw,32px)/1.15 "Inter Tight",sans-serif;letter-spacing:-.02em;margin:0 0 18px;color:var(--dark,#14110F)}.ms{list-style:none;margin:0 0 24px;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:12px}.ms a{display:block;height:100%;box-sizing:border-box;padding:18px 20px;border:1px solid var(--line,#EED9CC);border-radius:16px;background:#fff;color:inherit;text-decoration:none;transition:border-color .2s,transform .2s}.ms a:hover{border-color:var(--acc2,#B5532B);transform:translateY(-2px)}.ms b{display:block;font:600 17px/1.3 "Inter Tight",sans-serif;color:var(--dark,#14110F);margin-bottom:6px;text-wrap:balance}.ms span{display:block;font:14px/1.5 Inter,sans-serif;color:var(--muted,#5E4A40);text-wrap:pretty}</style>'
_cu = top('Mapa del sitio', 'Todo lo que hay', 'en esta web.', 'Servicios, artículos, recursos y páginas legales, en un solo lugar.') + _ms
_t = pagina2('mapa-del-sitio', 'Mapa del sitio | Yinet Jiménez', 'Todas las páginas de yinetjimenez.com: servicios, blog, recursos y páginas legales.', _cu)
_t = _t.replace('</head>', _css + '</head>', 1) if '</head>' in _t else _t.replace('</style>', '</style>' + _css, 1)
i = _t.index('</nav>', _t.index('<nav class="nav sn"')) + 6
_t = _t[:i] + _miga([INI, (None, 'Mapa del sitio')]) + _t[i:]
_t = _t.replace('</head>', CRUMB_CSS + '</head>', 1) if '</head>' in _t else _t.replace('</style>', '</style>' + CRUMB_CSS, 1)
open(OUT + 'mapa-del-sitio.html', 'w').write(_t)
print('mapa del sitio ok')
