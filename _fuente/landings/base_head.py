import re, json, os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from contenido import PAGINAS, IC, CIUDADES
B = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
OUT = B + 'landings/out/'
os.makedirs(OUT + 'img', exist_ok=True)
os.system(f'cp -n {B}envivo/img/*.jpg {OUT}img/')
live = open(B + 'envivo/yinet-inicio-en-vivo.html').read()
inicio = open(B + 'canvas/project/Inicio.dc.html').read()
mapa = json.load(open(B + 'landings/mapa.json'))

head = live[live.index('<link rel="preconnect"'):live.index('</style>')]
EXTRA = '''
/* páginas por palabra clave */
.ap .loc{display:inline-flex;align-items:center;gap:8px;font-family:"JetBrains Mono",ui-monospace,monospace;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--gray);border:1px solid var(--rule);border-radius:999px;padding:7px 14px;background:#fff;margin:0 0 26px}
.ap .loc svg{width:14px;height:14px;color:var(--acc2)}
.ap .hero1 h1{font-size:clamp(44px,5vw,76px)}
.pz{display:flex;justify-content:center;gap:16px;flex-wrap:wrap;margin:56px auto 0;width:min(1060px,100%)}
.pz>div{flex:1 1 260px;max-width:340px;background:#fff;border:1px solid var(--rule);border-radius:26px;padding:28px 24px;text-align:left;animation:heavy linear both;animation-timeline:view();animation-range:entry 0% cover 30%}
.pz svg{width:26px;height:26px;color:var(--acc2)}
.pz b{display:block;font-family:"Inter Tight",sans-serif;font-size:clamp(38px,4.4vw,54px);font-weight:600;letter-spacing:-0.045em;line-height:1;margin:18px 0 10px;color:var(--ink)}
.pz span{font-size:15px;line-height:1.45;color:var(--muted)}
.faq{width:min(860px,100%);margin:48px auto 0;text-align:left;border-top:1px solid var(--rule)}
.faq details{border-bottom:1px solid var(--rule)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:20px;padding:24px 4px;font-family:"Inter Tight",sans-serif;font-weight:600;font-size:clamp(19px,2vw,23px);letter-spacing:-0.02em;color:var(--ink)}
.faq summary::-webkit-details-marker{display:none}
.faq summary i{flex:none;width:34px;height:34px;border-radius:50%;background:var(--soft);display:flex;align-items:center;justify-content:center;font-style:normal;color:var(--acc2);font-size:22px;transition:rotate .35s}
.faq details[open] summary i{rotate:45deg}
.faq details p{padding:0 4px 26px;color:var(--muted);font-size:17px;max-width:68ch}

.foot a{text-decoration:none}
.foot ul a:hover{color:#E8A27F}
@media (max-width:734px){
.ap .hero1 h1{font-size:40px}
.pz{gap:10px;margin-top:36px}
.pz>div{flex-basis:100%;padding:22px 20px;border-radius:20px;display:grid;grid-template-columns:auto 1fr;column-gap:16px;align-items:center}
.pz b{margin:0;font-size:34px}
.pz span{grid-column:1/-1;margin-top:8px}
.faq summary{font-size:18px;padding:20px 2px}
.faq details p{font-size:16px}
}
'''

def svg(name, cls='si', sw='1.8'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[name]}</svg>'

PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/></svg>'
ROM = ['I', 'II', 'III', 'IV', 'V']

# bloques reutilizados de la página de inicio
modal = inicio[inicio.index('<!-- Ventana de solicitud -->'):inicio.index('<!-- Pie -->')]
modal = modal.replace('<a href="#enviado" class="btn send" id="enviar">Enviar solicitud</a>', '<button type="submit" class="btn send" id="enviar">Enviar solicitud</button>')
modal = modal.replace('Gracias. Leo tu solicitud personalmente y te escribo a tu correo en menos de 48 horas.</p>', 'Gracias. Leo tu solicitud personalmente y te escribo a tu correo en menos de 48 horas.</p>\n<p class="fine" style="margin-top: 14px">Vista previa: esta copia todavía no envía el correo.</p>')
pie = inicio[inicio.index('<!-- Pie -->'):inicio.index('</footer>') + 9]
nav = '<nav class="nav" aria-label="Principal"><a href="index.html" class="logo" aria-label="Yinet Jiménez, consultora en ventas y marketing"><span class="lw2">yinet jiménez<i>.</i></span><small class="lt">Consultora en ventas y marketing</small></a></nav>'
vars_ = 'style="--dark: #14110F; --paper: #FCF8F5; --stone: #F4E6DD; --acc: #E8A27F; --acc2: #B5532B; --tint: #FBF2EC; --muted: #5E4A40; --line: #EED9CC"'
JS = '''<script>
(function(){
var f=document.getElementById('solicitud-form');if(f){f.addEventListener('submit',function(e){e.preventDefault();location.hash='enviado';f.reset();});}
var q=new URLSearchParams(location.search);
var k=q.get('utm_term')||q.get('kw');var h=document.getElementById('origen');if(h)h.value=k||'';
})();
</script>'''

def doc(title, desc, body):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{head}{EXTRA}</style>
</head>
<body>
<div class="ap" {vars_}>
{body}
</div>
{JS}
</body>
</html>
'''

def lo_que_hago(actual):
    items = ''.join(f'<li><a href="{p["slug"]}.html"{" aria-current=\"page\"" if p["slug"]==actual else ""}>{p["menu"]}</a></li>' for p in PAGINAS)
    return pie.replace(re.search(r'<p class="fh">Lo que hago</p>\s*<ul>.*?</ul>', pie, re.S).group(0), f'<p class="fh">Lo que hago</p>\n<ul>{items}</ul>')

