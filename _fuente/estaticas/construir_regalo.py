"""Arma /regalo-crm-clinica.html con el menú, estilos y pie de la web (tomados de newsletter.html)
y el cuerpo de _fuente/estaticas/regalo-crm-clinica.cuerpo.html.
Uso (desde la raíz del repo): python3 _fuente/estaticas/construir_regalo.py"""
import re, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
base = open(os.path.join(R, 'newsletter.html'), encoding='utf-8').read()
cuerpo = open(os.path.join(R, '_fuente/estaticas/regalo-crm-clinica.cuerpo.html'), encoding='utf-8').read()

TIT = 'Tu regalo de Navidad: CRM Clínica | Yinet Jiménez'
DES = 'Un regalo de Navidad de Scala Consultorías para sus clientes: el CRM Clínica en Google Sheets, listo para usar.'
URL = 'https://yinetjimenez.com/regalo-crm-clinica'

head = base[:base.find('<body')]
head = re.sub(r'<title>.*?</title>', f'<title>{TIT}</title>', head, flags=re.S)
head = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{DES}">\n<meta name="robots" content="noindex,follow">', head)
head = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{URL}">', head)
head = re.sub(r'<meta property="og:title"[^>]*>', '<meta property="og:title" content="Tienes un regalo de Navidad">', head)
head = re.sub(r'<meta property="og:description"[^>]*>', '<meta property="og:description" content="Scala Consultorías te regala el CRM Clínica: agenda, pacientes, cobros y reactivación en un solo lugar.">', head)
head = re.sub(r'<meta property="og:url"[^>]*>', f'<meta property="og:url" content="{URL}">', head)
head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)

b = base.find('<body')
fin_nav = base.find('</nav>', base.find('class="nav sn"')) + len('</nav>')
apertura = base[b:fin_nav].replace(' aria-current="page"', '')
pie = base[base.find('<!-- Pie -->'):]
pie = pie.replace('<span aria-current="page">Newsletter</span>', '<span aria-current="page">Regalo de Navidad</span>')
pie = re.sub(r'<script>\s*\(function\(\)\{ var f=document.getElementById\(\'solicitud-form\'\).*?</script>', '', pie, flags=re.S)

out = head + apertura + '\n' + cuerpo + '\n' + pie
open(os.path.join(R, 'regalo-crm-clinica.html'), 'w', encoding='utf-8').write(out)
print('ok', len(out))
