"""Arma las versiones por rubro del regalo de Navidad a partir del CRM Clínica:
  /regalo-crm-belleza.html   (belleza y estética)
  /regalo-crm-negocios.html  (negocios de servicios en general: mudanzas, talleres...)
Toma el cuerpo de _fuente/estaticas/regalo-crm-clinica.cuerpo.html, le cambia los textos e imágenes
según el rubro y lo arma con el menú, estilos y pie de newsletter.html (igual que construir_regalo.py).
Uso (desde la raíz del repo):
  python3 _fuente/estaticas/construir_regalo.py          # primero la de clínicas
  python3 _fuente/estaticas/construir_regalos_rubros.py  # después belleza y negocios"""
import re, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
base = open(os.path.join(R, 'newsletter.html'), encoding='utf-8').read()
cuerpo_clinica = open(os.path.join(R, '_fuente/estaticas/regalo-crm-clinica.cuerpo.html'), encoding='utf-8').read()
IMG = 'https://yinetjimenez.com/img/regalo-crm/compartir-regalo.jpg'

RUBROS = {
  'belleza': {
    'crm': 'CRM Belleza',
    'tit': 'Tu regalo de Navidad: CRM Belleza | Yinet Jiménez',
    'des': 'Un regalo de Navidad de Scala Consultorías para sus clientes: el CRM Belleza en Google Sheets, listo para usar en tu estética o salón.',
    'ogd': 'Scala Consultorías te regala el CRM Belleza: agenda, clientes, cobros y reactivación en un solo lugar.',
    'h1': 'Tu estética,<br><span class="gt">en orden.</span>',
    'sub': 'CRM Belleza: agenda, clientes, cobros y reactivación en un solo lugar. <b class="sb">Gratis, en Google Sheets.</b>',
    'ficha': ('Ficha del cliente', 'Alergias, servicios y cobros.'),
    'org': 'Estética o salón',
  },
  'negocios': {
    'crm': 'CRM Negocios',
    'tit': 'Tu regalo de Navidad: CRM Negocios | Yinet Jiménez',
    'des': 'Un regalo de Navidad de Scala Consultorías para sus clientes: el CRM Negocios en Google Sheets, para mudanzas, talleres y cualquier negocio de servicios.',
    'ogd': 'Scala Consultorías te regala el CRM Negocios: agenda, clientes, cobros y reactivación en un solo lugar.',
    'h1': 'Tu negocio,<br><span class="gt">en orden.</span>',
    'sub': 'CRM Negocios: agenda, clientes, cobros y reactivación en un solo lugar. Para mudanzas, talleres y cualquier negocio de servicios. <b class="sb">Gratis, en Google Sheets.</b>',
    'ficha': ('Ficha del cliente', 'Avisos, servicios y cobros.'),
    'org': 'Nombre del negocio',
  },
}

def otras(actual):
  v = [('clinica', 'clínicas y consultorios'), ('belleza', 'belleza y estética'), ('negocios', 'negocios de servicios')]
  enl = ' · '.join(f'<a href="/regalo-crm-{k}">{t}</a>' for k, t in v if k != actual)
  return f'<small class="rg-otras">También para {enl}</small>'

def cuerpo_para(k, c):
  s = cuerpo_clinica
  cambios = [
    ('/* ===== Regalo de Navidad · CRM Clínica ===== */', f'/* ===== Regalo de Navidad · {c["crm"]} ===== */'),
    ('Tu clínica,<br><span class="gt">en orden.</span>', c['h1']),
    ('CRM Clínica: agenda, pacientes, cobros y reactivación en un solo lugar. <b class="sb">Gratis, en Google Sheets.</b>', c['sub']),
    ('<small>Sin costo · Sin instalar nada</small>', '<small>Sin costo · Sin instalar nada</small>' + otras(k)),
    ('data-i="4">Pacientes</button>', 'data-i="4">Clientes</button>'),
    ('Cada consulta y cada cobro.', 'Cada servicio y cada cobro.'),
    ('La ficha completa de cada paciente.', 'La ficha completa de cada cliente.'),
    ('/img/regalo-crm/crm-', f'/img/regalo-crm-{k}/crm-'),
    ('crm-pacientes.webp', 'crm-clientes.webp'),
    ('Hoja Pacientes del', 'Hoja Clientes del'),
    ('<h3>Ficha del paciente</h3><p>Alertas, visitas y cobros.</p>', f'<h3>{c["ficha"][0]}</h3><p>{c["ficha"][1]}</p>'),
    ('<p>Cobrado, pacientes y ticket promedio.</p>', '<p>Cobrado, clientes y ticket promedio.</p>'),
    ('<label class="q" for="rg-c">Clínica o consultorio</label><input class="fld" id="rg-c" name="clinica"',
     f'<label class="q" for="rg-c">{c["org"]}</label><input class="fld" id="rg-c" name="empresa"'),
    ("tipo:'regalo-crm'", f"tipo:'regalo-crm-{k}'"),
    ('CRM Clínica', c['crm']),
    ('.rg-acc small{font-size:14px;color:var(--gray)}', '.rg-acc small{font-size:14px;color:var(--gray)}\n.rg-otras a{color:var(--ink);text-decoration:underline;text-underline-offset:3px}'),
  ]
  for a, b in cambios:
    if a not in s: raise SystemExit(f'[{k}] no se encontró: {a[:60]}')
    s = s.replace(a, b)
  # tamaños reales de las capturas de este rubro
  try:
    from PIL import Image
    def medida(m):
      ruta = os.path.join(R, m.group(1).lstrip('/'))
      w, h = Image.open(ruta).size
      return f'<img src="{m.group(1)}" width="{w}" height="{h}"'
    s = re.sub(r'<img src="(/img/regalo-crm-' + k + r'/[^"]+)" width="\d+" height="\d+"', medida, s)
  except ImportError:
    pass
  for resto in ('acient', 'línica', 'onsulta'):
    if re.search(resto, re.sub(r'<small class="rg-otras">.*?</small>', '', s)): raise SystemExit(f'[{k}] quedó texto de clínica: {resto}')
  return s

def armar(k, c):
  url = f'https://yinetjimenez.com/regalo-crm-{k}'
  head = base[:base.find('<body')]
  head = re.sub(r'<title>.*?</title>', f'<title>{c["tit"]}</title>', head, flags=re.S)
  head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{c["des"]}">\n<meta name="robots" content="noindex,follow">', head)
  head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{url}">', head)
  head = re.sub(r'<meta property="og:title"[^>]*>', '<meta property="og:title" content="Tienes un regalo de Navidad">', head)
  head = re.sub(r'<meta property="og:description"[^>]*>', f'<meta property="og:description" content="{c["ogd"]}">', head)
  head = re.sub(r'<meta property="og:url"[^>]*>', f'<meta property="og:url" content="{url}">', head)
  head = re.sub(r'<meta (property|name)="(og:image[^"]*|twitter:image[^"]*)"[^>]*>\n?', '', head)
  head = head.replace('<meta name="twitter:card"', f'<meta property="og:image" content="{IMG}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="Caja de regalo de Navidad: Tienes un regalo">\n<meta name="twitter:image" content="{IMG}">\n<meta name="twitter:card"', 1)
  head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
  metas = re.findall(r'<meta (?:property|name)="(?:og:|twitter:|description|robots)[^>]*>|<link rel="canonical"[^>]*>|<title>.*?</title>', head)
  for m in metas: head = head.replace(m + '\n', '', 1).replace(m, '', 1)
  extra = [f'<meta property="og:image:secure_url" content="{IMG}">', '<meta property="og:image:type" content="image/jpeg">']
  head = head.replace('<meta name="viewport"', '\n'.join(metas + extra) + '\n<meta name="viewport"', 1)
  b = base.find('<body')
  fin_nav = base.find('</nav>', base.find('class="nav sn"')) + len('</nav>')
  apertura = base[b:fin_nav].replace(' aria-current="page"', '')
  pie = base[base.find('<!-- Pie -->'):]
  pie = pie.replace('<span aria-current="page">Newsletter</span>', '<span aria-current="page">Regalo de Navidad</span>')
  pie = re.sub(r'<script>\s*\(function\(\)\{ var f=document.getElementById\(\'solicitud-form\'\).*?</script>', '', pie, flags=re.S)
  out = head + apertura + '\n' + cuerpo_para(k, c) + '\n' + pie
  open(os.path.join(R, f'regalo-crm-{k}.html'), 'w', encoding='utf-8').write(out)
  print('ok', k, len(out))

for k, c in RUBROS.items():
  armar(k, c)
