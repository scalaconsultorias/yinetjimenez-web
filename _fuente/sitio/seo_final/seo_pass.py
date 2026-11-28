# Paso SEO final sobre cada página publicada: títulos cortos, Open Graph, datos estructurados (JSON-LD).
import re, json, html as H
BASE = 'https://yinetjimenez.com'
PERSONA = BASE + '/#yinet'; WEB = BASE + '/#web'; SCALA = 'https://scalaconsultorias.com/#organizacion'
SAMEAS = ['https://www.instagram.com/yinetjimenezh/', 'https://www.linkedin.com/in/yinetjimenezconsultora/', 'https://www.youtube.com/@yinet.jimenez']
PAISES = ['México', 'Estados Unidos', 'Canadá', 'España', 'Uruguay', 'Cuba']
MESES = {m: i + 1 for i, m in enumerate('enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split())}
TITULOS = {
  'index': 'Yinet Jiménez | Consultora de ventas, growth marketing e IA para empresas',
  'campana-anuncios-meta-floreria': 'Campaña de Meta Ads con 51x de retorno en 5 días: caso real | Yinet Jiménez',
  'caso-medica-impaciente': 'Médica con 200 mil seguidores dejó Instagram: qué significa para tu negocio',
  'como-vender-servicios-urgencias': 'Cómo vender servicios de urgencia 24/7 sin perder tiempo ni dinero',
  'landing-web-bilingue-en-eeuu': 'Landing page bilingüe para negocios latinos en EE. UU. | Yinet Jiménez',
  'marketing-de-atraccion-b2b': 'Marketing de atracción B2B: clientes recurrentes y predecibles',
  'como-retener-clientes': 'Cómo retener clientes: una estrategia simple para vender más | Yinet Jiménez',
  '5-preguntas-clave-nuevos-clientes': '5 preguntas clave para conseguir clientes cada mes (+ plantilla)',
  'quien-es-yinet-jimenez': '¿Quién es Yinet Jiménez? Publicidad integral y administración de empresas',
}
DESCS = {
  'index': 'Yinet Jiménez, consultora de growth marketing y administración de empresas y CEO de Scala Consultorías. Ordeno tu negocio para que venda. Solicita tu diagnóstico.',
  'eventia': 'Tablero de muestra de Eventia: así se ve un panel de control con ventas, gastos y flujo de caja hecho a medida con IA.',
}
NOINDEX_EXTRA = {'eventia'}  # tablero de muestra con datos ficticios

def _fecha(txt):
    m = re.search(r'(\d{1,2}) de ([a-záéíóú]+) de (\d{4})', txt or '')
    return f'{m.group(3)}-{MESES.get(m.group(2), 1):02d}-{int(m.group(1)):02d}' if m else None

def _ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

def aplicar(h, slug, canon, noindex):
    if slug in TITULOS: h = re.sub(r'<title>.*?</title>', '<title>' + H.escape(TITULOS[slug], quote=False) + '</title>', h, count=1, flags=re.S)
    if slug in DESCS:
        if re.search(r'<meta name="description"', h): h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{H.escape(DESCS[slug])}">', h, count=1)
        else: h = h.replace('</head>', f'<meta name="description" content="{H.escape(DESCS[slug])}"></head>', 1)
    if slug in NOINDEX_EXTRA and 'name="robots"' not in h:
        h = h.replace('</head>', '<meta name="robots" content="noindex,follow"></head>', 1)
    t = H.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1).strip())
    dm = re.search(r'<meta name="description" content="([^"]*)"', h); d = H.unescape(dm.group(1)) if dm else ''
    crumbs = []
    cm = re.search(r'<nav class="crumbs[^"]*"[^>]*>(.*?)</nav>', h, re.S)
    if cm:
        for a in re.finditer(r'<li>(?:<a href="([^"]*)">(.*?)</a>|<span[^>]*>(.*?)</span>)</li>', cm.group(1)):
            crumbs.append((a.group(1), H.unescape(re.sub('<[^>]+>', '', a.group(2) or a.group(3)))))
    es_art = len(crumbs) == 3 and crumbs[1][0] == '/blog'
    es_srv = len(crumbs) == 3 and crumbs[1][0] == '/servicios' and slug != 'planes'
    imgs = re.findall(r'<img[^>]*src="(/img/[^"]+)"', h)
    img = BASE + (imgs[0] if (es_art and imgs) else '/img/yinet-retrato.jpg')
    # Open Graph y tarjeta para redes
    if 'property="og:title"' not in h:
        og = ''.join([f'<meta property="og:type" content="{"article" if es_art else "website"}">',
            f'<meta property="og:site_name" content="Yinet Jiménez">', '<meta property="og:locale" content="es_MX">',
            f'<meta property="og:title" content="{H.escape(t)}">', f'<meta property="og:description" content="{H.escape(d)}">',
            f'<meta property="og:url" content="{canon}">', f'<meta property="og:image" content="{img}">',
            '<meta name="twitter:card" content="summary_large_image">'])
        h = h.replace('</head>', og + '</head>', 1)
    if noindex or slug in NOINDEX_EXTRA or slug == '404' or 'application/ld+json' in h:
        return h
    grafo = []
    if slug == 'index':
        grafo += [
          {'@type': 'WebSite', '@id': WEB, 'url': BASE + '/', 'name': 'Yinet Jiménez', 'inLanguage': 'es', 'publisher': {'@id': PERSONA}},
          {'@type': 'Person', '@id': PERSONA, 'name': 'Yinet Jiménez', 'url': BASE + '/quien-es-yinet-jimenez', 'image': BASE + '/img/yinet-retrato.jpg',
           'jobTitle': 'Consultora de growth marketing y administración de empresas', 'worksFor': {'@id': SCALA}, 'sameAs': SAMEAS},
          {'@type': 'Organization', '@id': SCALA, 'name': 'Scala Consultorías', 'url': 'https://scalaconsultorias.com/', 'founder': {'@id': PERSONA}, 'areaServed': PAISES},
        ]
    if es_srv:
        grafo.append({'@type': 'Service', 'name': crumbs[2][1], 'description': d, 'url': canon, 'serviceType': crumbs[2][1],
                      'provider': {'@type': 'Person', '@id': PERSONA, 'name': 'Yinet Jiménez', 'url': BASE + '/quien-es-yinet-jimenez'},
                      'areaServed': [{'@type': 'Country', 'name': p} for p in PAISES]})
    if slug.startswith('marketing-digital-') and crumbs:
        ciudad = crumbs[-1][1].replace('Marketing digital en ', '')
        grafo.append({'@type': 'ProfessionalService', 'name': 'Yinet Jiménez · Consultora en ventas y marketing', 'description': d, 'url': canon,
                      'image': BASE + '/img/yinet-retrato.jpg', 'founder': {'@id': PERSONA}, 'parentOrganization': {'@id': SCALA},
                      'areaServed': {'@type': 'Place', 'name': ciudad + (', México' if 'Bajío' not in ciudad else '')},
                      'serviceType': ['Marketing digital', 'Google Ads', 'Meta Ads', 'Consultoría de ventas', 'Páginas web', 'IA aplicada a negocios']})
    if es_art:
        meta = re.search(r'class="meta[^"]*"[^>]*>(.*?)</div>', h, re.S)
        f = _fecha(re.sub('<[^>]+>', ' ', meta.group(1)) if meta else '')
        art = {'@type': 'BlogPosting', 'headline': crumbs[2][1][:110], 'description': d, 'url': canon, 'mainEntityOfPage': canon, 'image': [img], 'inLanguage': 'es',
               'author': {'@type': 'Person', '@id': PERSONA, 'name': 'Yinet Jiménez', 'url': BASE + '/quien-es-yinet-jimenez'},
               'publisher': {'@type': 'Person', '@id': PERSONA, 'name': 'Yinet Jiménez'}}
        if f: art['datePublished'] = f; art['dateModified'] = f
        grafo.append(art)
    if crumbs:
        grafo.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, **({'item': BASE + (u if u != '/' else '/')} if u else {})} for i, (u, n) in enumerate(crumbs)]})
    if grafo:
        h = h.replace('</head>', _ld({'@context': 'https://schema.org', '@graph': grafo}) + '</head>', 1)
    return h
