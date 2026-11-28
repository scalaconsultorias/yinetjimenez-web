# Herramientas (calculadoras y contrato) de Scala, rehechas dentro de yinetjimenez.com
# para que los posts las usen sin mandar a la gente a otro dominio.
# Fuente: herr_src/<slug>.html (copia de scalaconsultorias-web/sitio/recursos/<slug>/index.html) + herr_src/scala.css
# Salida: OUT/herramienta-<slug>.html (noindex, canónica al post que la usa). El post la muestra en un iframe que se ajusta solo.
import re, os, html as H

HS = B + 'sitio/herr_src/'
SCALA_CSS = open(HS + 'scala.css', encoding='utf-8').read()

# post que usa cada herramienta (la canónica apunta ahí)
HERR_POST = {}

TEMA = '''
:root{--paper:#FFFFFF;--surface:#FFFFFF;--sunk:#F5F5F7;--ink:#1D1D1F;--ink-2:#55555A;--ink-3:#86868B;--rule:#E5E5EA;--rule-soft:#F0F0F3;
--brand:#B5532B;--brand-soft:#FBF2EC;--brand-deep:#8C4A2F;--on-brand:#FFFFFF;
--mk:#8C4A2F;--mk-deep:#6E3A24;--mk-bg:#FBF2EC;--mk-card:#FDF8F4;--mk-rule:#EED9CC;--mk-ink:#3B2419;--mk-ink-2:#6E5244;
--ok:#2F7D5B;--amarillo-borde:#EED9CC;--ok-wash:#E6F2EC;--bad:#B84A2C;--bad-wash:#FBE2D9;
--shadow:0 1px 2px rgba(20,17,15,.04),0 18px 40px -28px rgba(20,17,15,.35);
--f-title:"Inter Tight","Inter",system-ui,sans-serif;--f-body:"Inter",system-ui,-apple-system,sans-serif}
html,body{background:#fff !important;overflow:hidden}
body{padding:0 !important}
.wrap{padding-top:8px !important;padding-bottom:8px !important}
.head .etiqueta{color:var(--brand-deep)}
h1,h2,h3{letter-spacing:-0.025em}
'''

PUENTE = '''<script>
(function(){var S=%r;function h(){var v=Math.ceil(document.documentElement.getBoundingClientRect().height);parent.postMessage({hz:S,h:v},"*")}
if(window.ResizeObserver)new ResizeObserver(h).observe(document.documentElement);addEventListener("load",h);setInterval(h,1200);h();
window.scrollTo=function(){parent.postMessage({hz:S,top:1},"*")};
var F=window.fetch;window.fetch=function(u,o){if(o&&o.method==="POST"&&typeof o.body==="string"&&String(u).indexOf("enviar.php")<0){
var p=new URLSearchParams(o.body),d={};p.forEach(function(v,k){d[k]=v});d.email=d.email||d.correo||"";d.tipo="herramienta";d.herramienta=S;d.pagina=(document.referrer||"").replace(/^https?:\\/\\/[^\\/]+/,"")||location.pathname;
return F("/enviar.php",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(d)}).then(function(r){return r.json().then(function(j){return{ok:!!j.ok}})})}return F.apply(this,arguments)};
})();
</script>'''

def portar(slug, titulo):
    s = open(HS + slug + '.html', encoding='utf-8').read()
    css_pag = ''.join(re.findall(r'<style>(.*?)</style>', s, re.S))
    cuerpo = s[s.index('<body'):]
    cuerpo = cuerpo[cuerpo.index('>') + 1:cuerpo.rindex('</body>')]
    cuerpo = re.sub(r'<header class="sitebar">.*?</header>', '', cuerpo, flags=re.S)
    cuerpo = re.sub(r'<footer class="sitefoot">.*?</footer>', '', cuerpo, flags=re.S)
    cuerpo = re.sub(r'<p class="miga">.*?</p>', '', cuerpo, flags=re.S)
    cuerpo = re.sub(r'<a class="wa-flota".*?</a>', '', cuerpo, flags=re.S)
    # bloques de llamada a la acción propios de Scala (con WhatsApp): el post ya tiene el suyo
    cuerpo = re.sub(r'<div class="cta">.*?</div>\s*(?=\n\s*\n|\s*<p class="legal"|\s*</section>|\s*</div>)', '<a id="wa" hidden></a>', cuerpo, flags=re.S)
    cuerpo = re.sub(r'<p class="enlaces">.*?</p>', '', cuerpo, flags=re.S)
    # textos de marca
    rep = [('Scala Consultorias  ·  Metodologia de precios de Yinet Jimenez', 'Yinet Jimenez  ·  yinetjimenez.com'),
           ('Scala Consultorias  ·  Metodologia de Yinet Jimenez', 'Yinet Jimenez  ·  yinetjimenez.com'),
           ('Scala Consultorías  ·  Contenido, publicidad y ventas para clínicas', 'Yinet Jiménez  ·  Consultora en ventas y marketing'),
           ('Scala Consultorías  ·  scalaconsultorias.mx', 'Yinet Jiménez  ·  yinetjimenez.com'),
           ('Generado con la herramienta gratuita de Scala Consultorías · scalaconsultorias.com', 'Generado con la herramienta gratuita de yinetjimenez.com'),
           ('Calculado en la Calculadora de Hora Clínica de Scala Consultorías', 'Calculado en la calculadora de hora clínica de yinetjimenez.com'),
           ('Calculadora de hora clínica de Scala Consultorías.', 'Calculadora de hora clínica de yinetjimenez.com.'),
           ('Scala Consultorías no almacena', 'Esta herramienta no almacena'),
           ('escr\\u00edbenos a contacto@scalaconsultorias.com', 'escr\\u00edbenos desde el formulario de diagn\\u00f3stico'),
           ('>WhatsApp <span style="font-weight:400">(opcional)</span>', '>Teléfono <span style="font-weight:400">(opcional)</span>'),
           ('Correo o WhatsApp para coordinar', 'Correo o teléfono para coordinar'), ('Su correo o WhatsApp', 'Su correo o teléfono'),
           ('Escríbenos por WhatsApp al +598 99 587 725 y lo miramos juntos en 20 minutos, sin costo.', 'Pide tu diagnóstico en yinetjimenez.com y lo miramos juntos, sin costo.'),
           ('texto("scalaconsultorias.com/recursos"', 'texto("yinetjimenez.com"'), ('245,194,48', '232,162,127'),
           ('Lo amarillo es lo único', 'Lo resaltado es lo único'), ('En amarillo, tu situación de hoy', 'Resaltada, tu situación de hoy'),
           ('mándanoslos por correo', 'escríbeme desde el formulario de diagnóstico')]
    for a, b in rep: cuerpo = cuerpo.replace(a, b)
    quedan = re.findall(r'.{0,40}(?:[Ss]cala|wa\.me|WhatsApp).{0,40}', cuerpo)
    if quedan: print('  herramienta', slug, 'aún menciona:', len(quedan), quedan[:4])
    post = HERR_POST.get(slug, 'blog')
    head = ('<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{titulo} | Yinet Jiménez</title><meta name="robots" content="noindex,follow"><link rel="canonical" href="https://yinetjimenez.com/{post}">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Inter+Tight:wght@500;600;700&display=swap" rel="stylesheet">'
            f'<style>{SCALA_CSS}\n{css_pag}\n{TEMA}</style><base target="_top"></head>')
    open(OUT + f'herramienta-{slug}.html', 'w', encoding='utf-8').write(head + '<body>' + cuerpo + PUENTE % slug + '</body></html>')

HERRAMIENTAS = {'calculadora-de-precios': 'Calculadora de precios', 'calculadora-de-hora-clinica': 'Calculadora de hora clínica',
                'calculadora-para-clinicas': 'Calculadora de pacientes para clínicas', 'contrato-de-colaboracion-con-influencers': 'Contrato con influencers'}

def iframe(slug, alto=900):
    return (f'<div class="hz"><iframe src="herramienta-{slug}.html" title="{HERRAMIENTAS[slug]}" loading="lazy" data-hz="{slug}" '
            f'style="width:100%;height:{alto}px;border:0;display:block"></iframe></div>')

HZ_JS = '''<script>addEventListener("message",function(e){var d=e.data;if(!d||!d.hz)return;var f=document.querySelector('iframe[data-hz="'+d.hz+'"]');if(!f)return;
if(d.h)f.style.height=d.h+"px";if(d.top){var y=f.getBoundingClientRect().top+scrollY-90;if(f.getBoundingClientRect().top<0)scrollTo({top:y,behavior:"smooth"})}});</script>'''

for _s, _t in HERRAMIENTAS.items(): portar(_s, _t)
print('herramientas ok', len(HERRAMIENTAS))

# ---------------- mini herramientas dentro del post (calculadoras y listas) ----------------
# En el .txt: "!widget nombre" (archivo widgets/nombre.html) o "!lista Título|punto;punto;punto"
# Motor: inputs con data-k="nombre" y salidas con data-f="fórmula" (usa los nombres) y data-fmt="din|num|pct|x"
WG_CSS = '''
.wg{margin:30px 0 36px;padding:26px;border:1px solid var(--rule);border-radius:26px;background:#fff;box-shadow:0 1px 2px rgba(20,17,15,.04),0 24px 48px -34px rgba(20,17,15,.4)}
.wg .wg-t{display:flex;align-items:center;gap:10px;margin:0 0 4px;font:600 13px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--acc2)}
.ap .wg h3{margin:0 0 6px;font-size:24px}
.wg>p{font-size:16px;color:var(--gray);margin:0 0 18px}
.wg-in{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 14px}
.wg-in label{display:flex;flex-direction:column;gap:6px;font-size:14.5px;line-height:1.3;color:var(--ink);font-weight:500}
.wg-in label small{color:var(--gray);font-weight:400;font-size:13px}
.wg input[type=number],.wg input[type=text],.wg textarea,.wg select{font:500 17px "Inter",sans-serif;padding:12px 14px;border:1px solid var(--rule);border-radius:14px;background:#fff;color:var(--ink);width:100%;box-sizing:border-box}
.wg input:focus,.wg textarea:focus,.wg select:focus{outline:2px solid #E8A27F;border-color:transparent}
.wg-out{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin-top:18px}
.wg-out:has(>div:nth-child(4)){grid-template-columns:repeat(2,minmax(0,1fr))}
.wg-out:has(>div:nth-child(5):last-child)>div:first-child{grid-column:1/-1}
.wg-out div{background:#FBF2EC;border-radius:18px;padding:16px 18px}
.wg-out div.hi{background:var(--ink);color:#fff}
.wg-out b{display:block;font:600 clamp(26px,3vw,34px)/1.05 "Inter Tight",sans-serif;letter-spacing:-.04em;color:var(--ink);margin-bottom:6px}
.wg-out div.hi b{color:#E8A27F}
.wg-out span{display:block;font-size:13.5px;line-height:1.35;color:var(--gray)}
.wg-out div.hi span{color:rgba(255,255,255,.72)}
.wg-msg{margin:14px 0 0;padding:14px 16px;border-radius:16px;background:var(--soft);font-size:15.5px;line-height:1.45}
.wg-bar{display:flex;flex-direction:column;gap:8px;margin-top:18px}
.wg-bar div{display:flex;align-items:center;gap:12px;font-size:14px}
.wg-bar i{display:block;height:34px;border-radius:10px;background:linear-gradient(90deg,#B5532B,#E8A27F);min-width:8px;transition:width .5s}
.wg-bar em{font-style:normal;white-space:nowrap;color:var(--ink);font-weight:600}
.wg-ck{list-style:none;margin:0;padding:0 !important;display:flex;flex-direction:column;gap:8px !important}
.wg-ck li{padding:0 !important}
.wg-ck li::before{display:none}
.wg-ck label{display:flex;gap:12px;align-items:flex-start;padding:12px 14px;border:1px solid var(--rule);border-radius:14px;cursor:pointer;font-size:16.5px;line-height:1.4;transition:background .25s,border-color .25s}
.wg-ck input{flex:none;width:20px;height:20px;margin-top:2px;accent-color:#B5532B}
.wg-ck label:has(input:checked){background:#FBF2EC;border-color:#EED9CC}
.wg-pr{display:flex;align-items:center;gap:12px;margin:0 0 14px;font-size:14px;color:var(--gray)}
.wg-pr span{flex:1;height:8px;border-radius:9px;background:var(--soft);overflow:hidden}
.wg-pr span i{display:block;height:100%;width:0;background:#B5532B;transition:width .4s}
.wg-bt{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.wg-bt button{font:600 15px "Inter",sans-serif;padding:11px 18px;border-radius:999px;border:1px solid var(--rule);background:#fff;color:var(--ink);cursor:pointer}
.wg-bt button.pr{background:var(--ink);color:#fff;border-color:var(--ink)}
.wg textarea{min-height:76px;resize:vertical;line-height:1.45;font-size:16px}
.wg-q{display:flex;flex-direction:column;gap:14px}
.wg-q fieldset{border:0;margin:0;padding:0}
.wg-q legend{font-weight:600;color:var(--ink);font-size:16.5px;margin-bottom:8px}
.wg-q .op{display:flex;flex-wrap:wrap;gap:8px}
.wg-q .op label{display:flex;align-items:center;gap:8px;padding:9px 14px;border:1px solid var(--rule);border-radius:999px;font-size:15px;cursor:pointer}
.wg-q .op label:has(input:checked){background:var(--ink);color:#fff;border-color:var(--ink)}
.wg-q .op input{position:absolute;opacity:0;pointer-events:none}
@media(max-width:620px){.wg{padding:20px 16px;border-radius:22px}.wg-in{grid-template-columns:1fr}}
@media print{body *{visibility:hidden}.wg.imprimir,.wg.imprimir *{visibility:visible}.wg.imprimir{position:absolute;left:0;top:0;width:100%;box-shadow:none;border:0}.wg-bt{display:none}}
'''

WG_JS = '''<script>(function(){
function n(v){v=parseFloat(String(v).replace(/[^0-9.,-]/g,"").replace(/,/g,""));return isFinite(v)?v:0}
var F={din:function(v){return"$"+Math.round(v).toLocaleString("es-MX")},num:function(v){return Math.round(v).toLocaleString("es-MX")},
dec:function(v){return (Math.round(v*10)/10).toLocaleString("es-MX")},pct:function(v){return (Math.round(v*10)/10).toLocaleString("es-MX")+" %"},x:function(v){return (Math.round(v*10)/10).toLocaleString("es-MX")+"x"}};
document.querySelectorAll(".wg[data-calc]").forEach(function(w){
 var ins=w.querySelectorAll("[data-k]");
 function run(){var V={};ins.forEach(function(i){V[i.dataset.k]=n(i.value)});
  var ks=Object.keys(V);
  w.querySelectorAll("[data-f]").forEach(function(o){var r;try{r=Function.apply(null,ks.concat("return ("+o.dataset.f+")")).apply(null,ks.map(function(k){return V[k]}))}catch(e){r=0}
   if(o.dataset.w!=null){o.style.width=Math.max(2,Math.min(100,r))+"%";return}
   if(o.dataset.t!=null){o.textContent=r;return}
   o.textContent=(!isFinite(r)||isNaN(r))?"—":(F[o.dataset.fmt||"num"])(r)})}
 ins.forEach(function(i){i.addEventListener("input",run)});run()});
document.querySelectorAll(".wg[data-lista]").forEach(function(w){
 var K="wg-"+w.dataset.lista,cs=w.querySelectorAll("input[type=checkbox]"),pr=w.querySelector(".wg-pr i"),tx=w.querySelector(".wg-pr b"),g={};
 try{g=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){}
 function up(){var c=0;cs.forEach(function(x,j){if(x.checked)c++;g[j]=x.checked});pr.style.width=(100*c/cs.length)+"%";tx.textContent=c+" de "+cs.length;try{localStorage.setItem(K,JSON.stringify(g))}catch(e){}}
 cs.forEach(function(x,j){x.checked=!!g[j];x.addEventListener("change",up)});up()});
document.querySelectorAll(".wg [data-imprimir]").forEach(function(b){b.onclick=function(){var w=b.closest(".wg");w.classList.add("imprimir");print();setTimeout(function(){w.classList.remove("imprimir")},500)}});
document.querySelectorAll(".wg [data-copiar]").forEach(function(b){b.onclick=function(){var w=b.closest(".wg"),t=[];w.querySelectorAll("[data-c]").forEach(function(x){t.push(x.dataset.c+": "+(x.value||"—"))});
 try{navigator.clipboard.writeText(t.join("\\n"));b.textContent="Copiado"}catch(e){}}});
document.querySelectorAll(".wg [data-guardar]").forEach(function(b){var w=b.closest(".wg"),K="wg-"+w.dataset.plantilla,g={};try{g=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){}
 w.querySelectorAll("[data-c]").forEach(function(x){if(g[x.dataset.c])x.value=g[x.dataset.c];x.addEventListener("input",function(){g[x.dataset.c]=x.value;try{localStorage.setItem(K,JSON.stringify(g))}catch(e){}})})});
})();</script>'''

def lista(spec):
    t, items = spec.split('|', 1)
    import hashlib
    k = hashlib.md5(spec.encode()).hexdigest()[:8]
    lis = ''.join(f'<li><label><input type="checkbox"><span>{inl(x.strip())}</span></label></li>' for x in items.split(';') if x.strip())
    return (f'<div class="wg" data-lista="{k}"><p class="wg-t">Lista para revisar</p><h3>{t}</h3>'
            f'<div class="wg-pr"><span><i></i></span><b>0</b></div><ul class="wg-ck">{lis}</ul></div>')

def widget(nombre):
    return open(B + 'sitio/widgets/' + nombre + '.html', encoding='utf-8').read()

def prompts(spec):
    # !prompts Título|Etiqueta::texto del prompt;;Etiqueta::texto
    t, items = spec.split('|', 1)
    cards = ''
    for it in items.split(';;'):
        if '::' not in it: continue
        et, tx = it.split('::', 1)
        cards += (f'<div class="wg-pm"><small>{et.strip()}</small><p>{H.escape(tx.strip())}</p>'
                  f'<button type="button" data-pm>Copiar instrucción</button></div>')
    return f'<div class="wg wg-pms"><p class="wg-t">Instrucciones listas para copiar</p><h3>{t}</h3><p>Cópialas, pégalas en Claude y cambia lo que está entre corchetes.</p><div class="wg-pmg">{cards}</div></div>'

WG_CSS += '''
.wg-pmg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.wg-pm{display:flex;flex-direction:column;gap:10px;padding:18px;border:1px solid var(--rule);border-radius:18px;background:#fff}
.wg-pm small{font:600 11px/1.3 "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#8C4A2F}
.wg-pm p{margin:0 !important;font:400 14.5px/1.55 "JetBrains Mono",ui-monospace,monospace;color:#2b2b2e;white-space:pre-wrap;flex:1}
.wg-pm button,.wg-cp{align-self:flex-start;font:600 13.5px "Inter",sans-serif;padding:9px 15px;border-radius:999px;border:1px solid var(--ink);background:#fff;color:var(--ink);cursor:pointer;transition:background .2s,color .2s}
.wg-pm button:hover,.wg-cp:hover{background:var(--ink);color:#fff}
.wg-out-tx{margin-top:16px;padding:18px;border-radius:16px;background:#14110F;color:#F3EDE8;font:400 14.5px/1.6 "JetBrains Mono",monospace;white-space:pre-wrap;min-height:80px}
@media(max-width:620px){.wg-pmg{grid-template-columns:1fr}}
'''
WG_JS = WG_JS.replace('})();</script>', '''document.querySelectorAll("[data-pm]").forEach(function(b){b.onclick=function(){var t=b.parentNode.querySelector("p").textContent;try{navigator.clipboard.writeText(t);b.textContent="Copiada ✓";setTimeout(function(){b.textContent="Copiar instrucción"},1800)}catch(e){}}});
document.querySelectorAll(".wg[data-arma]").forEach(function(w){var o=w.querySelector(".wg-out-tx"),fs=w.querySelectorAll("[data-p]");function up(){var t=[];fs.forEach(function(f){if(f.value.trim())t.push(f.dataset.p+f.value.trim())});o.textContent=t.length?t.join("\\n\\n"):"Llena los campos y aquí se arma tu instrucción."}
fs.forEach(function(f){f.addEventListener("input",up)});up();var c=w.querySelector(".wg-cp");if(c)c.onclick=function(){try{navigator.clipboard.writeText(o.textContent);c.textContent="Copiada ✓"}catch(e){}}});
document.querySelectorAll(".wg[data-quiz]").forEach(function(w){var r=w.querySelector(".wg-msg"),T=JSON.parse(w.dataset.quiz);function f(){var s=0;w.querySelectorAll("input:checked").forEach(function(i){s+=+i.value});var k=0;T.forEach(function(x,j){if(s>=x[0])k=j});r.innerHTML=T[k][1]}w.addEventListener("change",f);f()});
})();</script>''', 1)

def quiz(titulo, preguntas, resultados, etiqueta='Diagnóstico rápido'):
    # preguntas: [(texto, [(opción, puntos), ...]), ...]; resultados: [(puntaje_mínimo, html), ...] en orden creciente
    import json as _j, hashlib
    k = hashlib.md5(titulo.encode()).hexdigest()[:6]
    fs = ''
    for i, (q, ops) in enumerate(preguntas):
        o = ''.join(f'<label><input type="radio" name="q{k}{i}" value="{p}"{" checked" if j == 0 else ""}>{t}</label>' for j, (t, p) in enumerate(ops))
        fs += f'<fieldset><legend>{q}</legend><div class="op">{o}</div></fieldset>'
    return (f'<div class="wg" data-quiz=\'{H.escape(_j.dumps(resultados, ensure_ascii=False), quote=True)}\'><p class="wg-t">{etiqueta}</p><h3>{titulo}</h3>'
            f'<p>Marca lo que se parece a tu negocio. El resultado cambia solo.</p><div class="wg-q">{fs}</div><p class="wg-msg"></p></div>')
