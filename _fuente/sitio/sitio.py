# Genera las páginas del sitio completo (todo lo que existe hoy en yinetjimenez.com)
# Se ejecuta después de landings/build2.py, reutilizando sus globales (doc, nav, modal, pie, S, PAGINAS...)
import re, os, html as H, json, difflib, shutil

SB = B + 'sitio/'
ART = SB + 'art/'
LEG = SB + 'legal/'

def inl(t):
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    t = re.sub(r'\[([^\]]+)\]\(([a-z0-9-]+\.html)\)', r'<a href="\2">\1</a>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    return t

def leer(path):
    cab, cuerpo = open(path).read().split('\n---\n', 1)
    m = dict(re.findall(r'^([A-Z]+): (.*)$', cab, re.M))
    m['slug'] = os.path.basename(path)[:-4]
    m['body'] = cuerpo.strip()
    m['min'] = max(2, round(len(re.findall(r'\w+', cuerpo)) / 200))
    return m

def md(body):
    out, lst = [], None
    def cerrar():
        nonlocal lst
        if lst: out.append(f'</{lst}>'); lst = None
    for l in body.split('\n'):
        l = l.rstrip()
        if not l: continue
        if l.startswith('- ') or re.match(r'^\d\. ', l):
            tag = 'ul' if l.startswith('- ') else 'ol'
            if lst != tag: cerrar(); out.append(f'<{tag}>'); lst = tag
            out.append(f'<li>{inl(l[2:] if tag == "ul" else l[3:])}</li>'); continue
        cerrar()
        if l.startswith('## '): out.append(f'<h2>{inl(l[3:])}</h2>')
        elif l.startswith('### '): out.append(f'<h3>{inl(l[4:])}</h3>')
        elif l.startswith('> '): out.append(f'<blockquote>{inl(l[2:])}</blockquote>')
        elif l.startswith('!cifras '):
            x = l[8:].split('|')
            out.append('<div class="a-num">' + ''.join(f'<div><b>{x[i]}</b><span>{inl(x[i+1])}</span></div>' for i in range(0, len(x), 2)) + '</div>')
        elif l.startswith('!tabla '):
            filas = [f.split('|') for f in l[7:].split('||')]
            th = ''.join(f'<th>{c}</th>' for c in filas[0])
            tb = ''.join('<tr>' + ''.join(f'<td>{inl(c)}</td>' for c in f) + '</tr>' for f in filas[1:])
            out.append(f'<div class="a-tab"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>')
        elif l.startswith('!ciclos '):
            g = ''
            for bloque in l[8:].split('||'):
                t, items = bloque.split('|')
                lis = ''.join(f'<li><span>{a.split(": ")[0]}</span><b>{a.split(": ")[1]}</b></li>' for a in items.split(';'))
                g += f'<div><h4>{t}</h4><ul>{lis}</ul></div>'
            out.append(f'<div class="a-cic">{g}</div>')
        elif l.startswith('!herramienta '):
            x = l[13:].split('|')
            out.append(iframe(x[0], int(x[1]) if len(x) > 1 else 900))
        elif l.startswith('!captura '):
            x = l[9:].split('|', 1)
            fn = x[0].strip(); pie = x[1].strip() if len(x) > 1 else ''
            if os.path.exists(B + '../img/' + fn):
                from PIL import Image as _I
                _w, _h = _I.open(B + '../img/' + fn).size
                out.append(f'<figure class="cap"><a href="img/{fn}" target="_blank" rel="noopener"><img src="img/{fn}" alt="{H.escape(pie, quote=True)}" width="{_w}" height="{_h}" loading="lazy" decoding="async"></a><figcaption>{inl(pie)}</figcaption></figure>')
        elif l.startswith('!widget '): out.append(widget(l[8:].strip()))
        elif l.startswith('!lista '): out.append(lista(l[7:]))
        elif l.startswith('!prompts '): out.append(prompts(l[9:]))
        elif l.startswith('!quiz '): out.append(QUIZ[l[6:].strip()])
        elif l.startswith('!boton '):
            lab, url, txt = l[7:].split('|')
            out.append(f'<div class="a-dl"><p>{txt}</p><a class="btn btn-a" href="{url}" target="_blank" rel="noopener">{lab}</a></div>')
        else: out.append(f'<p>{inl(l)}</p>')
    cerrar()
    return '\n'.join(out)

SITE_CSS = '''
/* sitio completo */
.top{position:relative;background:#fff;padding:132px 18px 56px;overflow:hidden}
.top .halo{opacity:.3}
.top-w{position:relative;z-index:1;max-width:1060px;margin:0 auto}
.top-w.c{text-align:center}
.ap .top h1{font-size:clamp(40px,6vw,84px);font-weight:600;letter-spacing:-0.045em;line-height:1.02;text-wrap:balance;margin:0}
.ap .top .sub{margin:22px 0 0;max-width:40ch;text-wrap:balance}
.top-w.c .sub{margin-left:auto;margin-right:auto}
.crumb{display:inline-flex;align-items:center;gap:8px;font-family:"JetBrains Mono",ui-monospace,monospace;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--gray);border:1px solid var(--rule);border-radius:999px;padding:7px 14px;background:#fff;margin:0 0 26px;text-decoration:none}
.crumb i{width:7px;height:7px;border-radius:50%;background:var(--acc2)}
.meta{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:26px;font-size:15px;color:var(--gray)}
.meta b{color:var(--ink);font-weight:600}
.art{background:#fff;padding:8px 18px 96px}
.art-w{max-width:720px;margin:0 auto;font-size:19px;line-height:1.65;color:#2b2b2e}
.art-w p{margin:0 0 20px;text-wrap:pretty}
.ap .art-w h2{font-family:"Inter Tight",sans-serif;font-size:clamp(28px,3vw,38px);letter-spacing:-0.035em;line-height:1.12;margin:56px 0 18px;color:var(--ink);text-wrap:balance}
.ap .art-w h3{font-family:"Inter Tight",sans-serif;font-size:clamp(21px,2.2vw,25px);font-weight:600;letter-spacing:-0.02em;line-height:1.25;margin:36px 0 12px;color:var(--ink);text-wrap:balance}
.art-w b{color:var(--ink);font-weight:600}
.art-w a{color:var(--acc2)}
.art-w ul,.art-w ol{margin:0 0 24px;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px}
.art-w li{position:relative;padding-left:30px}
.art-w ul li::before{content:"";position:absolute;left:4px;top:.62em;width:9px;height:9px;border-radius:50%;background:var(--acc2);opacity:.85}
.art-w ol{counter-reset:n}
.art-w ol li{counter-increment:n}
.art-w ol li::before{content:counter(n);position:absolute;left:0;top:.12em;width:22px;height:22px;border-radius:50%;background:var(--ink);color:#fff;font:600 12px/22px "Inter Tight",sans-serif;text-align:center}
.art-w blockquote{margin:32px 0;padding:24px 28px;border-radius:22px;background:var(--soft);border-left:4px solid var(--acc2);font-size:20px;line-height:1.5;color:var(--ink);text-wrap:pretty}
.a-num{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin:30px 0 34px}
.a-num div{background:#fff;border:1px solid var(--rule);border-radius:22px;padding:22px;animation:heavy linear both;animation-timeline:view();animation-range:entry 0% cover 30%}
.a-num b{display:block;font-family:"Inter Tight",sans-serif;font-size:clamp(34px,4vw,46px);font-weight:600;letter-spacing:-0.045em;line-height:1;color:var(--ink);margin-bottom:10px}
.a-num span{font-size:15px;line-height:1.4;color:var(--gray);display:block}
.a-tab{overflow-x:auto;margin:24px 0 32px;border:1px solid var(--rule);border-radius:20px}
.a-tab table{border-collapse:collapse;width:100%;font-size:16px;line-height:1.4}
.a-tab th{background:var(--soft);text-align:left;font-family:"Inter Tight",sans-serif;font-weight:600;padding:14px 16px;color:var(--ink)}
.a-tab td{padding:13px 16px;border-top:1px solid var(--rule)}
.a-tab td:last-child{white-space:nowrap;font-weight:600;color:var(--ink)}
.a-cic{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:20px 0 34px}
.a-cic>div{background:var(--soft);border-radius:22px;padding:22px}
.ap .a-cic h4{font-family:"Inter Tight",sans-serif;font-size:18px;font-weight:600;margin:0 0 12px;color:var(--ink)}
.a-cic ul{gap:8px;margin:0}
.a-cic li{padding:0;display:flex;flex-direction:column;font-size:15px;line-height:1.35}
.a-cic li::before{display:none}
.a-cic li b{color:var(--acc2)}
.a-dl{margin:30px 0;padding:26px;border-radius:24px;background:var(--ink);color:#fff;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px}
.a-dl p{margin:0;color:rgba(255,255,255,.75);max-width:34ch}
.ap .a-dl .btn-a{background:#E8A27F;color:#1D1D1F}
.cta-a{margin:56px 0 0;padding:34px 30px;border-radius:28px;background:var(--soft);position:relative;overflow:hidden}
.ap .cta-a h2{margin:0 0 10px !important;font-size:clamp(26px,3vw,34px)}
.cta-a p{color:var(--gray)}
.cta-a .btn{margin-top:6px}
.rel{background:var(--soft);padding:88px 18px}
.rel-w{max-width:1060px;margin:0 auto}
.ap .rel h2{font-size:clamp(32px,4vw,52px);text-align:left;margin:0 0 30px}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.card{display:flex;flex-direction:column;gap:12px;text-decoration:none;color:inherit;background:#fff;border:1px solid var(--rule);border-radius:24px;padding:24px;transition:translate .4s,box-shadow .4s}
.card:hover{translate:0 -4px;box-shadow:0 24px 48px -28px rgba(20,17,15,.35)}
.card small{font-family:"JetBrains Mono",monospace;font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--acc2)}
.ap .card h3{font-family:"Inter Tight",sans-serif;font-size:21px;font-weight:600;letter-spacing:-0.025em;line-height:1.2;margin:0;text-wrap:balance}
.card p{font-size:15.5px;line-height:1.45;color:var(--gray);margin:0}
.card em{font-style:normal;margin-top:auto;font-size:14px;color:var(--gray)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 28px}
.chips button{font:500 14.5px "Inter",sans-serif;border:1px solid var(--rule);background:#fff;border-radius:999px;padding:9px 16px;cursor:pointer;color:var(--ink);transition:background .25s,color .25s}
.chips button[aria-pressed="true"]{background:var(--ink);color:#fff;border-color:var(--ink)}
.blk{background:#fff;padding:96px 18px}
.blk.alt{background:var(--soft)}
.blk-w{max-width:1060px;margin:0 auto}
.ap .blk h2{font-size:clamp(34px,4.6vw,60px);margin:0 0 14px;text-wrap:balance}
.ap .blk .sub{margin:0 0 36px;max-width:46ch;text-wrap:balance}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.g2s{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.it{background:var(--soft);border-radius:24px;padding:26px}
.blk.alt .it{background:#fff;border:1px solid var(--rule)}
.it svg{width:26px;height:26px;color:var(--acc2)}
.ap .it h3{font-family:"Inter Tight",sans-serif;font-size:21px;font-weight:600;letter-spacing:-0.025em;line-height:1.2;margin:14px 0 8px;text-wrap:balance}
.it p{font-size:16px;line-height:1.5;color:var(--gray);margin:0}
.it ul{list-style:none;margin:14px 0 0;padding:0;display:flex;flex-direction:column;gap:8px;font-size:15.5px}
.it li{display:flex;gap:10px;align-items:flex-start;line-height:1.4}
.it li::before{content:"";flex:none;width:16px;height:16px;margin-top:3px;border-radius:50%;background:var(--acc2) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20 6 9 17l-5-5'/%3E%3C/svg%3E") center/10px no-repeat}
.it .btn{margin-top:20px}
.plan{display:flex;flex-direction:column}
.plan.dest,.blk.alt .plan.dest{background:var(--ink);color:#fff;border-color:var(--ink)}
.plan.dest p,.plan.dest li{color:rgba(255,255,255,.75)}
.plan.dest svg{color:#E8A27F}
.ap .plan.dest .btn-a{background:#E8A27F;color:#1D1D1F}
.plan .btn{margin-top:auto;align-self:flex-start}
.plan ul{margin-bottom:22px}
.tag{display:inline-block;font-family:"JetBrains Mono",monospace;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--acc2);margin-bottom:6px}
.plan.dest .tag{color:#E8A27F}
.qr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.qr div{border:1px solid var(--rule);border-radius:22px;padding:24px;background:#fff}
.qr small{font-family:"JetBrains Mono",monospace;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--gray)}
.ap .qr h3{font-family:"Inter Tight",sans-serif;font-size:21px;font-weight:600;letter-spacing:-0.025em;margin:8px 0 10px}
.qr p{margin:0;font-size:16px;color:var(--gray);line-height:1.5}
.qr p b{color:var(--ink)}
.puente{background:var(--ink);color:#fff;padding:96px 18px;text-align:center}
.ap .puente h2{font-size:clamp(30px,4vw,52px);max-width:22ch;margin:0 auto;text-wrap:balance}
.puente .gt{background-image:linear-gradient(100deg,#fff 10%,#E8A27F 90%)}
.puente p{color:rgba(255,255,255,.7);max-width:44ch;margin:20px auto 0;text-wrap:balance}
.lista2{list-style:none;padding:0;margin:30px auto 0;max-width:640px;display:flex;flex-direction:column;gap:10px;text-align:left}
.lista2 li{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:18px;padding:16px 20px;font-size:17px}
.fm{display:grid;gap:12px;max-width:520px}
.fm input{font:inherit;font-size:17px;padding:15px 18px;border-radius:14px;border:1px solid var(--rule);background:#fff;color:var(--ink);width:100%}
.fm label.ck{display:flex;gap:10px;align-items:flex-start;font-size:14.5px;color:var(--gray);line-height:1.4}
.fm label.ck input{width:18px;height:18px;margin-top:2px;flex:none}
.fm .btn{justify-self:start}
.ok{display:none;font-weight:600;color:var(--acc2)}
.fm.sent+.ok{display:block}
.big-a{display:inline-flex;margin-top:34px}
.map-g{display:flex;flex-direction:column;gap:10px}
.mp{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1.2fr);gap:18px;align-items:center;background:#fff;border:1px solid var(--rule);border-radius:20px;padding:18px 22px;text-decoration:none;color:inherit;transition:translate .3s,box-shadow .3s}
a.mp:hover{translate:0 -2px;box-shadow:0 18px 40px -28px rgba(20,17,15,.35)}
.mp .old{font-family:"JetBrains Mono",monospace;font-size:13px;color:var(--gray);overflow-wrap:anywhere}
.mp .ar{color:var(--acc2);font-weight:600}
.mp b{font-family:"Inter Tight",sans-serif;font-size:18px;letter-spacing:-0.02em;color:var(--ink);display:block}
.mp span.n{font-size:14px;color:var(--gray);display:block;margin-top:2px}
.mp.no{background:var(--soft);border-style:dashed}
.ap .map-h{font-size:clamp(26px,3vw,36px) !important;margin:56px 0 18px !important}
.st{display:inline-block;font-family:"JetBrains Mono",monospace;font-size:11px;letter-spacing:.06em;text-transform:uppercase;border-radius:999px;padding:3px 9px;margin-left:8px;vertical-align:2px;background:var(--soft);color:var(--acc2)}
.card.fc{padding:0 0 22px;overflow:hidden;border-top:5px solid var(--t)}.card.fc>*:not(.fo){margin-left:22px;margin-right:22px}
.fo{position:relative;margin:0 0 4px;aspect-ratio:3/2;overflow:hidden;background:color-mix(in srgb,var(--t) 22%,#fff)}
.fo img{width:100%;height:100%;object-fit:cover;display:block}
.fo.fob{aspect-ratio:auto}.fo.fob img{height:auto}
.fo span{position:absolute;left:14px;top:14px;z-index:1;background:var(--t);color:#fff;font:600 12.5px "Inter",sans-serif;border-radius:999px;padding:6px 12px;box-shadow:0 8px 18px -8px rgba(0,0,0,.45)}
.card.fc:hover .fo img{filter:brightness(1.04)}
.fo-hd{max-width:960px;margin:0 auto;padding:0 24px}
.fo.fob{border-radius:28px;overflow:hidden;margin:0 0 40px;box-shadow:0 40px 80px -50px rgba(20,17,15,.55);border-bottom:6px solid var(--t)}
.fo.fob span{left:22px;top:22px;font-size:14px;padding:8px 16px}
@media (max-width:734px){.fo-hd{padding:0 18px}.fo.fob{border-radius:20px;margin-bottom:28px}}
@media (max-width:900px){.cards,.g3{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:734px){
.top{padding:104px 18px 40px}
.ap .top h1{font-size:38px}
.art-w{font-size:17.5px}
.art-w blockquote{padding:20px;font-size:18px}
.cards,.g3,.g2s,.qr,.a-cic{grid-template-columns:minmax(0,1fr)}
.blk,.rel,.puente{padding:72px 18px}
.cta-a{padding:26px 20px}
.mp{grid-template-columns:minmax(0,1fr);gap:6px;padding:16px 18px}
.mp .ar{display:none}
}
'''

MENU = [('servicios.html', 'Servicios', ''), ('blog.html', 'Blog', ''), ('newsletter.html', 'Newsletter', 'x'), ('contacto.html', 'Contacto', '')]
def nav2(actual=''):
    return nav_sitio(actual.replace('.html', ''))

def pie2():
    return lo_que_hago('')

def pagina2(slug, title, desc, cuerpo, menu_actual=''):
    form = modal.replace('<form class="apply" id="solicitud-form" data-destino="contacto@scalaconsultorias.com">', f'<form class="apply" id="solicitud-form" data-destino="contacto@scalaconsultorias.com">\n<input type="hidden" name="pagina" value="{slug}"><input type="hidden" name="origen" id="origen" value="">')
    body = nav2(menu_actual) + '\n' + cuerpo + '\n' + form + '\n' + pie2()
    return doc(title, desc, body).replace('</style>', SITE_CSS + '</style>', 1)

def top(crumb, h1a, h1b='', sub='', centro=False, extra=''):
    h = f'{h1a}<br><span class="gt">{h1b}</span>' if h1b else h1a
    s = f'<p class="sub in d2">{sub}</p>' if sub else ''
    return f'<section class="top"><div class="halo" aria-hidden="true"></div><div class="top-w{" c" if centro else ""}"><p class="crumb in d1"><i></i>{crumb}</p><h1 class="in d1">{h}</h1>{s}{extra}</div></section>'

# ---------------- artículos ----------------
arts = [leer(ART + f) for f in sorted(os.listdir(ART)) if f.endswith('.txt')]
ORDEN = ['marketing-digital-en-celaya', 'marketing-digital-en-leon', 'agencia-de-marketing-en-queretaro', 'publicidad-en-aguascalientes', 'publicidad-en-irapuato', 'como-conseguir-clientes-en-salamanca', 'como-vender-mas-en-salvatierra', 'marketing-para-empresas-en-san-juan-del-rio', 'publicidad-en-san-miguel-de-allende', 'evaluar-agencias-google-ads', 'cuanto-cuesta-google-ads', 'google-ads-el-canal-correcto', 'retargeting-en-meta', 'como-retener-clientes',
         'como-vender-servicios-urgencias', 'landing-web-bilingue-en-eeuu', 'campana-anuncios-meta-floreria', '5-preguntas-clave-nuevos-clientes',
         'marketing-de-atraccion-b2b', 'caso-medica-impaciente']
NUEVOS = [l.strip() for l in open(SB + 'orden_nuevos.txt') if l.strip() and not l.startswith('#')]
ORDEN = NUEVOS + ORDEN
arts = [a for a in arts if a['slug'] in ORDEN]
arts.sort(key=lambda a: ORDEN.index(a['slug']))
CAT_SLUG = {'IA aplicada': 'ia-aplicada', 'Herramientas': 'herramientas', 'Google Ads': 'google-ads', 'Meta Ads': 'meta-ads', 'Análisis de casos': 'analisis-de-casos', 'Estrategias': 'estrategias', 'Marketing B2B': 'marketing-b2b'}
def cats(a): return [c.strip() for c in a['CATEGORIA'].split('·')]
SERV_REL = {'ia-aplicada': ('consultora-ia-empresas.html', 'IA y administración'), 'herramientas': ('consultoria-de-ventas.html', 'consultoría de ventas'), 'google-ads': ('experta-google-ads.html', 'Google Ads'), 'meta-ads': ('experta-meta-ads.html', 'Meta Ads'), 'estrategias': ('consultoria-de-ventas.html', 'consultoría de ventas'),
            'marketing-b2b': ('agencia-de-marketing.html', 'marketing para empresas'), 'analisis-de-casos': ('servicios.html', 'mis servicios')}

from PIL import Image as _Im
FOTO_ART = {
 'evaluar-agencias-google-ads': ('blog-tablero-resultados-google-ads.jpg', 'Laptop con un tablero de resultados de campañas y gráficos de rendimiento'),
 'cuanto-cuesta-google-ads': ('blog-calculadora-presupuesto-publicidad.jpg', 'Persona calculando el presupuesto de publicidad con una calculadora en el escritorio'),
 'google-ads-el-canal-correcto': ('blog-busqueda-google-laptop.jpg', 'Persona haciendo una búsqueda en Google desde su laptop'),
 'retargeting-en-meta': ('blog-icono-instagram-retargeting.jpg', 'Ícono de Instagram en 3D, red donde se hace retargeting con Meta Ads'),
 'como-retener-clientes': ('blog-clienta-satisfecha-retencion.jpg', 'Clienta sonriente en una cafetería, ejemplo de cliente que vuelve'),
 'como-vender-servicios-urgencias': ('blog-grua-servicio-urgencias.jpg', 'Grúa remolcando autos después de un choque, servicio de urgencias'),
 'landing-web-bilingue-en-eeuu': ('blog-diseno-landing-page.jpg', 'Escritorio con laptop y monitor mostrando el diseño y código de una landing page'),
 'campana-anuncios-meta-floreria': ('blog-floreria-arreglo-flores.jpg', 'Florista armando un arreglo de flores rosas y blancas en su tienda'),
 '5-preguntas-clave-nuevos-clientes': ('blog-reunion-cierre-nuevo-cliente.jpg', 'Dos personas chocan las manos al cerrar un acuerdo con un nuevo cliente'),
 'marketing-de-atraccion-b2b': ('blog-reunion-empresas-b2b.jpg', 'Equipo reunido en una sala de juntas, reunión de ventas entre empresas'),
 'marketing-digital-en-leon': ('blog-marketing-digital-en-leon.jpg', 'Búsqueda en Google con un pin de ubicación en León en el mapa'),
 'agencia-de-marketing-en-queretaro': ('blog-agencia-de-marketing-en-queretaro.jpg', 'Búsqueda en Google con un pin de ubicación en Querétaro en el mapa'),
 'publicidad-en-aguascalientes': ('blog-publicidad-en-aguascalientes.jpg', 'Búsqueda en Google con un pin de ubicación en Aguascalientes en el mapa'),
 'publicidad-en-irapuato': ('blog-publicidad-en-irapuato.jpg', 'Búsqueda en Google con un pin de ubicación en Irapuato en el mapa'),
 'como-conseguir-clientes-en-salamanca': ('blog-como-conseguir-clientes-en-salamanca.jpg', 'Búsqueda en Google con un pin de ubicación en Salamanca en el mapa'),
 'como-vender-mas-en-salvatierra': ('blog-como-vender-mas-en-salvatierra.jpg', 'Búsqueda en Google con un pin de ubicación en Salvatierra en el mapa'),
 'marketing-para-empresas-en-san-juan-del-rio': ('blog-marketing-para-empresas-en-san-juan-del-rio.jpg', 'Búsqueda en Google con un pin de ubicación en San Juan del Río en el mapa'),
 'publicidad-en-san-miguel-de-allende': ('blog-publicidad-en-san-miguel-de-allende.jpg', 'Búsqueda en Google con un pin de ubicación en San Miguel de Allende en el mapa'),
 'marketing-digital-en-celaya': ('blog-busqueda-marketing-digital-celaya.jpg', 'Búsqueda de marketing digital en Celaya en Google con un pin de ubicación en el mapa'),
 'caso-medica-impaciente': ('blog-medica-atencion-pacientes.jpg', 'Médica atendiendo una llamada de un paciente mientras revisa su laptop')}
for _a in arts:
    if _a['slug'] not in FOTO_ART and os.path.exists(OUT + 'img/blog-' + _a['slug'] + '.jpg'): FOTO_ART[_a['slug']] = ('blog-' + _a['slug'] + '.jpg', _a.get('ALT', _a['TITULO']))
    # sin foto propia: FOTO en la cabecera del .txt reutiliza una imagen que ya está en img/ (ALT debe describir esa imagen)
    elif _a['slug'] not in FOTO_ART and _a.get('FOTO') and os.path.exists(OUT + 'img/' + _a['FOTO']): FOTO_ART[_a['slug']] = (_a['FOTO'], _a.get('ALT', _a['TITULO']))
_DIM = {k: _Im.open(OUT + 'img/' + v[0]).size for k, v in FOTO_ART.items()}
TINTE = {'ia-aplicada': '#6E3A24', 'herramientas': '#A8552E', 'google-ads': '#B5532B', 'meta-ads': '#D9785A', 'analisis-de-casos': '#8C4A2F', 'estrategias': '#C9963F', 'marketing-b2b': '#5E4636'}
def portada(a, cls='fo', lazy=True):
    c0 = CAT_SLUG[cats(a)[-1]]
    f, alt = FOTO_ART[a['slug']]; w, h = _DIM[a['slug']]
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<figure class="{cls}" style="--t:{TINTE[c0]}"><img src="img/{f}" alt="{alt}" width="{w}" height="{h}"{ld}><span>{cats(a)[-1]}</span></figure>'
def card(a):
    return f'<a class="card fc" href="{a["slug"]}.html" data-cat="{" ".join(CAT_SLUG[c] for c in cats(a))}">{portada(a)}<small>{a["CATEGORIA"]}</small><h3>{a["TITULO"]}</h3><p>{a["DESC"]}</p><em>{a["FECHA"]} · {a["min"]} min de lectura</em></a>'

for i, a in enumerate(arts):
    c0 = CAT_SLUG[cats(a)[-1]]
    href, nom = SERV_REL['meta-ads' if 'Meta Ads' in cats(a) else c0]
    rel = [b for b in arts if b is not a and set(cats(b)) & set(cats(a))][:3]
    rel += [b for b in arts if b is not a and b not in rel][:3 - len(rel)]
    cta = f'''<div class="cta-a tech"><h2>¿Lo vemos en tu negocio?</h2><p>Te digo qué haría yo con tus números, tu ciudad y tu presupuesto. Sin compromiso.</p><a href="#solicitud" class="btn btn-a">Solicitar diagnóstico</a> <a class="lnk" href="{href}" style="margin-left:14px">Ver {nom}</a></div>'''
    meta = f'<div class="meta in d2"><span>Por <b>Yinet Jiménez</b></span><span>{a["FECHA"]}</span><span>{a["min"]} min de lectura</span></div>'
    cuerpo = top(f'<a href="blog.html?cat={c0}" style="color:inherit;text-decoration:none">{a["CATEGORIA"]}</a>', a['TITULO'], sub='', extra=meta)
    cuerpo += f'<div class="fo-hd">{portada(a, "fo fob", lazy=False)}</div><article class="art"><div class="art-w">{md(a["body"])}{cta}</div></article>'
    cuerpo += f'<section class="rel"><div class="rel-w"><h2>Sigue leyendo</h2><div class="cards">{"".join(card(b) for b in rel)}</div></div></section>'
    _h = pagina2(a['slug'], a['TITULO'] + ' | Yinet Jiménez', a['DESC'], cuerpo, 'blog.html')
    if 'data-hz=' in _h: _h = _h.replace('</body>', HZ_JS + '</body>')
    if 'class="wg"' in _h: _h = _h.replace('</style>', WG_CSS + '</style>', 1).replace('</body>', WG_JS + '</body>')
    open(OUT + a['slug'] + '.html', 'w').write(_h)

# ---------------- blog ----------------
chips = '<button type="button" aria-pressed="true" data-f="">Todo</button>' + ''.join(f'<button type="button" aria-pressed="false" data-f="{s}">{c}</button>' for c, s in CAT_SLUG.items())
blog = top('Blog · Marketing para ventas', 'Aquí hablamos de', 'marketing para ventas.', 'Toda la información que necesitas para aumentar la facturación de tu negocio, con casos reales y números claros.')
blog += f'<section class="blk" style="padding-top:24px"><div class="blk-w"><div class="chips" role="group" aria-label="Filtrar por tema">{chips}</div><div class="cards" id="arts">{"".join(card(a) for a in arts)}</div></div></section>'
blog += '''<section class="blk alt tech"><div class="blk-w g2s" style="align-items:center">
<div><p class="tag">Guía gratis</p><h2>Plan de ventas Q4.</h2><p class="sub" style="margin-bottom:0">Rompe tus récords en las ventas del último trimestre del año. Una hoja de ruta para cerrar el año superando tus metas de facturación.</p></div>
<div><form class="fm" onsubmit="event.preventDefault();this.classList.add('sent');this.reset()"><input type="text" name="nombre" placeholder="Tu nombre" aria-label="Nombre" required><input type="email" name="email" placeholder="Tu correo" aria-label="Correo" required><label class="ck"><input type="checkbox" required> He leído y acepto el <a href="politica-de-privacidad.html">aviso de privacidad</a>.</label><button class="btn btn-a" type="submit">Quiero la guía</button></form><p class="ok">Listo. Revisa tu correo.</p></div>
</div></section>'''
FILTRO = '''<script>(function(){var q=new URLSearchParams(location.search).get('cat')||'';var bs=document.querySelectorAll('.chips button'),cs=document.querySelectorAll('#arts .card');function f(v){bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===v)});cs.forEach(function(c){c.style.display=!v||c.dataset.cat.split(' ').indexOf(v)>-1?'':'none'})}bs.forEach(function(b){b.onclick=function(){f(b.dataset.f)}});f(q)})();</script>'''
open(OUT + 'blog.html', 'w').write(pagina2('blog', 'El blog de marketing para ventas | Yinet Jiménez', 'Estrategias de Google Ads, Meta Ads, ventas y retención con casos reales. El blog de Yinet Jiménez.', blog, 'blog.html').replace('</body>', FILTRO + '</body>'))

# ---------------- servicios ----------------
srv = top('Servicios', 'Logra tus metas.', 'Yo te acompaño.', 'Para empresas que buscan estrategias que paguen sueldos y sostengan su crecimiento financiero. <b class="sb">Yo dirijo. Mi equipo ejecuta. Tu empresa vende.</b>', centro=True)
pil = [('target', 'Rutas comerciales', 'Diseño y optimización de rutas comerciales para atraer, nutrir y convertir con método.'),
       ('mega', 'Inversión publicitaria inteligente', 'Inversiones publicitarias que acompañan tus metas comerciales, no solo presencia.'),
       ('chart', 'Datos para decidir', 'Automatización y análisis estratégico para tomar decisiones con datos, no con intuición.'),
       ('users', 'Prospección con criterio', 'Posicionamiento, conversación y prospección con criterio, sobre todo en entornos multicanal.')]
def ic(n):
    try: return svg(n, '', '1.6')
    except KeyError: return svg('target', '', '1.6')
srv += '<section class="blk" style="padding-top:24px"><div class="blk-w g2s">' + ''.join(f'<div class="it rv">{ic(i)}<h3>{t}</h3><p>{x}</p></div>' for i, t, x in pil) + '</div></section>'
srv += '''<section class="blk alt tech"><div class="blk-w"><p class="tag">Publicidad digital</p><h2>Clientes reales,<br><span class="gt">no solo tráfico.</span></h2>
<p class="sub">Pon en mis manos la generación de oportunidades en Google Ads, Meta Ads, TikTok Ads y otros canales. Diseño, optimizo y escalo sistemas de publicidad para empresas y profesionales que quieren un sistema rentable que sostenga sus ventas en el tiempo.</p>
<div class="g3">''' + ''.join(f'<a class="card rv" href="{s}.html"><small>{k}</small><h3>{t}</h3><p>{x}</p><em>Ver página →</em></a>' for s, k, t, x in [
    ('experta-google-ads', 'Google Ads', 'Aparece cuando te buscan', 'Búsqueda, Display, YouTube, Performance Max y Shopping, medidos en ventas.'),
    ('experta-meta-ads', 'Meta Ads', 'Facebook e Instagram que venden', 'Campañas de reconocimiento, tráfico, leads y ventas con control diario.'),
    ('gestion-ecommerce', 'Tiendas online', 'Más ventas para tu e-commerce', 'Meta, Google y TikTok Ads cuidando el costo por venta y la rentabilidad.'),
    ('marketing-medico', 'Salud', 'Marketing médico', 'Pacientes nuevos cada mes y agenda organizada para tu consultorio.'),
    ('agencia-de-marketing', 'Marketing integral', 'Una consultora en lugar de cinco proveedores', 'Publicidad, ventas, web y números bajo una sola dirección.'),
    ('paginas-web', 'Webs', 'Páginas que convierten', 'En HTML, WordPress o Shopify, según tu objetivo, y hechas con IA.'),
    ('posicionamiento-seo', 'SEO', 'Posicionamiento orgánico', 'Que Google te encuentre y te recomiende, sin pagar cada clic.'),
    ('consultora-ia-empresas', 'IA y administración', 'Números en regla', 'Tu negocio en un sistema: flujo de caja, gastos, tareas y tableros.')]) + '''</div></div></section>'''
QR = [('Inversión publicitaria sin retorno', 'Auditamos tus campañas para identificar desajustes entre inversión, objetivos y resultados reales.'),
      ('Digitalización del equipo comercial', 'Revisamos el uso de herramientas, flujos de trabajo y criterios de seguimiento.'),
      ('Desconexión entre marketing y ventas', 'Detectamos fricciones que impiden a los equipos trabajar bajo una misma estrategia comercial.'),
      ('Marketing que no genera oportunidades reales', 'Analizamos embudos, mensajes y canales para identificar por qué no crece la facturación.')]
srv += '<section class="blk"><div class="blk-w"><p class="tag">Consultoría</p><h2>Una mirada externa.<br><span class="gt">Con criterio.</span></h2><p class="sub">Para entender qué está pasando en tu sistema comercial y por qué no estás logrando los resultados que esperas.</p><div class="qr">' + ''.join(f'<div class="rv"><small>El problema</small><h3>{q}</h3><p><b>Lo que hacemos:</b> {r}</p></div>' for q, r in QR) + '</div><p style="margin-top:26px"><a class="lnk" href="consultoria-de-ventas.html">Ver consultoría de ventas</a> &nbsp; <a class="lnk" href="consultora-ia-empresas.html">Ver administración de empresas</a></p></div></section>'
srv += '''<section class="puente"><p class="tag" style="color:#E8A27F">Entrenamientos</p><h2>Si ventas no le habla a marketing, el problema no es la estrategia. <span class="gt">Es el puente.</span></h2>
<p>En mis entrenamientos construimos ese puente.</p><ul class="lista2"><li>Entreno a ventas para que entiendan cómo usar el marketing para vender mejor.</li><li>Entreno a marketing para que sepa cuándo una campaña es rentable… y cuándo no.</li><li>Porque cuando marketing y ventas se entienden, se factura más.</li></ul>
<a href="planes.html#entrenamiento" class="btn btn-a big-a" style="background:#E8A27F;color:#1D1D1F">Ver entrenamientos</a></section>'''
srv += b_cierre(None, None)
open(OUT + 'servicios.html', 'w').write(pagina2('servicios', 'Servicios de publicidad, ventas y consultoría | Yinet Jiménez', 'Publicidad digital, consultoría comercial y entrenamientos que unen marketing y ventas. Servicios de Yinet Jiménez.', srv, 'servicios.html'))

# ---------------- planes (antes /precios/) ----------------
def faq_html(lst):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}<i aria-hidden="true">+</i></summary><p>{a}</p></details>' for q, a in lst) + '</div>'
PL = [('Pymes', 'Para profesionales independientes y pymes.', ['Onboarding inicial y configuración básica.', 'Hasta 3 campañas activas en Meta.', 'Optimización semanal.', 'Reporte mensual de resultados.', 'Soporte básico por WhatsApp.'], False),
      ('Business', 'Para profesionales independientes y pymes en crecimiento.', ['Configuración integral de las cuentas.', 'Hasta 4 campañas en 2 plataformas.', 'Optimización semanal.', 'Reporte mensual de resultados.', 'Llamada de seguimiento e informe mensual (30 min).', 'Soporte por WhatsApp.'], True),
      ('Pro', 'Para e-commerce y empresas con alto retorno.', ['Todo lo del plan Business.', 'Hasta 5 campañas activas.', 'Test A/B de anuncios.', 'Optimización diaria.', 'Agentes de IA y plantillas para el análisis de las ventas.', '2 consultorías al mes con el equipo.'], False)]
def plan(n, para, li, dest, tag='Publicidad'):
    lis = ''.join(f'<li>{x}</li>' for x in li)
    return f'<div class="it plan rv{" dest" if dest else ""}"><span class="tag">{tag}</span><h3 style="margin-top:0">{n}</h3><p>{para}</p><ul>{lis}</ul><a href="#solicitud" class="btn btn-a">Lo quiero</a></div>'
FSEM = [('¿El presupuesto de publicidad está incluido en el servicio?', 'No. La inversión publicitaria se paga directamente a la plataforma (Google, Meta, etc.). El servicio corresponde a la gestión, optimización y estrategia.'),
        ('¿Puedo hacer campañas de video en YouTube?', 'Sí, claro que podemos.'),
        ('¿Puedo contratar más de un canal?', 'Sí. Se puede trabajar multicanal. Cada canal adicional se integra dentro de una estrategia global de conversión.'),
        ('¿Incluyen las creatividades?', 'No están incluidas por defecto. Puedes entregarlas tú, trabajar con tu equipo creativo o solicitarlas como servicio adicional.'),
        ('¿Hacen seguimiento de ventas o solo de anuncios?', 'Dependiendo del plan, también analizamos métricas de ventas, conversión y embudo para optimizar resultados reales, no solo tráfico.'),
        ('¿Existe un tiempo mínimo de contratación?', 'Se recomienda un mínimo de 3 meses para permitir el aprendizaje del algoritmo y una optimización real. Pero puedes terminar el contrato cuando lo consideres conveniente.')]
FAUD = [('¿La auditoría incluye implementación de cambios?', 'No. La auditoría incluye diagnóstico, análisis y plan de acción estratégico. La implementación se contrata aparte como servicio de gestión u optimización.'),
        ('¿Qué recibo exactamente al finalizar la auditoría?', 'Recibes un informe completo con hallazgos, oportunidades detectadas, errores encontrados y un plan de acción priorizado para mejorar el rendimiento y las ventas.'),
        ('¿La auditoría solo revisa anuncios?', 'No. Analizamos el ecosistema completo: campañas, tracking, embudos, conversiones, estructura estratégica y procesos comerciales relacionados.'),
        ('¿La auditoría sirve si ya tengo campañas activas?', 'Sí. De hecho, es donde más valor aporta, porque detecta errores ocultos, pérdidas de presupuesto y oportunidades de optimización que normalmente no se ven.'),
        ('¿Qué pasa después de la auditoría?', 'Puedes aplicar los cambios con tu equipo, implementarlos tú misma o tú mismo, o contratar nuestro servicio para ejecutarlos estratégicamente.'),
        ('¿La auditoría es solo técnica o también estratégica?', 'Ambas. Incluye revisión técnica de medición y plataformas, y análisis estratégico orientado a mejorar resultados de negocio y ventas.')]
pl = top('Planes', 'Tu publicidad tiene que vender.', 'Punto.', 'Gestiono campañas y optimizo el sistema completo para que las ventas suban: anuncios, medición, embudo y proceso comercial.', centro=True,
         extra='<div class="hero-b in d3" style="justify-content:center;margin-top:30px"><a href="#publicidad" class="lnk">Publicidad</a><a href="#auditoria" class="lnk">Auditorías</a><a href="#entrenamiento" class="lnk">Entrenamientos</a></div>')
pl += '<section class="blk" id="publicidad" style="padding-top:24px"><div class="blk-w"><p class="tag">Servicio SEM · Google Ads, Meta Ads, TikTok Ads</p><h2>Tres planes.<br><span class="gt">Uno para cada etapa.</span></h2><p class="sub">Cada propuesta se arma después del diagnóstico, según tus objetivos, tu inversión y tu nivel de crecimiento.</p><div class="g3">' + ''.join(plan(*x) for x in PL) + '</div>'
pl += '<h3 class="rv" style="font-family:Inter Tight,sans-serif;font-size:26px;letter-spacing:-0.03em;margin:64px 0 0">Preguntas frecuentes sobre publicidad</h3>' + faq_html(FSEM) + '</div></section>'
pl += '''<section class="puente"><h2>Personaliza tu plan y obtén una estrategia <span class="gt">hecha para tu negocio.</span></h2><p>Adapta cualquier paquete según tus objetivos, presupuesto y nivel de crecimiento.</p><a href="#solicitud" class="btn btn-a big-a" style="background:#E8A27F;color:#1D1D1F">Configurar mi plan ideal</a></section>'''
pl += '''<section class="blk alt tech" id="auditoria"><div class="blk-w"><p class="tag">Auditoría publicitaria y de ventas</p><h2>Oportunidades ocultas,<br><span class="gt">a la vista.</span></h2><p class="sub">Un servicio para detectar oportunidades de crecimiento y optimizar el rendimiento real de tus campañas y procesos de venta.</p>
<div class="g2s"><div class="it rv">''' + ic('search') + '''<h3>Estudio integral del sistema comercial</h3><p>Analizamos el ecosistema completo del negocio: estructura de campañas, tracking, embudos, conversiones y procesos de ventas.</p></div>
<div class="it rv">''' + ic('flow') + '''<h3>Diagnóstico técnico y automatización</h3><p>Revisamos y validamos integraciones: Google Tag Manager, Google Analytics, Meta Ads, Google Ads y otros canales activos. Detectamos errores de medición, pérdidas de datos y oportunidades de automatización.</p></div>
<div class="it plan dest rv" style="grid-column:1/-1"><span class="tag">Qué incluye</span><ul style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))"><li>Análisis completo de publicidad y ventas.</li><li>Auditoría técnica de tracking y medición.</li><li>Identificación de fallos y oportunidades.</li><li>Plan de acción estratégico priorizado.</li><li>Sesión estratégica presencial o virtual (2 horas).</li></ul><p>Para equipos comerciales, emprendedores, profesionales y empresas que quieren mejorar su conversión y rendimiento de ventas.</p><a href="#solicitud" class="btn btn-a" style="margin-top:20px">Quiero mi auditoría</a></div></div>
<h3 class="rv" style="font-family:Inter Tight,sans-serif;font-size:26px;letter-spacing:-0.03em;margin:64px 0 0">Preguntas frecuentes sobre auditorías</h3>''' + faq_html(FAUD) + '</div></section>'
pl += '<section class="blk" id="entrenamiento"><div class="blk-w"><p class="tag">Entrenamiento comercial</p><h2>Formación práctica<br><span class="gt">para vender más.</span></h2><p class="sub">Desarrollo de habilidades comerciales para equipos, emprendedores, profesionales y empresas que quieren mejorar su conversión.</p><div class="g3">'
pl += ''.join(f'<div class="it plan rv{" dest" if n == 2 else ""}"><span class="tag">Entrenamiento</span><h3 style="margin-top:0">{n} {"sesión" if n == 1 else "sesiones"}</h3><p>{d}</p><a href="#solicitud" class="btn btn-a">Lo quiero</a></div>' for n, d in [(1, 'Una sesión enfocada en el punto que más te frena hoy.'), (2, 'Un ciclo corto para corregir el discurso y practicar con casos reales.'), (3, 'El ciclo completo: diagnóstico, práctica y seguimiento del equipo.')])
pl += '</div><div class="it rv" style="margin-top:14px"><span class="tag">Todos incluyen</span><ul style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))"><li>Diagnóstico inicial del equipo o alumno.</li><li>Entrenamiento práctico con casos reales.</li><li>Técnicas de cierre y manejo de objeciones.</li><li>Optimización del discurso de ventas.</li><li>Simulación de escenarios reales.</li><li>Feedback estratégico personalizado.</li></ul><a href="#solicitud" class="btn btn-a">Quiero entrenar a mi equipo</a></div>'
pl += '<div class="it rv" style="margin-top:14px"><span class="tag">Servicios complementarios</span><h3 style="margin-top:0">¿Necesitas algo más?</h3><p>Soluciones adicionales para aumentar ventas, optimizar procesos comerciales y mejorar el rendimiento real de tus campañas: webs, CRM, tableros de control y automatizaciones.</p><a href="#solicitud" class="btn btn-a">Quiero cotizar ahora</a></div></div></section>'
pl += b_cierre(None, None)
open(OUT + 'planes.html', 'w').write(pagina2('planes', 'Planes de publicidad, auditorías y entrenamientos | Yinet Jiménez', 'Planes de gestión de Google Ads, Meta Ads y TikTok Ads, auditorías de publicidad y ventas, y entrenamientos comerciales.', pl))

# ---------------- contacto ----------------
ct = top('Contacto', 'Si inviertes en marketing,', 'lo mínimo es que factures más.', 'Cuéntame sobre tu negocio y en qué punto estás. Leo cada solicitud personalmente y te respondo en menos de 48 horas.', centro=True,
         extra='<a href="#solicitud" class="btn btn-a big-a in d3" style="min-height:60px;padding:0 40px;font-size:18px">Solicitar diagnóstico</a>')
ct += '<section class="blk alt tech"><div class="blk-w"><h2>Escríbeme si…</h2><div class="g2s">' + ''.join(f'<div class="it rv">{ic(i)}<h3>{t}</h3></div>' for i, t in [
    ('target', 'Quieres campañas que traigan clientes, no seguidores.'), ('search', 'Tu marketing no da resultados y necesitas saber por qué.'),
    ('trend', 'Buscas un sistema para que tus ventas crezcan cada mes.'), ('users', 'Quieres que tu equipo venda mejor y más rápido.')]) + '</div>'
ct += '<p style="margin-top:36px;font-size:18px">¿Prefieres el correo? Escríbeme a <a href="mailto:contacto@scalaconsultorias.com" style="color:var(--acc2);font-weight:600">contacto@scalaconsultorias.com</a></p></div></section>'
open(OUT + 'contacto.html', 'w').write(pagina2('contacto', 'Contacto | Yinet Jiménez', 'Quieres campañas que traigan clientes, no seguidores. Escríbeme y lo vemos.', ct, 'contacto.html'))

# ---------------- newsletter ----------------
FORMN = '''<form class="fm" action="newsletter-gracias.html" style="margin:34px auto 0;text-align:left"><input type="text" name="nombre" placeholder="Nombre" aria-label="Nombre" required><input type="text" name="apellidos" placeholder="Apellidos" aria-label="Apellidos"><input type="email" name="email" placeholder="Correo electrónico" aria-label="Correo electrónico" required><label class="ck"><input type="checkbox" required> He leído y acepto el <a href="politica-de-privacidad.html">aviso de privacidad</a>.</label><button class="btn btn-a" type="submit">Suscribirme</button></form>'''
nl = top('Newsletter', 'Más', 'Estrategia.', 'Una dosis de estrategia para que tu marketing deje de ser un gasto y empiece a rendir como una inversión real. <b class="sb">Un correo solo cuando valga lo mismo que tu tiempo.</b>', centro=True, extra=FORMN)
nl += '<section class="blk alt tech"><div class="blk-w"><h2>¿Qué vas a recibir?</h2><p class="sub">Una newsletter sencilla y práctica puede enseñarte más que 10 ebooks y 2 cursos que no vas a terminar. En cada edición te comparto:</p><div class="g2s">' + ''.join(f'<div class="it rv">{ic(i)}<h3>{t}</h3><p>{x}</p></div>' for i, t, x in [
    ('repeat', 'Procesos que convierten', 'Casos reales de empresas de servicios que dejaron de improvisar y empezaron a vender con método.'),
    ('zap', 'Errores que frenan el crecimiento', 'Historias que no te cuentan en los reportes.'),
    ('trend', 'Lecturas de mercado y señales clave', 'Lo que estoy viendo en el campo: tendencias, hábitos, desajustes y oportunidades.'),
    ('target', 'Estrategia aplicada, de verdad', 'Lo que podrías probar, optimizar o soltar según el momento de tu negocio.')]) + '</div></div></section>'
nl += f'<section class="rel" style="background:#fff"><div class="rel-w"><h2>Esto ya lo recibieron<br><span class="gt">profesionales como tú.</span></h2><div class="cards">{"".join(card(a) for a in arts[:10])}</div></div></section>'
open(OUT + 'newsletter.html', 'w').write(pagina2('newsletter', 'Newsletter Más Estrategia | Yinet Jiménez', 'Suscríbete a Más Estrategia: casos reales, errores que frenan el crecimiento y estrategia aplicada para vender más.', nl, 'newsletter.html'))

ng = top('Newsletter', 'El primer correo', 'ya está en camino.', 'Ahora toca ir a tu correo, buscarlo y abrirlo. Si no lo encuentras, puede que esté en <b class="sb">Promociones</b> o en <b class="sb">Spam</b>. Rescátalo.', centro=True,
         extra='<p class="sub in d3">Y si no aparece, escríbeme a <a href="mailto:contacto@scalaconsultorias.com" style="color:var(--acc2)">contacto@scalaconsultorias.com</a> y te ayudo. Nos leemos en breve. <b class="sb">Yinet.</b></p><a href="blog.html" class="btn btn-a big-a">Mientras, lee el blog</a>')
open(OUT + 'newsletter-gracias.html', 'w').write(pagina2('newsletter-gracias', 'Gracias por suscribirte | Yinet Jiménez', 'Ahora toca ir a tu correo, buscarlo y abrirlo.', ng))

casos3 = [a for a in arts if 'Análisis de casos' in cats(a)][:3]
gr = top('Solicitud recibida', 'Gracias por', 'confiar en mí.', 'Muy pronto me pondré en contacto contigo. Sin ventas no hay negocio, y hoy ya diste el primer paso para cambiar tu realidad.', centro=True)
gr += f'<section class="rel"><div class="rel-w"><h2>Mientras, mira cómo otros negocios<br><span class="gt">lograron resultados reales.</span></h2><div class="cards">{"".join(card(a) for a in casos3)}</div></div></section>'
open(OUT + 'gracias.html', 'w').write(pagina2('gracias', 'Gracias | Yinet Jiménez', 'Sin ventas no hay negocio, y hoy ya diste el primer paso para cambiar tu realidad.', gr))

# ---------------- comunidad ----------------
cm = top('Comunidad', 'Domina las ventas', 'por WhatsApp.', 'Aprende a responder, guiar y cerrar mejor tus conversaciones de venta, con ejemplos prácticos y estrategias simples de aplicar en cualquier negocio.', centro=True,
         extra='<a href="https://chat.whatsapp.com/FBCdnGSEV6dG3TsXap3VjJ" target="_blank" rel="noopener" class="btn btn-a big-a in d3" style="min-height:60px;padding:0 40px;font-size:18px">Entrar al club</a><p class="sub in d3" style="font-size:16px">Grupo privado y gratuito.</p>')
cm += '<section class="blk alt tech"><div class="blk-w"><h2>Lo que vas a aprender</h2><div class="g3">' + ''.join(f'<div class="it rv">{ic(i)}<h3>{t}</h3><p>{x}</p></div>' for i, t, x in [
    ('msg', 'Responder', 'Qué contestar en el primer mensaje para que la conversación avance.'),
    ('target', 'Guiar', 'Cómo llevar a la persona del interés a la decisión, sin insistir.'),
    ('spark', 'Cerrar', 'Ejemplos reales de cierre y manejo de objeciones por chat.')]) + '</div></div></section>'
open(OUT + 'comunidad.html', 'w').write(pagina2('comunidad', 'Ventas por WhatsApp para negocios | Club privado | Yinet Jiménez', 'Aprende a responder, guiar y cerrar mejor tus conversaciones de venta. Únete al club privado de ventas por WhatsApp.', cm))

# ---------------- legales ----------------
legs = [leer(LEG + f) for f in ('aviso-legal.txt', 'politica-de-privacidad.txt', 'politica-de-cookies.txt', 'terminos-y-condiciones.txt')]
for a in legs:
    cuerpo = top('Legal', a['TITULO'], extra=f'<div class="meta in d2"><span>{a["FECHA"]}</span></div>') + f'<article class="art"><div class="art-w">{md(a["body"])}</div></article>'
    open(OUT + a['slug'] + '.html', 'w').write(pagina2(a['slug'], a['TITULO'] + ' | Yinet Jiménez', a['DESC'], cuerpo))

# ---------------- inicio (copia de la portada en vivo) ----------------

LISTA = dict(arts=arts, legs=legs)
print('sitio ok', len(arts), 'artículos')
