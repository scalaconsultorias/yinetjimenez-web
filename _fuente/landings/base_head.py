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
# Ventana de solicitud con panel de autora (rediseño 28-nov-2026)
_MH = '<div class="mbox">\n<a href="#cerrar" class="mx" aria-label="Cerrar">×</a>\n<h2 style="font-size: clamp(28px,3.6vw,40px); color: var(--dark)">Solicita tu diagnóstico</h2>\n<p class="msub">Tres pasos. Dos minutos.</p>'
assert _MH in modal
modal = modal.replace(_MH, '<div class="mbox mb2">\n<a href="#cerrar" class="mx" aria-label="Cerrar">×</a>\n'
  '<aside class="md-l"><div class="md-who"><img src="img/yinet-retrato.jpg" alt="Yinet Jiménez" width="56" height="56" loading="lazy" decoding="async"><div><b>Yinet Jiménez</b><small>Consultora integral en ventas</small></div></div>'
  '<h2>Solicita tu diagnóstico</h2><p class="md-s">Tres pasos y dos minutos. Leo tu solicitud yo misma y te respondo en menos de 48 horas.</p>'
  '<ul class="md-ok"><li>Qué haría con tus números, tu ciudad y tu presupuesto</li><li>Dónde se te escapan las ventas hoy</li><li>Sin costo y sin compromiso</li></ul>'
  '<div class="md-st"><span><b><i>hasta</i>12,3x</b>de retorno</span><span><b>6</b>países</span><span><b>+10</b>años</span></div></aside>\n<div class="md-r">', 1)
modal = modal.replace('</form>\n</div>\n</div>', '</form>\n</div>\n</div>\n</div>', 1)
modal += """<style>
.mb2{width:min(1000px,100%);padding:0;display:grid;grid-template-columns:350px minmax(0,1fr);overflow:hidden;background:#fff;box-shadow:0 30px 80px rgba(20,17,15,.35)}
.md-l{position:relative;display:flex;flex-direction:column;gap:18px;padding:38px 30px 30px;color:#fff;background:#4A1F0E;background-image:radial-gradient(130% 80% at 0% 0%,#E8A27F 0%,rgba(181,83,43,.85) 38%,transparent 75%),radial-gradient(90% 60% at 100% 100%,rgba(232,162,127,.35),transparent 70%)}
.md-who{display:flex;align-items:center;gap:12px}
.md-who img{width:56px;height:56px;border-radius:50%;object-fit:cover;object-position:50% 22%;border:2px solid rgba(255,255,255,.85);flex:none}
.md-who b{display:block;font-size:15px;color:#fff}.md-who small{display:block;font-size:12.5px;color:rgba(255,255,255,.8)}
.md-l h2{margin:6px 0 0;font-size:clamp(30px,3.2vw,38px);line-height:1.04;letter-spacing:-.02em;color:#fff;text-wrap:balance}
.md-s{margin:0;font-size:15px;line-height:1.5;color:rgba(255,255,255,.88)}
.md-ok{list-style:none;margin:4px 0 0;padding:0;display:flex;flex-direction:column;gap:10px}
.md-ok li{position:relative;padding-left:30px;font-size:14.5px;line-height:1.4;color:#fff}
.md-ok li::before{content:"";position:absolute;left:0;top:0;width:20px;height:20px;border-radius:50%;background:rgba(255,255,255,.18) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23fff' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E") center/12px no-repeat}
.md-st{margin-top:auto;display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.md-st span{padding:10px 8px;border-radius:14px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.18);font-size:11.5px;line-height:1.3;color:rgba(255,255,255,.85);text-align:center}
.md-st b{display:block;font-size:19px;color:#fff;letter-spacing:-.01em}.md-st i{font-style:normal;font-size:11px;font-weight:500;margin-right:3px;opacity:.85}
.md-r{overflow-y:auto;max-height:calc(100svh - 48px);padding:30px 32px 26px}
.mb2 .apply{margin:0}
.mb2 .blk{background:#FCF6F2;padding:18px 18px 6px;border:1px solid #F0DDD0;border-radius:18px}
.mb2 .blk+.blk{margin-top:12px;padding-top:18px;border-top:1px solid #F0DDD0}
.mb2 .stp{margin:0 0 10px;color:#8C4A2F}
.mb2 .stp i{background:linear-gradient(135deg,#E8A27F,#B5532B)}
.mb2 .q{margin-top:10px}
.mb2 .fld{background:#fff}
.mb2 .send{width:100%;margin-top:16px;background:linear-gradient(135deg,#C8643A,#8E3B1C);color:#fff;border:0}
.mb2 .fine{text-align:center}
.mb2 .mx{z-index:3;background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.12)}
@media(max-width:760px){.mb2{grid-template-columns:1fr;overflow-y:auto;max-height:92svh}.md-l{padding:24px 20px 20px;gap:12px}.md-l h2{font-size:28px}.md-ok{display:none}.md-st{margin-top:4px}.md-r{max-height:none;overflow:visible;padding:18px 16px 22px}}
</style>"""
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

