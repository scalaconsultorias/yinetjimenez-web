# Listado: cada dirección de yinetjimenez.com y su página nueva
V = 'https://yinetjimenez.com'
A = {a['slug']: a for a in LISTA['arts']}
FILAS = [
 ('Páginas principales', [
  ('/', 'index.html', 'Inicio', 'Portada nueva estilo Apple. Suma "Sin ventas no hay negocio", tu presentación y los servicios.'),
  ('/servicios/', 'servicios.html', 'Servicios', 'Publicidad digital, consultoría (los 4 problemas que resuelves) y entrenamientos. Enlaza a cada servicio.'),
  ('/experto-google-ads/', 'experta-google-ads.html', 'Experta en Google Ads', 'Con las 10 preguntas frecuentes de la página vieja.'),
  ('/experto-meta-ads/', 'experta-meta-ads.html', 'Experta en Meta Ads', 'Con las 10 preguntas frecuentes de la página vieja.'),
  ('/marketing-medico/', 'marketing-medico.html', 'Marketing médico', 'Con las 10 preguntas frecuentes de la página vieja.'),
  ('/publicidad-para-tiendas-online/', 'gestion-ecommerce.html', 'Gestión de e-commerce', 'Con las 10 preguntas frecuentes y los 3 canales (Meta, Google y TikTok).'),
  ('/precios/', 'planes.html', 'Planes', 'Planes Pymes, Business y Pro, auditoría y entrenamientos con todo lo que incluyen, sin precios.'),
  ('/contacto/', 'contacto.html', 'Contacto', 'Abre el formulario de solicitud. Sin WhatsApp.'),
 ]),
 ('Blog y comunidad', [
  ('/blog-marketing-para-ventas/', 'blog.html', 'Blog', 'Los 11 artículos, filtro por tema y la guía Plan de ventas Q4.'),
  ('/category/analisis-de-casos/', 'blog.html?cat=analisis-de-casos', 'Blog · Análisis de casos', 'El blog con el filtro ya puesto.'),
  ('/category/google-ads/', 'blog.html?cat=google-ads', 'Blog · Google Ads', 'El blog con el filtro ya puesto.'),
  ('/category/meta-ads/', 'blog.html?cat=meta-ads', 'Blog · Meta Ads', 'El blog con el filtro ya puesto.'),
  ('/category/estrategias/', 'blog.html?cat=estrategias', 'Blog · Estrategias', 'El blog con el filtro ya puesto.'),
  ('/category/marketing-b2b/', 'blog.html?cat=marketing-b2b', 'Blog · Marketing B2B', 'El blog con el filtro ya puesto.'),
  ('/newsletter/', 'newsletter.html', 'Newsletter Más Estrategia', 'Formulario, qué vas a recibir y las 10 ediciones enviadas.'),
  ('/ventas-por-whatsapp-para-negocios/', 'comunidad.html', 'Comunidad de ventas por WhatsApp', 'Mantiene el botón al grupo privado de WhatsApp.'),
 ]),
 ('Artículos', [(a['VIEJA'], a['slug'] + '.html', a['TITULO'], 'Texto completo, ordenado y con cifras destacadas.') for a in LISTA['arts'] if a.get('VIEJA')]),
 ('Páginas de agradecimiento', [
  ('/gracias-form/', 'gracias.html', 'Gracias (formulario)', 'Mensaje de gracias y 3 casos para leer mientras.'),
  ('/newsletter-gracias/', 'newsletter-gracias.html', 'Gracias (newsletter)', 'Aviso de que el primer correo va en camino.'),
 ]),
 ('Legales', [(a['VIEJA'], a['slug'] + '.html', a['TITULO'], 'Texto completo. Corregí el correo (decía escalaconsultorias.com).') for a in LISTA['legs']]),
 ('Sin página nueva', [
  ('/masterclass/', None, 'Masterclass', 'Hoy da error en tu web (el menú "Programas" apunta ahí). No tiene contenido para pasar.'),
  ('/styles/', None, 'Página de estilos de Divi', 'Es una página interna de pruebas de diseño, en inglés. Conviene borrarla.'),
 ]),
]
NUEVAS = [('agencia-de-marketing.html', 'Agencia de marketing'), ('consultoria-de-ventas.html', 'Consultoría de ventas'), ('consultora-ia-empresas.html', 'IA y administración de empresas'), ('paginas-web.html', 'Páginas web'), ('posicionamiento-seo.html', 'Posicionamiento SEO'), ('eventia.html', 'Tablero Eventia de muestra')]

total = sum(len(f) for _, f in FILAS)
con = sum(1 for _, f in FILAS for r in f if r[1])
html_g = ''
md_t = f'# Listado de páginas: web actual → web nueva\n\nRevisado el 27 de noviembre de 2026 con el mapa del sitio (sitemap) de yinetjimenez.com. {total} direcciones en total: {con} ya tienen su página nueva y 2 no la necesitan.\n\n'
for grupo, filas in FILAS:
    html_g += f'<h2 class="map-h rv">{grupo}</h2><div class="map-g">'
    md_t += f'## {grupo}\n\n| Dirección actual | Página nueva | Qué tiene |\n|---|---|---|\n'
    for vieja, nueva, tit, nota in filas:
        if nueva:
            html_g += f'<a class="mp" href="{nueva}"><span class="old">{vieja}</span><span class="ar">→</span><span><b>{tit}</b><span class="n">{nota}</span></span></a>'
            md_t += f'| {V}{vieja} | {nueva} ({tit}) | {nota} |\n'
        else:
            html_g += f'<div class="mp no"><span class="old">{vieja}</span><span class="ar">·</span><span><b>{tit}</b><span class="n">{nota}</span></span></div>'
            md_t += f'| {V}{vieja} | Sin página | {nota} |\n'
    html_g += '</div>'
    md_t += '\n'
html_g += '<h2 class="map-h rv">Páginas nuevas que no existían</h2><div class="map-g">' + ''.join(f'<a class="mp" href="{h}"><span class="old">nueva</span><span class="ar">→</span><span><b>{t}</b><span class="n">{"Copia con datos ficticios para mostrar el trabajo." if h == "eventia.html" else "Para tus anuncios de Google."}</span></span></a>' for h, t in NUEVAS) + '</div>'
md_t += '## Páginas nuevas que no existían\n\n' + ''.join(f'- {h} ({t})\n' for h, t in NUEVAS)
md_t += '\n## Qué no se pudo pasar\n\n- Las imágenes dentro de los artículos (gráficos de Google Trends, capturas de campañas y de la landing bilingüe). Las cifras de esas imágenes quedaron escritas como recuadros.\n- Los testimonios de /servicios/ y los casos de Dream Smile e Ivonelia Moncada: en tu web son imágenes o no tienen cifras.\n- La guía "Plan de ventas Q4": el botón de tu web apunta a una página que no existe.\n'

mp = top('Mapa del sitio', 'Cada página de tu web,', 'con su versión nueva.', f'{total} direcciones de yinetjimenez.com, sacadas de su mapa del sitio. {con} ya tienen página nueva. Toca cualquiera para verla.')
mp += f'<section class="blk" style="padding-top:8px"><div class="blk-w">{html_g}</div></section>'
open(OUT + 'mapa.html', 'w').write(pagina2('mapa', 'Mapa del sitio nuevo | Yinet Jiménez', 'Cada página de yinetjimenez.com y su página nueva.', mp))
open(B + 'sitio/listado-paginas.md', 'w').write(md_t)

# detalles finales
p = OUT + 'aviso-legal.html'
_x = open(p).read(); open(p, 'w').write(_x.replace('<h2>3. Condiciones de uso</h2>', '<h2 id="condiciones">3. Condiciones de uso</h2>'))
# portada = index.html, con el menú del sitio
t = arreglar_pie(open(B + 'envivo/yinet-inicio-en-vivo.html').read())
t = re.sub(r'<nav class="nav" aria-label="Principal">.*?</nav>', lambda m: nav_sitio('index'), t, count=1, flags=re.S)
t = t.replace('</style>', MENU_CSS + '</style>', 1)
t = '<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n</head>\n<body style="margin:0;background:#fff">\n' + t + '\n' + MENU_JS + '\n</body>\n</html>\n'
open(OUT + 'index.html', 'w').write(t)
if os.path.exists(OUT + 'inicio.html'): os.remove(OUT + 'inicio.html')
print('mapa ok', total, con)

# ---------- migas de pan en todas las páginas ----------
CRUMB_CSS = '<style id="crumb-css">.crumbs{position:absolute;top:64px;left:0;right:0;z-index:4;max-width:1200px;margin:0 auto;padding:0 32px;pointer-events:none;text-align:left}.crumbs~.hero-g,.crumbs~div>.hero-t{padding-top:30px}.crumbs ol{pointer-events:auto;list-style:none;margin:0;padding:6px 14px;display:inline-flex;flex-wrap:wrap;align-items:center;gap:4px 8px;background:rgba(255,255,255,.88);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border:1px solid rgba(0,0,0,.06);border-radius:999px;font:500 13px/1.3 "Inter",system-ui,sans-serif;color:#6E6E73;max-width:100%}.crumbs li{display:inline-flex;align-items:center;gap:8px;min-width:0}.crumbs li+li::before{content:"›";color:#B5532B}.crumbs a{color:#1D1D1F;text-decoration:none}.crumbs a:hover{color:#B5532B;text-decoration:underline}.crumbs [aria-current]{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:60vw}.crumbs.st{position:static;padding:12px 18px;max-width:1240px}@media (max-width:734px){.crumbs{top:58px;padding:0 18px}.crumbs ol{font-size:12px;padding:5px 12px}.crumbs [aria-current]{max-width:46vw}.crumbs~.hero-g,.crumbs~div>.hero-t{padding-top:44px}}.crumbs.pie{position:static;pointer-events:auto;max-width:1200px;margin:0 auto;padding:22px 32px 4px}.crumbs.pie ol{background:none;border:0;padding:0;-webkit-backdrop-filter:none;backdrop-filter:none;border-radius:0;font:400 11.5px/1.4 "Inter",system-ui,sans-serif;color:#9a918a;gap:2px 6px}.crumbs.pie li{gap:6px}.crumbs.pie li+li::before{color:#c9bfb7}.crumbs.pie a{color:#8a817a}@media (max-width:734px){.crumbs.pie{padding:18px 18px 2px}.crumbs.pie ol{font-size:11px;padding:0}}</style>'
def _miga(items, st=False):
    li = ''.join(f'<li><a href="{h}">{t}</a></li>' if h else f'<li><span aria-current="page">{t}</span></li>' for h, t in items)
    c = ' pie' if st == 'pie' else (' st' if st else '')
    js = PIE_JS if st == 'pie' else ''
    return f'<nav class="crumbs{c}" aria-label="Migas de pan"><ol>{li}</ol>{js}</nav>'
# Migas del pie pegadas al último bloque: sin hueco en blanco ni franja de otro color antes del pie oscuro.
# Recorta el relleno inferior del bloque anterior y pinta la franja de las migas con el mismo fondo.
PIE_JS = ('<script>(function(){var n=document.currentScript.parentNode,e=n.previousElementSibling,s;'
  'while(e&&(/^(SCRIPT|STYLE|LINK)$/.test(e.tagName)||(s=getComputedStyle(e)).display=="none"||s.position=="fixed"))e=e.previousElementSibling;'
  'if(!e)return;s=getComputedStyle(e);var b=s.backgroundColor,t=/rgba\\(0, 0, 0, 0\\)|transparent|rgb\\(255, 255, 255\\)/.test(b);'
  'e.style.paddingBottom=Math.min(parseFloat(s.paddingBottom)||0,t?8:56)+"px";e.style.marginBottom="0";'
  'if(!t){n.style.background=b;n.style.boxShadow="0 0 0 100vmax "+b;n.style.clipPath="inset(0 -100vmax)"}})()</script>')
INI = ('index.html', 'Inicio'); SRV = ('servicios.html', 'Servicios'); BLOG = ('blog.html', 'Blog')
MIGAS = {p['slug']: [INI, SRV, (None, p['menu'])] for p in PAGINAS}
for a in LISTA['arts']: MIGAS[a['slug']] = [INI, BLOG, (None, a['TITULO'])]
for a in LISTA['legs']: MIGAS[a['slug']] = [INI, (None, a['TITULO'])]
MIGAS.update({'servicios': [INI, (None, 'Servicios')], 'planes': [INI, SRV, (None, 'Planes')], 'contacto': [INI, (None, 'Contacto')],
    'blog': [INI, (None, 'Blog')], 'newsletter': [INI, (None, 'Newsletter')], 'newsletter-gracias': [INI, ('newsletter.html', 'Newsletter'), (None, 'Gracias')],
    'gracias': [INI, (None, 'Gracias')], 'comunidad': [INI, (None, 'Comunidad de ventas por WhatsApp')], 'mapa': [INI, (None, 'Mapa del sitio')],
    'eventia': [INI, SRV, ('consultora-ia-empresas.html', 'IA y administración'), (None, 'Tablero Eventia de muestra')]})
MIGAS['marketing-digital-bajio'] = [INI, (None, 'Marketing digital en el Bajío')]
for c in CIUDADES_BAJIO: MIGAS['marketing-digital-' + c['slug']] = [INI, ('marketing-digital-bajio.html', 'Bajío'), (None, 'Marketing digital en ' + c['nom'])]
MIGAS['portafolio'] = [INI, (None, 'Portafolio')]
for p in PORTAFOLIO: MIGAS['portafolio-' + p['slug']] = [INI, ('portafolio.html', 'Portafolio'), (None, _pf_titulo(p))]
n_m = 0
for slug, items in MIGAS.items():
    f = OUT + slug + '.html'
    if not os.path.exists(f): continue
    t = open(f).read()
    t = re.sub(r'<style id="crumb-css">.*?</style>', '', t, flags=re.S); t = re.sub(r'<nav class="crumbs[^"]*".*?</nav>', '', t, flags=re.S)
    if '<footer' in t:
        i = t.rindex('<footer')  # el pie del sitio es el último <footer> (los testimonios usan <footer> dentro de <figure>)
        t = t[:i] + _miga(items, 'pie') + t[i:]
    elif '<nav class="nav sn"' in t:
        i = t.index('</nav>', t.index('<nav class="nav sn"')) + 6
        t = t[:i] + _miga(items) + t[i:]
    else:
        i = t.index('</style>') + 8
        t = t[:i] + '\n' + _miga(items, True) + t[i:]
    t = t.replace('</head>', CRUMB_CSS + '</head>', 1) if '</head>' in t else t.replace('</style>', '</style>' + CRUMB_CSS, 1)
    open(f, 'w').write(t); n_m += 1
print('migas', n_m)
