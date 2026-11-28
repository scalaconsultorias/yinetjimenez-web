# Ajustes que se aplican antes de generar las páginas: pie con enlaces reales y preguntas frecuentes completas
import re, json, difflib
YT = 'https://www.youtube.com/@yinet.jimenez'
def arreglar_pie(t):
    t = t.replace('<a href="#" aria-label="YouTube" title="YouTube">', f'<a href="{YT}" target="_blank" rel="noopener" aria-label="YouTube" title="YouTube">')
    t = t.replace('<a href="#">Aviso de privacidad</a>', '<a href="politica-de-privacidad.html">Aviso de privacidad</a>')
    t = t.replace('<a href="#">Términos y condiciones</a>', '<a href="terminos-y-condiciones.html">Términos y condiciones</a>')
    t = t.replace('<a href="#">Política de cookies</a>', '<a href="politica-de-cookies.html">Política de cookies</a>')
    t = t.replace('<a href="#">Aviso legal</a>', '<a href="aviso-legal.html">Aviso legal</a><a href="mapa-del-sitio.html">Mapa del sitio</a>')
    t = t.replace('<ul><li>contacto@scalaconsultorias.com</li></ul>', '<ul><li><a href="mailto:contacto@scalaconsultorias.com">contacto@scalaconsultorias.com</a></li><li><a href="contacto.html">Escríbeme</a></li><li><a href="blog.html">Blog</a></li><li><a href="newsletter.html">Newsletter Más Estrategia</a></li><li><a href="comunidad.html">Comunidad</a></li></ul>')
    return t
pie = arreglar_pie(pie)

def limpia(a):
    a = re.sub(r'!Image \d+', '', a).replace('**Ver más**', '').replace('Presupuestos y consultas', '')
    a = re.sub(r'\*\s{2,}', '· ', a)
    a = a.replace('**', '').replace('_', '')
    for x, y in [('podés', 'puedes'), ('Podés', 'Puedes'), ('tenés', 'tienes'), ('querés', 'quieres')]: a = a.replace(x, y)
    a = re.sub(r'\s+', ' ', a).strip()
    a = re.sub(r':\s*·\s*', ': ', a); a = re.sub(r'\s·\s', '; ', a)
    return a
FV = json.load(open(B + 'sitio/faq_viejas.json'))
MAPA_FAQ = {'experta-google-ads': 'experto-google-ads', 'experta-meta-ads': 'experto-meta-ads', 'marketing-medico': 'marketing-medico', 'gestion-ecommerce': 'publicidad-para-tiendas-online'}
CANAL_Q = {'Meta Ads': '¿Cómo trabajas Meta Ads para tiendas online?', 'Google Ads': '¿Cómo trabajas Google Ads para tiendas online?', 'Tik Tok Ads': '¿Trabajas TikTok Ads para tiendas online?'}
def norm(q): return re.sub(r'[^a-záéíóúñ ]', '', q.lower())
for p in PAGINAS:
    vieja = MAPA_FAQ.get(p['slug'])
    if not vieja: continue
    nuevas = list(p['faq'])
    viejas = [(CANAL_Q.get(q.strip(), q.strip()), limpia(a)) for q, a in FV[vieja]]
    final = list(viejas)
    for q, a in nuevas:
        if max(difflib.SequenceMatcher(None, norm(q), norm(v)).ratio() for v, _ in viejas) < 0.62:
            final.append((q, a))
    p['faq'] = final

# ---------- menú del sitio (en todas las páginas) ----------
DESC_SRV = {'agencia-de-marketing': 'Todo bajo una sola dirección', 'experta-google-ads': 'Aparece cuando te buscan', 'experta-meta-ads': 'Facebook e Instagram que venden',
            'consultoria-de-ventas': 'Equipos que cierran más', 'consultora-ia-empresas': 'Números claros y control', 'gestion-ecommerce': 'Más ventas en tu tienda online',
            'paginas-web': 'Webs que convierten', 'marketing-medico': 'Pacientes nuevos cada mes', 'posicionamiento-seo': 'Te encuentran en Google sin pagar clics'}
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
def nav_sitio(actual=''):
    srv = ''.join(f'<a href="{p["slug"]}.html"{" aria-current=\"page\"" if p["slug"] == actual else ""}><b>{p["menu"]}</b><span>{DESC_SRV.get(p["slug"], "")}</span></a>' for p in PAGINAS)
    def a(h, t): return f'<a class="mi" href="{h}"{" aria-current=\"page\"" if h == actual + ".html" else ""}>{t}</a>'
    return f'''<nav class="nav sn" aria-label="Principal"><a href="index.html" class="logo" aria-label="Yinet Jiménez, consultora en ventas y marketing"><span class="lw2">yinet jiménez<i>.</i></span><small class="lt">Consultora en ventas y marketing</small></a>
<button class="hb" type="button" aria-label="Abrir menú" aria-expanded="false"><i></i><i></i></button>
<div class="menu"><div class="dd"><button class="mi dd-b" type="button" aria-expanded="false">Servicios {CHEV}</button><div class="dd-p"><div class="dd-g">{srv}</div><div class="dd-f"><a href="servicios.html">Ver todos los servicios →</a><a href="planes.html">Planes</a></div></div></div>{a("portafolio.html", "Portafolio")}{a("blog.html", "Blog")}{a("newsletter.html", "Newsletter")}{a("contacto.html", "Contacto")}</div></nav>'''
nav = nav_sitio()
MENU_CSS = '''
/* menú */
.ap .nav.sn{z-index:30}
.sn .menu{display:flex;align-items:center;gap:6px}
.sn .mi{font:500 15px "Inter",sans-serif;color:inherit;opacity:.82;text-decoration:none;background:none;border:0;cursor:pointer;padding:8px 12px;border-radius:999px;display:inline-flex;align-items:center;gap:4px;transition:opacity .2s,background .2s}
.sn .mi:hover,.sn .mi[aria-current],.sn .dd.open .dd-b{opacity:1}
.sn .mi[aria-current]{color:var(--acc2)}
.sn .dd-b svg{width:15px;height:15px;transition:rotate .3s}
.sn .dd.open .dd-b svg{rotate:180deg}
.sn .dd{position:relative}
.sn .dd-p{position:absolute;top:calc(100% + 10px);left:50%;translate:-50% 0;width:min(620px,90vw);background:#fff;color:#1D1D1F;border:1px solid #E5E5EA;border-radius:22px;box-shadow:0 30px 60px -30px rgba(20,17,15,.35);padding:12px;opacity:0;visibility:hidden;transform:translateY(-6px);transition:opacity .25s,transform .25s,visibility .25s;text-align:left}
.sn .dd.open .dd-p{opacity:1;visibility:visible;transform:none}
.sn .dd-g{display:grid;grid-template-columns:1fr 1fr;gap:2px}
.sn .dd-g a{display:block;padding:12px 14px;border-radius:14px;text-decoration:none;color:#1D1D1F;transition:background .2s}
.sn .dd-g a:hover,.sn .dd-g a[aria-current]{background:#F5F5F7}
.sn .dd-g b{display:block;font:600 15.5px "Inter Tight",sans-serif;letter-spacing:-0.01em}
.sn .dd-g span{display:block;font-size:13.5px;color:#6E6E73;margin-top:2px}
.sn .dd-f{display:flex;justify-content:space-between;gap:12px;border-top:1px solid #E5E5EA;margin-top:8px;padding:12px 14px 4px}
.sn .dd-f a{font-size:14.5px;font-weight:600;color:#B5532B;text-decoration:none}
.sn .hb{display:none}
@media (max-width:860px){
.sn .hb{display:flex;flex-direction:column;justify-content:center;gap:6px;width:44px;height:44px;margin-right:-10px;background:none;border:0;cursor:pointer;color:inherit;position:relative;z-index:2}
.sn .hb i{display:block;width:22px;height:2px;border-radius:2px;background:currentColor;margin:0 auto;transition:transform .3s}
.sn.open .hb i:first-child{transform:translateY(4px) rotate(45deg)}
.sn.open .hb i:last-child{transform:translateY(-4px) rotate(-45deg)}
.sn .menu{position:fixed;inset:0;background:#fff;color:#1D1D1F;flex-direction:column;align-items:stretch;gap:0;padding:84px 18px 32px;overflow-y:auto;opacity:0;visibility:hidden;transition:opacity .3s,visibility .3s}
.sn.open .menu{opacity:1;visibility:visible}
.sn.open{color:#1D1D1F !important}
.sn.open .lw2{color:#1D1D1F !important}
.sn.open .logo,.sn.open .hb{position:relative;z-index:2}
.sn .mi{font:600 26px "Inter Tight",sans-serif;letter-spacing:-0.03em;opacity:1;padding:14px 0;border-radius:0;border-bottom:1px solid #E5E5EA;justify-content:space-between;width:100%}
.sn .dd-b svg{width:22px;height:22px}
.sn .dd-p{position:static;translate:none;width:auto;border:0;box-shadow:none;padding:0;opacity:1;visibility:visible;transform:none;display:none;background:none}
.sn .dd.open .dd-p{display:block}
.sn .dd-g{grid-template-columns:1fr;padding:6px 0}
.sn .dd-g a{padding:10px 0;border-radius:0}
.sn .dd-g a:hover{background:none}
.sn .dd-f{padding:10px 0 16px;margin:0}
}
.ap .hero-t .sub,.ap .hero1 .sub{max-width:46ch;text-wrap:balance}
@media (min-width:861px){.ap .hero-t .sub{font-size:clamp(20px,1.7vw,24px)}}
'''
EXTRA += MENU_CSS
MENU_JS = '''<script>(function(){var n=document.querySelector('.nav.sn');if(!n)return;var d=n.querySelector('.dd'),b=n.querySelector('.dd-b'),h=n.querySelector('.hb');
function sd(v){d.classList.toggle('open',v);b.setAttribute('aria-expanded',v)}
b.addEventListener('click',function(e){e.stopPropagation();sd(!d.classList.contains('open'))});
if(matchMedia('(hover:hover)').matches){d.addEventListener('mouseenter',function(){if(innerWidth>860)sd(true)});d.addEventListener('mouseleave',function(){if(innerWidth>860)sd(false)})}
document.addEventListener('click',function(e){if(innerWidth>860&&!d.contains(e.target))sd(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){sd(false);n.classList.remove('open');h.setAttribute('aria-expanded',false)}});
h.addEventListener('click',function(){var o=!n.classList.contains('open');n.classList.toggle('open',o);h.setAttribute('aria-expanded',o);document.documentElement.style.overflow=o?'hidden':'';if(o)sd(true)});
})();</script>'''
JS += MENU_JS

# ---------- sin ciudades ----------
CIUDADES_FUERA = ('querétaro', 'queretaro', 'león', 'leon', 'celaya', 'uruguay')
for p in PAGINAS:
    p['faq'] = [(q, a) for q, a in p['faq'] if not any(c in q.lower() for c in CIUDADES_FUERA)]
