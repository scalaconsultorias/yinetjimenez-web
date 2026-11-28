# Página de posicionamiento SEO + Eventia ampliado (panel y portal en vivo). Se ejecuta después de disenos.py
import json as _j

SEO_CSS = '''
/* SEO */
.x-org{width:min(760px,100%);margin:48px auto 0;background:#fff;border:1px solid var(--rule);border-radius:26px;padding:22px;text-align:left;box-shadow:0 30px 60px -40px rgba(20,17,15,.3)}
.x-org .q{display:flex;align-items:center;gap:10px;border:1px solid var(--rule);border-radius:999px;padding:12px 18px;font-size:16px;color:var(--ink)}
.x-org .q svg{width:18px;height:18px;color:var(--gray)}
.x-org .q span::after{content:"";display:inline-block;width:2px;height:1.1em;background:var(--acc2);margin-left:3px;vertical-align:-3px;animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.x-map{display:grid;grid-template-columns:1.1fr 1fr;gap:12px;margin:16px 0}
.x-map .m{border-radius:16px;min-height:150px;background:linear-gradient(135deg,#EEF3EC,#E6EEF5);position:relative;overflow:hidden}
.x-map .m::before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.7) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.7) 2px,transparent 2px);background-size:38px 38px;transform:rotate(-8deg) scale(1.3)}
.x-map .m i{position:absolute;width:16px;height:16px;border-radius:50% 50% 50% 0;rotate:-45deg;background:#9AA0A6}
.x-map .m i.y{background:var(--acc2);width:22px;height:22px;animation:pin 1.6s ease-in-out infinite}
@keyframes pin{50%{translate:0 -6px}}
.x-map ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}
.x-map li{border:1px solid var(--rule);border-radius:12px;padding:9px 12px;font-size:13.5px;color:var(--gray)}
.x-map li b{display:block;color:var(--ink);font-size:14.5px}
.x-map li.y{border-color:var(--acc2);background:var(--tint)}
.x-map li.y b::after{content:"Tu empresa";font:500 10.5px "JetBrains Mono",monospace;letter-spacing:.06em;text-transform:uppercase;color:#fff;background:var(--acc2);border-radius:999px;padding:2px 8px;margin-left:8px;vertical-align:2px}
.x-sr{display:flex;flex-direction:column;gap:10px}
.x-sr div{border-radius:14px;padding:12px 14px;border:1px solid transparent}
.x-sr small{display:block;font-size:12.5px;color:#1E6B3A}
.x-sr b{display:block;font:500 18px "Inter",sans-serif;color:#1A0DAB;margin:2px 0}
.x-sr p{margin:0;font-size:14px;color:var(--gray);line-height:1.45}
.x-sr .y{border-color:var(--acc2);background:var(--tint);animation:subir 1.2s cubic-bezier(.2,.7,.2,1) both;animation-timeline:view();animation-range:entry 10% cover 40%}
.x-sr .y em{float:right;font:500 11px "JetBrains Mono",monospace;letter-spacing:.06em;text-transform:uppercase;font-style:normal;color:var(--acc2)}
@keyframes subir{from{transform:translateY(120px);opacity:.3}to{transform:none;opacity:1}}
.x-sr .o{opacity:.55}
.x-pos{display:flex;align-items:flex-end;gap:8px;height:120px;margin-top:18px;padding-top:10px;border-top:1px dashed var(--rule)}
.x-pos i{flex:1;border-radius:8px 8px 3px 3px;background:linear-gradient(180deg,var(--acc2),var(--acc));transform-origin:bottom;animation:crecer 1s cubic-bezier(.2,.7,.2,1) both;animation-timeline:view();animation-range:entry 0% cover 35%}
@keyframes crecer{from{transform:scaleY(.05)}}
.x-pos-l{display:flex;justify-content:space-between;font:500 11.5px "JetBrains Mono",monospace;color:var(--gray);margin-top:6px}
.x-kw{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;width:min(1000px,100%);margin:40px auto 0}
.x-kw span{font:500 16px "Inter",sans-serif;background:#fff;border:1px solid var(--rule);border-radius:999px;padding:10px 18px;color:var(--ink);animation:heavy linear both;animation-timeline:view();animation-range:entry 0% cover 25%;transition:background .25s,color .25s,translate .25s}
.x-kw span:hover{background:var(--ink);color:#fff;translate:0 -3px}
.x-kw span.b{font-size:19px;font-weight:600;border-color:var(--acc2);color:var(--acc2)}
.x-cs2{display:grid;grid-template-columns:1.1fr 1fr;gap:28px;align-items:center;width:min(1080px,100%);margin:44px auto 0;text-align:left}
.x-cs2 figure{margin:0;border-radius:22px;overflow:hidden;border:1px solid var(--rule);box-shadow:0 40px 70px -40px rgba(20,17,15,.45);transition:transform .6s}
.x-cs2 figure:hover{transform:perspective(1200px) rotateY(-4deg) rotateX(2deg)}
.x-cs2 figure img{display:block;width:100%;height:auto}
.x-cs2 ul{list-style:none;margin:18px 0 0;padding:0;display:flex;flex-direction:column;gap:10px}
.x-cs2 li{display:flex;gap:12px;align-items:flex-start;font-size:17px;line-height:1.45}
.x-cs2 li svg{flex:none;width:22px;height:22px;color:var(--acc2);margin-top:2px}
.x-cs2 .tg{font:500 12px "JetBrains Mono",monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--acc2)}
.ap .x-cs2 h3{font:600 clamp(26px,3vw,36px)/1.1 "Inter Tight",sans-serif;letter-spacing:-0.035em;margin:10px 0 0;text-wrap:balance}
.x-cs2 a{display:inline-block;margin-top:18px;color:var(--acc2);font-weight:600;text-decoration:none}
@media (max-width:734px){.x-map{grid-template-columns:1fr}.x-map .m{min-height:120px}.x-cs2{grid-template-columns:minmax(0,1fr)}.x-kw span{font-size:14.5px;padding:8px 14px}.x-kw span.b{font-size:16px}}

/* Eventia en vivo */
.ev-sw{display:inline-flex;gap:4px;background:#fff;border:1px solid var(--rule);border-radius:999px;padding:5px;margin:34px auto 0}
.ev-sw button{font:600 15px "Inter",sans-serif;border:0;background:none;border-radius:999px;padding:11px 20px;cursor:pointer;color:var(--gray);transition:background .3s,color .3s}
.ev-sw button[aria-selected="true"]{background:var(--ink);color:#fff}
.ev-st{width:min(1180px,100%);margin:22px auto 0;position:relative;text-align:left}
.ev-v{display:none;animation:evin .6s cubic-bezier(.2,.7,.2,1)}
.ev-v.on{display:block}
@keyframes evin{from{opacity:0;transform:translateY(16px) scale(.99)}}
.ev-live{position:absolute;top:-14px;right:14px;z-index:3;display:inline-flex;align-items:center;gap:8px;font:600 12px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;background:#fff;border:1px solid var(--rule);border-radius:999px;padding:6px 12px;color:#1E8E3E;box-shadow:0 10px 20px -12px rgba(0,0,0,.3)}
.ev-live i{width:8px;height:8px;border-radius:50%;background:#1E8E3E;animation:pulso 1.4s infinite}
@keyframes pulso{0%{box-shadow:0 0 0 0 rgba(30,142,62,.5)}100%{box-shadow:0 0 0 10px rgba(30,142,62,0)}}
/* panel (hoja) */
.sh{border-radius:18px;overflow:hidden;border:1px solid #DADCE0;background:#F4F1EA;box-shadow:0 50px 90px -50px rgba(20,17,15,.55);font-family:"Inter",sans-serif}
.sh-top{display:flex;align-items:center;gap:10px;background:#fff;padding:10px 14px;border-bottom:1px solid #E5E5EA;font-size:13px;color:#3C4043}
.sh-top b{font-weight:600;color:#202124}
.sh-top .ic{width:22px;height:22px;border-radius:5px;background:#0F9D58;flex:none}
.sh-top span{margin-left:auto;font-size:12px;color:#5F6368}
.sh-h{background:#1C2E4A;color:#fff;padding:16px 20px;display:flex;flex-wrap:wrap;align-items:center;gap:14px}
.sh-h h4{margin:0;font:800 clamp(20px,2.4vw,28px) "Inter Tight",sans-serif;letter-spacing:-0.02em}
.sh-h .lg{display:inline-flex;align-items:center;gap:8px;font:700 22px "Inter Tight",sans-serif}
.sh-h .lg i{width:26px;height:26px;border-radius:7px;background:#F2B93B;display:inline-block}
.sh-h .pdf{background:#1E8E3E;border-radius:6px;padding:8px 14px;font:600 13px "Inter",sans-serif}
.sh-h .sel{margin-left:auto;display:flex;gap:6px}
.sh-h .sel b{background:#F2B93B;color:#1C2E4A;border-radius:4px;padding:7px 14px;font-size:13px}
.sh-h .sel b.g{background:#C9C6BF;color:#7A776F}
.sh-nav{display:flex;flex-wrap:wrap;gap:4px 18px;padding:10px 20px;background:#fff;border-bottom:2px solid #E5E1D8;font-size:12.5px}
.sh-nav span{color:#1C2E4A;text-decoration:underline;font-weight:600}
.sh-b{padding:18px 20px;display:grid;gap:14px}
.sh-k{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:#E5E1D8;border:1px solid #E5E1D8}
.sh-k div{background:#fff;padding:12px 14px;border-top:3px solid var(--c,#1C2E4A)}
.sh-k small{display:block;font:700 10.5px "Inter",sans-serif;letter-spacing:.04em;text-transform:uppercase;color:#5F6368}
.sh-k b{display:block;font:800 clamp(22px,2.4vw,30px) "Inter Tight",sans-serif;color:var(--c,#1C2E4A);margin:6px 0 4px;font-variant-numeric:tabular-nums}
.sh-k p{margin:0;font-size:11.5px;color:#80868B}
.sh-k .bar{height:7px;background:#ECEAE4;border-radius:2px;margin-top:6px;overflow:hidden}
.sh-k .bar i{display:block;height:100%;width:var(--w);background:#1C2E4A;animation:llenar 1.6s cubic-bezier(.2,.7,.2,1) both}
@keyframes llenar{from{width:0}}
.sh-t{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:#E5E1D8;border:1px solid #E5E1D8;font-size:13px}
.sh-t div{background:#fff;padding:9px 12px;font-weight:700;color:#1C2E4A}
.sh-t div small{display:block;font-weight:400;font-size:11px;color:#80868B}
.sh-c{display:grid;grid-template-columns:1.2fr 1fr;gap:14px}
.sh-c>div{background:#fff;border:1px solid #E5E1D8;padding:14px}
.sh-c h5{margin:0 0 10px;font:600 13.5px "Inter",sans-serif;color:#202124}
.sh-bars{display:flex;align-items:flex-end;gap:6px;height:150px;border-bottom:1px solid #E5E1D8;padding:0 4px}
.sh-bars i{flex:1;background:#F2B93B;border-radius:2px 2px 0 0;height:var(--h);transform-origin:bottom;animation:crecer 1.2s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d)}
.sh-bars i.c{background:#1C2E4A}
.sh-ml{display:flex;gap:6px;padding:4px 4px 0;font-size:9.5px;color:#80868B}
.sh-ml span{flex:1;text-align:center}
.sh-don{display:flex;align-items:center;gap:16px}
.sh-don svg{width:140px;height:140px;flex:none}
.sh-don circle.s{animation:dib 1.6s cubic-bezier(.2,.7,.2,1) both}
@keyframes dib{from{stroke-dasharray:0 400}}
.sh-don ul{list-style:none;margin:0;padding:0;font-size:12px;color:#3C4043;display:flex;flex-direction:column;gap:5px}
.sh-don li i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px}
.sh-tabs{display:flex;gap:2px;overflow:hidden;background:#fff;border-top:1px solid #DADCE0;padding:0 8px;font:600 11.5px "Inter",sans-serif;color:#3C4043;white-space:nowrap}
.sh-tabs span{padding:9px 12px}
.sh-tabs span.on{color:#1A73E8;background:#E8F0FE;border-bottom:2px solid #1A73E8}
/* portal */
.pt{border-radius:18px;overflow:hidden;border:1px solid #E5E1D8;background:#FBF8F3;display:grid;grid-template-columns:210px minmax(0,1fr);box-shadow:0 50px 90px -50px rgba(20,17,15,.55);font-family:"Inter",sans-serif;color:#1D1D1F}
.pt-s{background:#F3EFE8;padding:20px 14px;display:flex;flex-direction:column;gap:3px;font-size:14px}
.pt-s .lo{font:500 22px Georgia,serif;letter-spacing:.02em;margin:0 6px}
.pt-s .lo small{display:block;font:500 8.5px "Inter",sans-serif;letter-spacing:.18em;text-transform:uppercase;color:#8A7F72;margin-top:2px}
.pt-s h6{margin:18px 6px 6px;font:600 10px "Inter",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#8A7F72}
.pt-s a{display:flex;align-items:center;gap:10px;padding:9px 10px;border-radius:8px;color:#3A342E;text-decoration:none}
.pt-s a i{width:22px;height:22px;border-radius:6px;background:#E9E1D5;flex:none}
.pt-s a.on{background:#fff;border-left:3px solid #B5532B}
.pt-m{padding:22px 24px;min-width:0}
.pt-hd{display:flex;flex-wrap:wrap;align-items:flex-end;gap:12px;border-bottom:1px solid #E5E1D8;padding-bottom:16px}
.pt-hd small{display:block;font:600 10.5px "Inter",sans-serif;letter-spacing:.18em;text-transform:uppercase;color:#6E6E73}
.pt-hd h4{margin:6px 0 0;font:400 clamp(26px,3vw,40px) Georgia,serif;letter-spacing:-0.01em}
.pt-hd h4 em{font-style:italic}
.pt-hd .bt{margin-left:auto;display:flex;gap:8px}
.pt-hd .bt span{font:600 10.5px "Inter",sans-serif;letter-spacing:.14em;text-transform:uppercase;border:1px solid #D9D2C7;padding:11px 14px;background:#fff}
.pt-hd .bt span.k{background:#111;color:#fff;border-color:#111}
.pt-k{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:16px 0}
.pt-k div{background:#fff;border:1px solid #E5E1D8;border-top:3px solid var(--c);padding:14px}
.pt-k div.n{background:#F6E9E1}
.pt-k small{display:block;font:600 9.5px "Inter",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#6E6E73}
.pt-k b{display:block;font:400 clamp(22px,2.4vw,30px) Georgia,serif;margin:8px 0 4px;font-variant-numeric:tabular-nums}
.pt-k p{margin:0;font-size:12px;color:#6E6E73}
.pt-g{display:grid;grid-template-columns:1.6fr 1fr;gap:12px}
.pt-g>div{background:#fff;border:1px solid #E5E1D8;min-width:0}
.pt-g h5{margin:0;padding:14px 16px;font:400 20px Georgia,serif;border-bottom:1px solid #EFEAE2;display:flex;justify-content:space-between;align-items:baseline;gap:10px}
.pt-g h5 small{font:400 11px "Inter",sans-serif;color:#6E6E73}
.pt-r{display:grid;grid-template-columns:92px minmax(0,1fr) 74px 92px;gap:10px;align-items:center;padding:11px 16px;border-bottom:1px solid #F2EEE7;font-size:13px;animation:fila .7s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d)}
@keyframes fila{from{opacity:0;transform:translateX(-14px)}}
.pt-r .f{background:#F2D9A0;padding:3px 7px;font-size:11.5px;justify-self:start}
.pt-r b{font-weight:500;display:block}
.pt-r small{color:#8A7F72;font-size:11.5px}
.pt-r .t{font:600 9.5px "Inter",sans-serif;letter-spacing:.1em;text-transform:uppercase;border:1px solid #C9B8B8;color:#8C3B4B;padding:4px 6px;text-align:center}
.pt-r .e{font-size:11.5px;text-align:right}
.pt-r .e span{display:inline-block;border-radius:999px;padding:3px 9px;background:#F6E9C9;color:#8A5A00;margin-bottom:3px}
.pt-r .e span.ok{background:#E2F0E3;color:#1E6B3A}
.pt-r.nw{background:#FFF8E6}
.pt-a{display:flex;gap:12px;align-items:center;padding:11px 16px;border-bottom:1px solid #F2EEE7;font-size:13px}
.pt-a .d{width:46px;flex:none;text-align:center;background:#F6E9E1;border-radius:6px;padding:5px 0;font:400 20px Georgia,serif;color:#B5532B;line-height:1}
.pt-a .d small{display:block;font:600 8.5px "Inter",sans-serif;letter-spacing:.12em;text-transform:uppercase;margin-top:3px}
.pt-a b{font-weight:500;display:block}
.pt-a small{color:#8A7F72;font-size:11.5px}
.pt-a em{margin-left:auto;font-style:normal;font-size:11px;background:#FBEFE3;color:#B5532B;border-radius:999px;padding:3px 9px;white-space:nowrap}
.ev-toast{position:absolute;right:18px;bottom:18px;z-index:4;display:flex;gap:12px;align-items:center;background:#1D1D1F;color:#fff;border-radius:16px;padding:12px 16px;box-shadow:0 20px 40px -16px rgba(0,0,0,.5);font-size:14px;max-width:320px;opacity:0;transform:translateY(16px);transition:opacity .4s,transform .4s}
.ev-toast.on{opacity:1;transform:none}
.ev-toast i{flex:none;width:34px;height:34px;border-radius:10px;background:#E8A27F;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:17px}
.ev-toast small{display:block;color:rgba(255,255,255,.6);font-size:12px}
.ev-all{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;width:min(1180px,100%);margin:40px auto 0;text-align:left}
.ev-all>div{background:#fff;border:1px solid var(--rule);border-radius:22px;padding:22px;animation:heavy linear both;animation-timeline:view();animation-range:entry 0% cover 25%}
.ev-all .tg{font:500 11.5px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--acc2)}
.ap .ev-all h3{font:600 21px/1.2 "Inter Tight",sans-serif;letter-spacing:-0.02em;margin:8px 0 10px}
.ev-all ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:7px;font-size:15px;color:var(--gray);line-height:1.4}
.ev-all li{padding-left:18px;position:relative}
.ev-all li::before{content:"";position:absolute;left:2px;top:.55em;width:7px;height:7px;border-radius:50%;background:var(--acc2)}
@media (max-width:900px){.ev-all{grid-template-columns:1fr 1fr}.sh-k,.sh-t,.pt-k{grid-template-columns:1fr 1fr}.sh-c,.pt-g{grid-template-columns:minmax(0,1fr)}.pt{grid-template-columns:minmax(0,1fr)}.pt-s{display:none}}
@media (max-width:734px){.ev-all{grid-template-columns:minmax(0,1fr)}.ev-sw button{padding:10px 14px;font-size:14px}.pt-hd .bt{display:none}.pt-r{grid-template-columns:76px minmax(0,1fr) 84px;font-size:12.5px}.pt-r .t{display:none}.sh-h .sel{margin-left:0}.sh-nav{display:none}.sh-don svg{width:110px;height:110px}.ev-toast{left:12px;right:12px;bottom:12px;max-width:none}.pt-m{padding:16px}.sh-b{padding:12px}}
'''
EXTRA += SEO_CSS

def e_seo(p, d):
    pos = [18, 26, 31, 40, 47, 58, 66, 74, 83, 92]
    barras = ''.join(f'<i style="height:{h}%"></i>' for h in pos)
    return f'''<section class="scr light tech"><p class="mono-l rv"><i></i>Resultados orgánicos</p><h2 class="rv">Del fondo de Google<br><span class="gt">a donde te ven.</span></h2>
<div class="x-org rv"><div class="q">{S("search")}<span>consultora de ventas cerca de mí</span></div>
<div class="x-map"><div class="m" aria-hidden="true"><i style="left:22%;top:30%"></i><i style="left:64%;top:58%"></i><i class="y" style="left:44%;top:40%"></i><i style="left:76%;top:24%"></i></div>
<ul><li class="y"><b>Tu empresa</b>4,9 ★ · Abierto · A 1,2 km</li><li><b>Competencia A</b>4,1 ★ · Cierra a las 18:00</li><li><b>Competencia B</b>3,8 ★ · A 4 km</li></ul></div>
<div class="x-sr"><div class="y"><em>1.º orgánico</em><small>tuempresa.com › servicio</small><b>Tu servicio en tu ciudad | Tu empresa</b><p>Lo que buscan, explicado claro. Casos reales, preguntas frecuentes y un siguiente paso.</p></div>
<div class="o"><small>competencia.com</small><b>Inicio · Competencia</b><p>Bienvenidos a nuestra página web…</p></div></div>
<div class="x-pos" aria-hidden="true">{barras}</div><div class="x-pos-l"><span>Mes 1</span><span>Clics orgánicos</span><span>Mes 10</span></div></div>
<p class="src">Ejemplo ilustrativo. Cada mes ves en Search Console tus consultas, clics y posiciones reales.</p></section>'''

def e_casoseo(p, d):
    hechos = [('search', 'Estudio de palabras clave con volumen real: descubrimos que «quinceañera» se busca mucho más que «XV años».'),
              ('layout', 'Una página por servicio y por tipo de evento, con URLs claras.'),
              ('msg', 'Blog de guías útiles para quien organiza su boda o sus XV, escritas con método.'),
              ('spark', 'Datos estructurados de negocio local, servicios y videos.'),
              ('mic', 'Videos y Shorts de YouTube optimizados con palabras clave.'),
              ('chart', 'Search Console y avisos push para medir quién llega y desde dónde.')]
    li = ''.join(f'<li>{S(i)}<span>{t}</span></li>' for i, t in hechos)
    return f'''<section class="scr"><p class="eye rv">Caso real</p><h2 class="rv">Una web que Google<br><span class="gt">entiende y recomienda.</span></h2>
<div class="x-cs2"><figure class="rv"><img src="img/web-drp.jpg" alt="Web de David Roche Photography"></figure>
<div class="rv"><span class="tg">David Roche Photography · fotografía de bodas y XV años</span><h3>Todo el SEO de su web, hecho con método y con IA.</h3><ul>{li}</ul>
<a href="https://davidrochephotography.mx" target="_blank" rel="noopener">Ver davidrochephotography.mx →</a></div></div></section>'''

def e_kw(p, d):
    ks = d.get('kws', [])
    sp = ''.join(f'<span class="{"b" if i % 4 == 0 else ""}">{k}</span>' for i, k in enumerate(ks))
    tit = d.get('kw_t', ('Lo que tu cliente', 'escribe en Google.'))
    return f'<section class="scr light tech"><p class="mono-l rv"><i></i>Búsquedas reales · Google Ads</p><h2 class="rv">{tit[0]}<br><span class="gt">{tit[1]}</span></h2><p class="sub rv">{d.get("kw_p", "Palabras con volumen de búsqueda, de tus estudios en el Planificador de Google Ads.")}</p><div class="x-kw">{sp}</div></section>'

ESP['seo'] = e_seo; ESP['casoseo'] = e_casoseo; ESP['kw'] = e_kw
DISENO['posicionamiento-seo'] = dict(hero='split', foto=('calle-montevideo.jpg', 1083, 742), incluye='lista', pasos='mov', reales=False, res_e='Lo que medimos', res_t=('Cada mes,', 'con números.'),
    mq=['Posicionamiento SEO', 'SEO local', 'Google Maps', 'Search Console', 'Palabras clave', 'Datos estructurados', 'Core Web Vitals', 'Blog que posiciona', 'YouTube SEO'],
    kws=['posicionamiento SEO', 'posicionamiento web en Google', 'agencia SEO', 'consultora SEO', 'SEO para empresas', 'SEO local', 'aparecer en Google', 'posicionamiento orgánico', 'SEO técnico', 'posicionar mi página web', 'aparecer en Google Maps', 'SEO para WordPress', 'SEO para Shopify', 'auditoría SEO'],
    kw_t=('Lo que buscan', 'las empresas como la tuya.'), kw_p='Búsquedas reales sobre posicionamiento. Yo las trabajo para ti, y las de tu negocio también.',
    orden=['seo', 'dolor', 'incluye', 'casoseo', 'kw', 'pasos', 'resultados', 'faq', 'cierre'])

# ---------- Eventia ampliado: panel + portal en vivo ----------
def _panel():
    meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
    alt = [38, 22, 30, 76, 18, 52, 26, 14, 34, 28, 88, 60]
    bars = ''.join(f'<i class="{"c" if i in (3, 10) else ""}" style="--h:{h}%;--d:{i*0.06:.2f}s"></i>' for i, h in enumerate(alt))
    ml = ''.join(f'<span>{m}</span>' for m in meses)
    seg = [('Meta', 34, '#1C2E4A'), ('Google', 22, '#F2B93B'), ('Recomendados', 14, '#1E8E3E'), ('Clientes', 12, '#C2410C'), ('Orgánico', 10, '#9C27B0'), ('Otros', 8, '#5B8DB8')]
    off = 0; arcs = ''; leg = ''
    for n, v, c in seg:
        L = v * 3.77
        arcs += f'<circle class="s" cx="70" cy="70" r="60" fill="none" stroke="{c}" stroke-width="22" stroke-dasharray="{L:.1f} 400" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 70 70)"/>'
        off += L; leg += f'<li><i style="background:{c}"></i>{n} · {v}%</li>'
    tabs = ''.join(f'<span class="{"on" if t == "PANEL" else ""}">{t}</span>' for t in ['PANEL', 'REGISTRAR', 'FLUJO DE CAJA', 'CALENDARIO PRO', 'CLIENTES', 'ENTREGAS', 'GASTOS POR EVENTO', 'INVERSIÓN MARKETING', 'AVISOS PUSH'])
    return f'''<div class="sh"><div class="sh-top"><i class="ic"></i><b>Eventia · Control de eventos y finanzas</b><span>Menús: Eventia · Kommo · Avisos push</span></div>
<div class="sh-h"><h4>Panel de control</h4><span class="lg"><i></i>Eventia</span><span class="pdf">+ Cargar contrato PDF</span><div class="sel"><b>Anual</b><b class="g">Noviembre</b><b>2027</b></div></div>
<div class="sh-nav"><span>Calendario</span><span>Clientes y contratos</span><span>Gastos por evento</span><span>Producción</span><span>Gastos</span><span>Marketing</span><span>Registrar gasto o pago</span><span>Configuración</span></div>
<div class="sh-b"><div class="sh-k"><div><small>Eventos</small><b data-n="19">19</b><div class="bar"><i style="--w:46%"></i></div><p>Meta: 40</p></div><div style="--c:#1E8E3E"><small>Cobrado</small><b data-n="248600" data-m="1">$248,600</b><p>Lo ya cobrado del periodo</p></div><div style="--c:#C98A0B"><small>Por cobrar</small><b data-n="192300" data-m="1">$192,300</b><p>Saldo pendiente de los eventos</p></div><div style="--c:#C2410C"><small>Equipo y proveedores</small><b data-n="61200" data-m="1">$61,200</b><p>Pendiente de pagar al equipo</p></div></div>
<div class="sh-t"><div>Bodas · 12 eventos<small>12 con fecha apartada</small></div><div>XV años · 5 eventos<small>5 con fecha apartada</small></div><div>Sesiones · 1 evento<small>1 con fecha apartada</small></div><div>Otros · 1 evento<small>1 con fecha apartada</small></div></div>
<div class="sh-c"><div><h5>Cobrado y por cobrar · mes a mes</h5><div class="sh-bars">{bars}</div><div class="sh-ml">{ml}</div></div>
<div><h5>¿De dónde vienen los eventos? · venta por canal</h5><div class="sh-don"><svg viewBox="0 0 140 140" aria-hidden="true">{arcs}</svg><ul>{leg}</ul></div></div></div></div>
<div class="sh-tabs">{tabs}</div></div>'''

def _portal():
    filas = [('3 abr 2027', 'Sofía M. · XV años', 'Jardín Los Olivos', 'XV años', 'Parcial', 'Pagado $4,000 · falta $28,500', '$32,500'),
             ('30 ene 2027', 'Mariana y Diego', 'Hacienda San Gabriel', 'Boda', 'Parcial', 'Pagado $8,000 · falta $14,900', '$22,900'),
             ('21 dic 2026', 'Andrea y Luis', 'Ex Hacienda La Luz', 'Boda', 'Pagado total', 'Pagado $16,800', '$16,800'),
             ('10 ene 2027', 'Familia Ortiz · Bautizo', 'Salón Aurora', 'Evento', 'Parcial', 'Pagado $5,000 · falta $5,500', '$10,500'),
             ('28 ago 2027', 'Camila R. · XV años', 'Puerta del Bosque', 'XV años', 'Parcial', 'Pagado $11,000 · falta $11,400', '$22,400')]
    rows = ''.join(f'<div class="pt-r" style="--d:{0.15*i:.2f}s"><span class="f">{f}</span><div><b>{c}</b><small>{l}</small></div><span class="t">{t}</span><div class="e"><span class="{"ok" if e == "Pagado total" else ""}">{e}</span><br><small>{x}</small></div></div>' for i, (f, c, l, t, e, x, tot) in enumerate(filas))
    ag = [('29', 'nov', 'Paola y Jorge', 'sábado · Boda · Jardín Los Olivos', 'Mañana'), ('2', 'dic', 'Valeria · Sesión', 'martes · Sesión · Centro histórico', 'En 4 días'),
          ('4', 'dic', 'Ximena · XV años', 'jueves · XV años · Salón Aurora', 'En 6 días'), ('6', 'dic', 'Ana y Rodrigo', 'sábado · Boda · Hacienda San Gabriel', 'En 8 días')]
    agh = ''.join(f'<div class="pt-a"><span class="d">{d}<small>{m}</small></span><div><b>{n}</b><small>{s}</small></div><em>{e}</em></div>' for d, m, n, s, e in ag)
    menu = ''.join(f'<a class="{"on" if i == 0 else ""}"><i></i>{t}</a>' for i, t in enumerate(['Inicio', 'Contratos', 'Formularios', 'Ofertas', 'Precios 2027']))
    menu2 = ''.join(f'<a><i></i>{t}</a>' for t in ['Pendientes', 'Próximos eventos', 'Itinerarios'])
    return f'''<div class="pt"><aside class="pt-s"><div class="lo">Estudio<small>Portal del estudio</small></div><h6>Estudio</h6>{menu}<h6>Equipo</h6>{menu2}</aside>
<div class="pt-m"><div class="pt-hd"><div><small>Viernes · fecha de hoy</small><h4>Buenas noches, <em>David.</em></h4></div><div class="bt"><span>Contrato a mano</span><span class="k">Nuevo contrato +</span></div></div>
<div class="pt-k"><div style="--c:#C98A0B"><small>Contratos este mes</small><b data-n="7">7</b><p>apartados este mes · conectados a Eventia</p></div><div style="--c:#1E8E3E"><small>Contratado este mes</small><b data-n="128400" data-m="1">$128,400</b><p>MXN</p></div><div class="n" style="--c:#B5532B"><small>Próximo evento</small><b>29 nov</b><p>Paola y Jorge · Boda</p></div><div style="--c:#8C3B4B"><small>Ofertas activas</small><b data-n="2">2</b><p>Promociones vigentes</p></div></div>
<div class="pt-g"><div><h5>Contratos firmados <small>Desde Eventia · se actualiza solo</small></h5>{rows}</div><div><h5>Agenda <small>Próximos eventos</small></h5>{agh}</div></div></div></div>'''

def e_eventia_vivo(p, d):
    grupos = [('Panel en Google Sheets', 'El negocio en una pantalla', ['Eventos, cobrado, por cobrar y pagos al equipo', 'Vista anual o por mes, con metas', 'Cobrado contra por cobrar, mes a mes', 'Venta por canal: de dónde viene cada evento']),
              ('Finanzas', 'Números en regla', ['Flujo de caja: qué se puede gastar y qué no', 'Gastos por evento y ganancia real', 'Cuenta congelada para anticipos', 'Cargar contrato en PDF y que se registre solo']),
              ('Operación', 'Nada se olvida', ['Calendario con equipo asignado', 'Entregas a clientes con fecha y avance', 'Registro de trabajo del equipo', 'Inventario del estudio']),
              ('Portal web del estudio', 'Contratos y agenda en línea', ['Contratos digitales y contrato a mano', 'Formularios para clientes', 'Ofertas y precios del año', 'Agenda de próximos eventos e itinerarios']),
              ('Marketing', 'Cuánto cuesta cada cliente', ['Inversión en publicidad y retorno', 'Conexión con Kommo, el CRM de ventas', 'Avisos push de la web: suscriptores y clics', 'Origen de cada cliente, de la web al contrato']),
              ('Automatización', 'Trabaja mientras tú atiendes', ['Menús propios dentro de la hoja', 'Actualización diaria automática', 'Avisos de lo que requiere atención', 'Todo conectado: web, portal, CRM y panel'])]
    g = ''.join(f'<div><span class="tg">{a}</span><h3>{b}</h3><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div>' for a, b, li in grupos)
    return f'''<section class="scr light tech" style="padding-top:110px;padding-bottom:110px"><p class="mono-l rv"><i></i>En vivo · Caso Eventia</p>
<h2 class="rv">Un panel y un portal.<br><span class="gt">Todo el negocio, conectado.</span></h2>
<p class="sub rv" style="max-width:52ch">Eventia es el sistema de administración que diseñé para un estudio de fotografía y video: un panel de control en Google Sheets y un portal web donde el estudio firma contratos y ve su agenda. Míralo funcionando.</p>
<div class="ev-sw" role="tablist"><button role="tab" aria-selected="true" data-v="0">Panel de control</button><button role="tab" aria-selected="false" data-v="1">Portal del estudio</button></div>
<div class="ev-st rv"><span class="ev-live"><i></i>En vivo</span>
<div class="ev-v on">{_panel()}</div><div class="ev-v">{_portal()}</div>
<div class="ev-toast" aria-live="polite"><i>✓</i><div><b></b><small></small></div></div></div>
<p class="src">Réplica con nombres y números ficticios. <a href="eventia.html" style="color:var(--acc2)">Abrir el panel de muestra completo →</a></p></section>'''

EV_JS = '''<script>(function(){var s=document.querySelector('.ev-st');if(!s)return;
var bs=document.querySelectorAll('.ev-sw button'),vs=s.querySelectorAll('.ev-v'),cur=0,auto=true;
function fmt(n,m){return m?'$'+Math.round(n).toLocaleString('en-US'):Math.round(n)}
function contar(v){v.querySelectorAll('[data-n]').forEach(function(e){var t=+e.dataset.n,m=e.dataset.m,i=0,st=performance.now();function f(now){var p=Math.min(1,(now-st)/1400);e.textContent=fmt(t*(1-Math.pow(1-p,3)),m);if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)})}
function ver(i){cur=i;vs.forEach(function(v,k){v.classList.toggle('on',k===i)});bs.forEach(function(b,k){b.setAttribute('aria-selected',k===i)});contar(vs[i])}
bs.forEach(function(b){b.onclick=function(){auto=false;ver(+b.dataset.v)}});
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){contar(vs[cur]);io.disconnect()}})},{threshold:.3});io.observe(s);
setInterval(function(){if(auto&&s.getBoundingClientRect().top<innerHeight)ver(cur?0:1)},9000);
var ms=[['Contrato firmado','Boda · Hacienda San Gabriel · $22,900'],['Pago recibido','XV años · anticipo de $6,000'],['Nuevo cliente desde la web','Llegó por Google · formulario'],['Aviso push enviado','Promoción 2027 · 41 clics'],['Entrega lista','Galería de boda enviada al cliente']],k=0,t=s.querySelector('.ev-toast');
setInterval(function(){t.querySelector('b').textContent=ms[k][0];t.querySelector('small').textContent=ms[k][1];t.classList.add('on');setTimeout(function(){t.classList.remove('on')},3200);k=(k+1)%ms.length},4200);
})();</script>'''
JS += EV_JS

ESP['eventia'] = e_eventia_vivo
_kia = [k for k in mapa.get('consultora-ia-empresas', []) if not any(c in k for c in ('queretaro', 'celaya', 'leon', 'uruguay'))]
_fix = {'automatizacion': 'automatización', 'capacitacion': 'capacitación', 'consultoria': 'consultoría', 'ia': 'IA', 'whatsapp': 'WhatsApp'}
_kia = [' '.join(_fix.get(w, w) for w in k.split()) for k in _kia]
_kia = ['administración de empresas', 'software de administración', 'control financiero', 'tablero de control', 'flujo de caja', 'IA aplicada a negocios'] + _kia[:22]
DISENO['consultora-ia-empresas']['kws'] = _kia
DISENO['consultora-ia-empresas']['kw_t'] = ('Lo que buscan', 'las empresas hoy.')
DISENO['consultora-ia-empresas']['kw_p'] = 'Búsquedas reales de tus estudios en el Planificador de Google Ads. Yo lo resuelvo con administración, orden y la IA como herramienta.'


# ---------- IA: módulos, tableros (Scala y estudio) y capacidad técnica ----------
IA_CSS = '''
.mo-tabs{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:34px auto 0}
.mo-tabs button{font:600 15px "Inter",sans-serif;border:1px solid var(--rule);background:#fff;color:var(--ink,#1D1D1F);border-radius:999px;padding:11px 18px;cursor:pointer;transition:background .25s,color .25s}
.mo-tabs button[aria-selected=true]{background:#1D1D1F;color:#fff;border-color:#1D1D1F}
.mo-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;width:min(1180px,100%);margin:28px auto 0;text-align:left}
.mo{background:#fff;border:1px solid var(--rule);border-radius:20px;padding:20px;display:flex;flex-direction:column;gap:8px;transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s,opacity .35s;position:relative;overflow:hidden}
.mo:hover{transform:translateY(-4px);box-shadow:0 24px 44px -26px rgba(20,17,15,.4)}
.mo svg{width:26px;height:26px;color:var(--acc2)}
.ap .mo h3{font:600 18px/1.2 "Inter Tight",sans-serif;letter-spacing:-0.01em;margin:4px 0 0}
.mo p{margin:0;font-size:14.5px;line-height:1.45;color:var(--gray)}
.mo .gr{font:500 10.5px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--gray)}
.mo .lv{position:absolute;top:18px;right:18px;font:500 11px "JetBrains Mono",monospace;color:#1E8E3E;display:flex;gap:5px;align-items:center}
.mo .lv i{width:7px;height:7px;border-radius:50%;background:#1E8E3E;animation:pul 1.6s infinite}
@keyframes pul{50%{opacity:.25}}
.mo.off{opacity:.28;transform:scale(.98)}
.mo-ct{display:flex;justify-content:center;gap:clamp(18px,5vw,64px);flex-wrap:wrap;margin:44px auto 0}
.mo-ct div{text-align:center}.mo-ct b{display:block;font:600 clamp(40px,6vw,68px)/1 "Inter Tight",sans-serif;letter-spacing:-0.03em}
.mo-ct small{font-size:14px;color:var(--gray)}
/* tableros */
.tb-sw{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin:30px auto 18px}
.tb-sw button{font:600 15px "Inter",sans-serif;border:0;background:#EDEBE6;color:#1D1D1F;border-radius:12px;padding:11px 18px;cursor:pointer}
.tb-sw button[aria-selected=true]{background:#1D1D1F;color:#fff}
.tb-st{width:min(1180px,100%);margin:0 auto;position:relative}
.tb-v{display:none}.tb-v.on{display:block;animation:fade .5s both}
@keyframes fade{from{opacity:0;transform:translateY(10px)}}
.bo{border-radius:20px;overflow:hidden;background:#F5F5F7;border:1px solid #E5E5EA;box-shadow:0 50px 90px -50px rgba(20,17,15,.5);text-align:left;font-family:"Inter",sans-serif;color:#1D1D1F}
.bo-top{background:#1f5560;color:#fff;padding:14px 18px;display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center}
.bo-top h4{margin:0;font:700 18px "Inter Tight",sans-serif}
.bo-goal{flex:1 1 320px;display:flex;align-items:center;gap:12px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.2);border-radius:12px;padding:8px 14px}
.bo-goal b{font:800 26px "Inter Tight",sans-serif}
.bo-goal div{flex:1;font-size:12.5px;line-height:1.3}.bo-goal div span{display:block;opacity:.8}
.bo-goal .br{height:8px;border-radius:9px;background:rgba(0,0,0,.25);overflow:hidden;margin-top:6px}
.bo-goal .br i{display:block;height:100%;width:var(--w);background:#F2C14E;border-radius:inherit;animation:brw 1.8s cubic-bezier(.2,.7,.2,1) both}
@keyframes brw{from{width:0}}
.bo-tabs{display:flex;gap:6px;flex-wrap:wrap;padding:10px 18px;background:#fff;border-bottom:1px solid #E5E5EA;font-size:13px;font-weight:600}
.bo-tabs span{padding:7px 12px;border-radius:8px;background:#F2F2F7}.bo-tabs span.on{background:#1D1D1F;color:#fff}
.bo-cols{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;padding:16px 18px 20px}
.bo-col{background:color-mix(in srgb,var(--c) 7%,#F5F5F7);border-top:4px solid var(--c);border-radius:14px;padding:8px;display:flex;flex-direction:column;gap:8px;min-width:0}
.bo-col h5{margin:4px 6px 2px;font:700 14px "Inter Tight",sans-serif;color:var(--c);display:flex;justify-content:space-between;align-items:center}
.bo-col h5 small{background:var(--c);color:#fff;border-radius:999px;padding:1px 8px;font-size:11.5px}
.bo-c{background:#fff;border-radius:11px;padding:9px 11px;box-shadow:0 1px 2px rgba(0,0,0,.06);display:flex;flex-direction:column;gap:5px;font-size:13px;animation:fila .6s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d)}
.bo-c b{font-weight:600;font-size:13.5px;line-height:1.3}
.bo-c .r{display:flex;flex-wrap:wrap;gap:5px;align-items:center;font-size:11.5px;color:#6E6E73}
.bo-c .p{border-radius:5px;padding:1px 7px;background:#F2F2F7}
.bo-c .p.ok{background:#DCFFF1;color:#1F7A55;font-weight:600}.bo-c .p.am{background:#FFF1C9;color:#7A5800;font-weight:600}.bo-c .p.rd{background:#FFECEB;color:#C0392B;font-weight:600}
.bo-c .dt{display:flex;gap:3px}.bo-c .dt i{width:9px;height:9px;border-radius:50%}
.bo-c .av{margin-left:auto;width:22px;height:22px;border-radius:50%;color:#fff;font:700 9.5px "Inter",sans-serif;display:grid;place-items:center;background:var(--a,#8E8E93)}
.bo-c.nw{box-shadow:0 0 0 2px #1E8E3E}
.tb-txt{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;width:min(1180px,100%);margin:22px auto 0;text-align:left}
.tb-txt div{background:#fff;border:1px solid var(--rule);border-radius:18px;padding:18px}
.tb-txt b{display:block;font:600 17px "Inter Tight",sans-serif;margin-bottom:4px}.tb-txt p{margin:0;font-size:14.5px;color:var(--gray);line-height:1.45}
/* capacidad */
.cpx{display:grid;grid-template-columns:1.1fr 1fr;gap:16px;width:min(1180px,100%);margin:36px auto 0;text-align:left}
.cpx-code{background:#111;color:#E8E6E1;border-radius:20px;padding:22px;font:400 13px/1.7 "JetBrains Mono",monospace;overflow:hidden;min-height:330px}
.cpx-code .k{color:#E8A27F}.cpx-code .s{color:#9BD39B}.cpx-code .c{color:#7C7C7C}
.cpx-code .ln{white-space:pre;opacity:0;animation:typ .01s forwards;animation-delay:var(--d)}
@keyframes typ{to{opacity:1}}
.cpx-code .cur{display:inline-block;width:8px;height:15px;background:#E8A27F;vertical-align:-2px;animation:pul 1s infinite}
.cpx-l{display:flex;flex-direction:column;gap:10px}
.cpx-l div{background:#fff;border:1px solid var(--rule);border-radius:18px;padding:16px 18px;display:flex;gap:14px;align-items:flex-start}
.cpx-l svg{flex:none;width:26px;height:26px;color:var(--acc2)}
.cpx-l b{display:block;font:600 16.5px "Inter Tight",sans-serif}.cpx-l p{margin:2px 0 0;font-size:14.5px;color:var(--gray);line-height:1.45}
.cpx-stack{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:26px auto 0;width:min(1000px,100%)}
.cpx-stack span{font:500 13px "JetBrains Mono",monospace;border:1px solid var(--rule);background:#fff;border-radius:999px;padding:8px 14px}
@media (max-width:1000px){.mo-g{grid-template-columns:repeat(2,minmax(0,1fr))}.bo-cols{grid-template-columns:repeat(2,minmax(0,1fr))}.cpx{grid-template-columns:minmax(0,1fr)}}
@media (max-width:734px){.mo-g{grid-template-columns:minmax(0,1fr)}.bo-cols{grid-template-columns:minmax(0,1fr)}.tb-txt{grid-template-columns:minmax(0,1fr)}.cpx-code{font-size:11.5px;min-height:0}.bo-goal{flex-basis:100%}}
'''
EXTRA += IA_CSS

MODULOS = [
 ('numeros', 'chart', 'Dashboard', 'El negocio en una pantalla: ventas, cobros, margen y metas del mes.'),
 ('numeros', 'trend', 'Flujo de caja', 'Qué entra, qué sale y cuánto puedes gastar de verdad esta semana.'),
 ('numeros', 'shield', 'Cuentas congeladas', 'Los anticipos de eventos futuros se apartan del flujo para no gastarlos antes.'),
 ('numeros', 'target', 'Esquema de precios', 'Paquetes y precios del año, con el margen calculado en cada uno.'),
 ('numeros', 'mega', 'Inversión en marketing', 'Cuánto se invierte por canal y cuánto cuesta conseguir cada cliente.'),
 ('gastos', 'dollar', 'Registro', 'Cada gasto o pago se registra en segundos, desde el celular.'),
 ('gastos', 'filter', 'Gastos por evento', 'Cuánto costó cada evento y cuánto te dejó de ganancia real.'),
 ('gastos', 'cart', 'Otros gastos', 'Renta, servicios y compras, separados de la operación.'),
 ('gastos', 'repeat', 'Suscripciones', 'Programas y servicios mensuales a la vista, con fecha de cobro.'),
 ('gastos', 'monitor', 'Inventario del equipo', 'Cámaras, lentes y luces: qué hay, cuánto vale y dónde está.'),
 ('tareas', 'cal', 'Calendario', 'Eventos con fecha, lugar y equipo asignado, sincronizado con Google.'),
 ('tareas', 'users', 'Registro de clientes', 'Cada cliente con su contrato, pagos y saldo, sin buscar en el chat.'),
 ('tareas', 'bag', 'Entregas', 'Fotos, videos y álbumes con fecha límite y avance por etapa.'),
 ('tareas', 'clock', 'Registro de trabajo', 'Quién hizo qué y cuántas horas, para pagar al equipo sin discusiones.'),
 ('tareas', 'layout', 'Registro extra', 'Horas extra, traslados y servicios adicionales que se cobran aparte.'),
 ('tareas', 'phone', 'Avisos push', 'Recordatorios y promociones que llegan solos al celular de tus clientes.'),
]
GRUPOS_MO = [('todos', 'Todo el sistema'), ('numeros', 'Números en regla'), ('gastos', 'Control de gastos'), ('tareas', 'Tareas automáticas')]

def e_modulos(p, d):
    gn = dict(GRUPOS_MO)
    tabs = ''.join(f'<button role="tab" aria-selected="{"true" if k == "todos" else "false"}" data-g="{k}">{t}</button>' for k, t in GRUPOS_MO)
    cards = ''.join(f'<div class="mo rv" data-g="{g}"><span class="lv"><i></i>activo</span>{S(ic)}<span class="gr">{gn[g]}</span><h3>{t}</h3><p>{x}</p></div>' for g, ic, t, x in MODULOS)
    return f'''<section class="scr" style="padding-top:110px;padding-bottom:110px"><p class="eye rv">Los módulos</p>
<h2 class="rv">16 módulos.<br><span class="gt">Un solo sistema.</span></h2>
<p class="sub rv" style="max-width:54ch">Números en regla, control de gastos y tareas automáticas no son frases: son módulos que funcionan todos los días en el negocio de un cliente. Elige un área.</p>
<div class="mo-tabs" role="tablist">{tabs}</div><div class="mo-g">{cards}</div>
<div class="mo-ct"><div><b data-c="16">16</b><small>módulos conectados</small></div><div><b data-c="24">24</b><small>pestañas de datos</small></div><div><b data-c="5">5</b><small>sistemas integrados</small></div><div><b>0</b><small>planillas sueltas</small></div></div></section>'''

def _bo(titulo, meta, sub, pct, tabs, cols):
    t = ''.join(f'<span class="{"on" if i == 0 else ""}">{x}</span>' for i, x in enumerate(tabs))
    cs = ''
    k = 0
    for nom, c, fichas in cols:
        fh = ''
        for f in fichas:
            k += 1
            fh += f'<div class="bo-c{" nw" if f.get("nw") else ""}" style="--d:{0.08*k:.2f}s"><b>{f["t"]}</b><span class="r">{f.get("r", "")}<i class="av" style="--a:{f.get("ac", "#8E8E93")}">{f.get("a", "")}</i></span></div>'
        cs += f'<div class="bo-col" style="--c:{c}"><h5>{nom}<small>{len(fichas)}</small></h5>{fh}</div>'
    return f'<div class="bo"><div class="bo-top"><h4>{titulo}</h4><div class="bo-goal"><b>{meta}</b><div>{sub}<div class="br"><i style="--w:{pct}%"></i></div></div></div></div><div class="bo-tabs">{t}</div><div class="bo-cols">{cs}</div></div>'

def _dots(*c):
    col = {'v': '#4BCE97', 'a': '#F5CD47', 'r': '#F87168'}
    return '<span class="dt">' + ''.join(f'<i style="background:{col[x]}"></i>' for x in c) + '</span>'

def e_tableros(p, d):
    Y, L = ('YJ', '#C2557F'), ('LA', '#6F5CC4')
    scala = _bo('Pendientes Scala', '6', 'pendientes de operaciones hoy<span>Cuentas revisadas: 14 de 18 · hoy toca seguimiento</span>', 78,
        ['Operaciones', 'Administración', 'Clientes', 'Campañas', 'Historial'], [
        ('Seguimiento de cuentas', '#1F8A78', [
            dict(t='Clínica dental · Florida', r=_dots('v', 'v', 'a') + '<span class="p am">1/3 por revisar</span>', a=L[0], ac=L[1]),
            dict(t='Agencia de viajes', r=_dots('v', 'v') + '<span class="p ok">✓ Revisada hoy</span>', a=L[0], ac=L[1]),
            dict(t='Tienda en línea', r=_dots('r', 'v') + '<span class="p rd">1 🔴 · ajustar hoy</span>', a=Y[0], ac=Y[1])]),
        ('Informes del mes', '#6F5CC4', [
            dict(t='Consultorio médico', r='<span class="p am">Cierra en 2 días</span><span class="p">☑ 3/4</span>', a=L[0], ac=L[1]),
            dict(t='Salón de belleza', r='<span class="p ok">📤 Enviado</span>', a=L[0], ac=L[1])]),
        ('Cobros', '#2F74C0', [
            dict(t='Generar factura · cliente de Canadá', r='<span class="p am">Debe pagar el 5 dic</span><span class="p">Transferencia</span>', a=Y[0], ac=Y[1]),
            dict(t='Saldo pendiente · clínica estética', r='<span class="p rd">📣 Avisar hoy</span>', a=Y[0], ac=Y[1])]),
        ('Prospectos y correo', '#D27A2C', [
            dict(t='Nuevo contacto desde la web', r='<span class="p">Propuesta enviada</span><span class="p am">Seguimiento hoy</span>', a=Y[0], ac=Y[1], nw=True),
            dict(t='📧 Pedido por correo: cambiar anuncio', r='<span class="p">☑ 1/3 pasos</span>', a=L[0], ac=L[1])])])
    D, E, R = ('DA', '#1F8A78'), ('ER', '#D27A2C'), ('RA', '#2F74C0')
    estudio = _bo('Pendientes del estudio', '92%', 'entregas al día · meta 2027<span>Se alimenta solo desde Eventia</span>', 92,
        ['Entregas', 'Gestión administrativa', 'Próximos eventos', 'Itinerarios'], [
        ('Edición', '#1F8A78', [dict(t='Boda · Mariana y Diego', r='<span class="p am">Vence en 3 días</span><span class="p">📸 Fotos</span>', a=D[0], ac=D[1]),
                                dict(t='XV años · Sofía M.', r='<span class="p ok">A tiempo</span><span class="p">🎬 Video</span>', a=R[0], ac=R[1])]),
        ('Selección del cliente', '#C2557F', [dict(t='Sesión · Valeria', r='<span class="p rd">Esperando al cliente · 6 días</span>', a=D[0], ac=D[1])]),
        ('Diseño de álbum', '#6F5CC4', [dict(t='Photobook · Andrea y Luis', r='<span class="p ok">A tiempo</span><span class="p">📖 Álbum</span>', a=E[0], ac=E[1]),
                                        dict(t='Canvas · Familia Ortiz', r='<span class="p am">Imprenta mañana</span>', a=E[0], ac=E[1])]),
        ('Listo para entregar', '#D27A2C', [dict(t='Galería · Ana y Rodrigo', r='<span class="p ok">✅ Avisar al cliente</span>', a=D[0], ac=D[1], nw=True)])])
    txt = [('Cada mañana, lo que toca hoy', 'El tablero lee las hojas y arma solo la lista del día: qué revisar, qué cobrar y qué entregar.'),
           ('Semáforo en cada cuenta', 'Verde, amarillo o rojo según el costo real contra el objetivo. Lo rojo sube arriba.'),
           ('Del correo a una tarea', 'Lo que pide un cliente por correo entra como tarea con pasos, responsable y fecha.')]
    tt = ''.join(f'<div class="rv"><b>{a}</b><p>{b}</p></div>' for a, b in txt)
    return f'''<section class="scr light tech" style="padding-top:110px;padding-bottom:110px"><p class="mono-l rv"><i></i>Tableros de trabajo</p>
<h2 class="rv">Primero lo probé<br><span class="gt">en mi propia empresa.</span></h2>
<p class="sub rv" style="max-width:56ch">Scala Consultorías funciona con su propio sistema: un tablero que lee nuestras hojas de campañas, cobros y prospectos, y le dice a cada persona del equipo qué hacer hoy. Después lo llevé a mis clientes.</p>
<div class="tb-sw" role="tablist"><button role="tab" aria-selected="true" data-v="0">Scala Consultorías · mi sistema</button><button role="tab" aria-selected="false" data-v="1">Estudio de fotografía · Eventia</button></div>
<div class="tb-st"><div class="tb-v on">{scala}</div><div class="tb-v">{estudio}</div></div>
<p class="src">Réplica con nombres ficticios. Los tableros reales se usan a diario con datos privados.</p>
<div class="tb-txt">{tt}</div></section>'''

def e_capacidad(p, d):
    code = [('c', '// Cada noche, el sistema se ordena solo'), ('', '<span class="k">function</span> cierreDelDia() {'),
            ('', '  const eventos = leer(<span class="s">"CALENDARIO"</span>);'), ('', '  const pagos   = leer(<span class="s">"FLUJO DE CAJA"</span>);'),
            ('', '  congelarAnticipos(eventos, pagos);'), ('', '  calcularGananciaPorEvento();'), ('', '  avisarEntregasPorVencer(<span class="s">3</span>); <span class="c">// días</span>'),
            ('', '  costoPorCliente(<span class="s">"Meta"</span>, <span class="s">"Google"</span>);'), ('', '  enviarPush(<span class="s">"recordatorio de pago"</span>);'),
            ('', '  actualizarPanel();'), ('', '}'), ('c', '// ✓ 0 errores · 24 pestañas al día')]
    ch = ''.join(f'<div class="ln{" c" if c else ""}" style="--d:{0.35*i:.2f}s">{x}</div>' for i, (c, x) in enumerate(code)) + '<span class="cur"></span>'
    li = [('chart', 'Análisis de datos', 'Ordeno la información del negocio y la convierto en decisiones: qué vender más, qué cortar y dónde invertir.'),
          ('flow', 'Automatización a medida', 'Programamos lo repetitivo con Google Apps Script e IA. No vendemos plantillas: construimos tu sistema.'),
          ('zap', 'Integraciones', 'Conectamos web, CRM, publicidad, calendario y avisos para que los datos viajen solos.'),
          ('shield', 'Tus datos son tuyos', 'Todo vive en tu Google Drive, con permisos por persona. Sin pagar licencias caras.')]
    lh = ''.join(f'<div class="rv">{S(i)}<span><b>{a}</b><p>{b}</p></span></div>' for i, a, b in li)
    stack = ''.join(f'<span>{x}</span>' for x in ['Google Sheets', 'Apps Script', 'Looker Studio', 'Kommo CRM', 'OneSignal', 'Google Ads', 'Meta Ads', 'WordPress', 'Shopify', 'IA generativa'])
    return f'''<section class="scr" style="padding-top:110px;padding-bottom:110px"><p class="eye rv">Capacidad técnica</p>
<h2 class="rv">Detrás de cada número,<br><span class="gt">un equipo que programa.</span></h2>
<div class="cpx"><div class="cpx-code rv" aria-hidden="true">{ch}</div><div class="cpx-l">{lh}</div></div>
<div class="cpx-stack rv">{stack}</div></section>'''

IA_JS = '''<script>(function(){
var t=document.querySelectorAll('.mo-tabs button'),m=document.querySelectorAll('.mo');
t.forEach(function(b){b.onclick=function(){t.forEach(function(x){x.setAttribute('aria-selected',x===b)});var g=b.dataset.g;m.forEach(function(e){e.classList.toggle('off',g!=='todos'&&e.dataset.g!==g)})}});
var bs=document.querySelectorAll('.tb-sw button'),vs=document.querySelectorAll('.tb-v');
bs.forEach(function(b){b.onclick=function(){bs.forEach(function(x){x.setAttribute('aria-selected',x===b)});vs.forEach(function(v,k){v.classList.toggle('on',k===+b.dataset.v)})}});
var cc=document.querySelector('.cpx-code');if(cc){cc.style.animationPlayState='paused';var ls=cc.querySelectorAll('.ln');ls.forEach(function(l){l.style.animationPlayState='paused'});
new IntersectionObserver(function(es,o){es.forEach(function(e){if(e.isIntersecting){ls.forEach(function(l){l.style.animationPlayState='running'});o.disconnect()}})},{threshold:.3}).observe(cc)}
})();</script>'''
JS += IA_JS
ESP['modulos'] = e_modulos; ESP['tableros'] = e_tableros; ESP['capacidad'] = e_capacidad
DISENO['consultora-ia-empresas']['orden'] = ['dolor', 'eventia', 'modulos', 'tableros', 'capacidad', 'kw', 'incluye', 'pasos', 'resultados', 'faq', 'cierre']
DISENO['consultora-ia-empresas']['mq'] = DISENO['consultora-ia-empresas']['mq'] + ['Gastos por evento', 'Cuentas congeladas', 'Inventario', 'Avisos push', 'Tableros de trabajo']

# ---------- SEO: método del caso David Roche (presentación Scala) ----------
SX_CSS = '''
.sx-st{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px;width:min(1180px,100%);margin:40px auto 0}
.sx-st div{background:#fff;border:1px solid var(--rule);border-radius:18px;padding:18px 14px;text-align:center}
.sx-st b{display:block;font:600 clamp(30px,3.4vw,46px)/1 "Inter Tight",sans-serif;letter-spacing:-0.03em;color:var(--acc2)}
.sx-st small{display:block;margin-top:8px;font-size:13.5px;line-height:1.35;color:var(--gray)}
.sx-fl{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:10px;margin:40px auto 0;width:min(1100px,100%)}
.sx-fl span{background:#fff;border:1px solid var(--rule);border-radius:14px;padding:14px 18px;font:600 17px "Inter Tight",sans-serif;animation:pop .6s cubic-bezier(.2,.7,.2,1) both;animation-timeline:view();animation-range:entry 0% cover 30%}
.sx-fl span.hi{background:#1D1D1F;color:#fff;border-color:#1D1D1F;font-size:19px}
.sx-fl em{font:500 22px "JetBrains Mono",monospace;font-style:normal;color:var(--acc2)}
@keyframes pop{from{opacity:0;transform:scale(.85)}}
.sx-in{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;width:min(1100px,100%);margin:26px auto 0;text-align:left}
.sx-in div{background:#fff;border:1px solid var(--rule);border-radius:18px;padding:20px}
.sx-in b{display:block;font:600 18px/1.25 "Inter Tight",sans-serif;margin-bottom:6px}.sx-in p{margin:0;font-size:15px;color:var(--gray);line-height:1.45}
.sx-fa{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;width:min(1180px,100%);margin:40px auto 0;text-align:left;counter-reset:f}
.sx-fa div{background:#fff;border:1px solid var(--rule);border-radius:18px;padding:18px;position:relative;transition:transform .3s,box-shadow .3s}
.sx-fa div:hover{transform:translateY(-4px);box-shadow:0 22px 40px -24px rgba(20,17,15,.4)}
.sx-fa i{font:500 12px "JetBrains Mono",monospace;font-style:normal;color:var(--acc2)}
.sx-fa b{display:block;font:600 17px/1.2 "Inter Tight",sans-serif;margin:6px 0 4px}.sx-fa p{margin:0;font-size:14.5px;color:var(--gray);line-height:1.4}
.sx-ai{display:grid;grid-template-columns:1fr 1fr;gap:16px;width:min(1100px,100%);margin:40px auto 0;text-align:left}
.sx-ov{background:#fff;border:1px solid #DADCE0;border-radius:20px;padding:20px;font-family:"Inter",sans-serif;box-shadow:0 40px 70px -40px rgba(20,17,15,.4)}
.sx-ov .q{display:flex;gap:10px;align-items:center;border:1px solid #DADCE0;border-radius:999px;padding:10px 16px;font-size:15px}
.sx-ov .q svg{width:18px;height:18px;color:#5F6368}
.sx-ov .lb{display:flex;gap:8px;align-items:center;margin:16px 0 8px;font:600 14px "Inter",sans-serif;color:#1F1F1F}
.sx-ov .lb i{width:22px;height:22px;border-radius:50%;background:conic-gradient(#4285F4,#EA4335,#FBBC05,#34A853,#4285F4)}
.sx-ov p{margin:0 0 10px;font-size:15px;line-height:1.55;color:#3C4043}
.sx-ov p mark{background:#E8F0FE;color:#1A0DAB;border-radius:4px;padding:0 3px}
.sx-ov .ct{display:flex;gap:10px;align-items:center;border:1px solid var(--acc2);background:var(--tint);border-radius:12px;padding:10px 12px;font-size:13.5px;animation:pop .7s cubic-bezier(.2,.7,.2,1) both;animation-timeline:view();animation-range:entry 20% cover 45%}
.sx-ov .ct b{display:block;font-size:14px}.sx-ov .ct em{margin-left:auto;font-style:normal;font:500 11px "JetBrains Mono",monospace;color:var(--acc2);text-transform:uppercase}
.sx-bl{display:flex;flex-direction:column;gap:10px}
.sx-bl div{background:#fff;border:1px solid var(--rule);border-radius:16px;padding:14px 16px;display:flex;gap:12px;align-items:center;font-size:15.5px}
.sx-bl div span{flex:none;width:30px;height:30px;border-radius:50%;background:var(--tint);color:var(--acc2);display:grid;place-items:center;font:600 13px "JetBrains Mono",monospace}
.sx-bl div.hi{background:#1D1D1F;color:#fff;border-color:#1D1D1F}.sx-bl div.hi span{background:#E8A27F;color:#1D1D1F}
.sx-pl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;width:min(1180px,100%);margin:40px auto 0;text-align:left}
.sx-pl>div{background:#fff;border:1px solid var(--rule);border-radius:18px;padding:18px}
.sx-pl h3{margin:0 0 10px;font:600 17px "Inter Tight",sans-serif}
.sx-pl p{margin:0;display:flex;flex-wrap:wrap;gap:6px}
.sx-pl p span{font-size:13.5px;border-radius:999px;padding:5px 11px;background:#F2F2F7}
@media (max-width:1000px){.sx-st{grid-template-columns:repeat(3,minmax(0,1fr))}.sx-fa,.sx-pl{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:734px){.sx-st{grid-template-columns:repeat(2,minmax(0,1fr))}.sx-in,.sx-ai{grid-template-columns:minmax(0,1fr)}.sx-fa,.sx-pl{grid-template-columns:minmax(0,1fr)}.sx-fl span{font-size:15px;padding:11px 14px}}
'''
EXTRA += SX_CSS

def e_casoseo(p, d):
    st = [('44', 'páginas publicadas en el mapa del sitio'), ('31', 'ciudades con página propia'), ('+14.000', 'búsquedas medidas con el Método Mil Puertas'),
          ('21', 'artículos de blog planificados'), ('20', 'plataformas conectadas'), ('12', 'fases que se repiten en cada sitio')]
    sh = ''.join(f'<div class="rv"><b>{a}</b><small>{b}</small></div>' for a, b in st)
    hechos = [('search', 'Medimos cada forma en que la gente busca a un fotógrafo, con volumen real de Google.'),
              ('layout', 'Una página por servicio y una por ciudad, cada una con texto propio y preguntas frecuentes.'),
              ('spark', 'La IA de Google ya lo cita como fuente cuando alguien pregunta por el mejor fotógrafo de su zona.'),
              ('chart', 'Todo medido: Search Console, avisos push y cada cotización conectada a su panel Eventia.')]
    li = ''.join(f'<li>{S(i)}<span>{t}</span></li>' for i, t in hechos)
    return f'''<section class="scr"><p class="eye rv">Caso real</p><h2 class="rv">Tres meses.<br><span class="gt">Un estudio que Google recomienda.</span></h2>
<div class="sx-st">{sh}</div>
<div class="x-cs2"><figure class="rv"><img src="img/web-drp.jpg" alt="Web de David Roche Photography"></figure>
<div class="rv"><span class="tg">David Roche Photography · bodas y XV años</span><h3>Aparece en Google, en los mapas y en la IA.</h3><ul>{li}</ul>
<a href="https://davidrochephotography.mx" target="_blank" rel="noopener">Ver davidrochephotography.mx →</a></div></div></section>'''

def e_mmp(p, d):
    fl = ('<span>7 formas de nombrar el oficio<small>fotógrafo, videógrafo, foto y video…</small></span><em>×</em>'
          '<span>cada evento<small>bodas, XV años, bautizo…</small></span><em>=</em>'
          '<span>135 combinaciones<small>«videógrafo de bodas», «fotógrafo de quinceañeras»…</small></span><em>×</em>'
          '<span>31 lugares<small>donde trabaja el estudio</small></span><em>=</em>'
          '<span class="hi">+14.000 búsquedas medidas<small>con volumen real de Google</small></span>')
    ins = [('Casi nadie escribe la ciudad', 'Google ya sabe dónde estás. Por eso trabajamos primero las búsquedas generales y después cada zona.'),
           ('El cliente habla distinto', '«Foto y video» pesa casi como «fotógrafo». «Quinceañeras» se busca más que «XV años».'),
           ('Los datos eligen las páginas', 'Bodas concentró 231 búsquedas con demanda. Ahí fue la primera página, no donde suponíamos.')]
    ih = ''.join(f'<div class="rv"><b>{a}</b><p>{b}</p></div>' for a, b in ins)
    return f'''<section class="scr light tech"><p class="mono-l rv"><i></i>Método Mil Puertas · Scala Consultorías</p><h2 class="rv">Cada forma de buscarte,<br><span class="gt">medida antes de escribir.</span></h2>
<p class="sub rv" style="max-width:54ch">Mi método de palabras clave combina quién busca, qué busca y dónde. Así cada página nace con demanda real, no con intuición.</p>
<div class="sx-fl">{fl}</div><div class="sx-in">{ih}</div>
<p class="src">Fuente: Planificador de palabras clave de Google Ads, noviembre 2026.</p></section>'''

FASES_SEO = [('Dominio y hosting', 'Un solo dominio, rápido y seguro.'), ('Palabras clave', 'Método Mil Puertas con volumen real.'),
    ('Servicios y ciudades', 'Una página por cada cosa que vendes.'), ('Textos y títulos', 'Lo que la gente realmente escribe.'),
    ('SEO técnico', 'Datos estructurados, sitemap, velocidad.'), ('Imágenes', 'Livianas, bien nombradas y bien encuadradas.'),
    ('Conversión y medición', 'Cotizador, píxel y avisos push.'), ('Contenidos y blog', 'Artículos que responden preguntas.'),
    ('Visibilidad en IA', 'Que ChatGPT y Google te citen.'), ('Mapas y directorios', 'Google, Bing, Apple Maps y directorios.'),
    ('YouTube', 'Videos que también traen clientes.'), ('Indexación y seguimiento', 'Search Console, Bing y reporte mensual.')]

def e_fases(p, d):
    fh = ''.join(f'<div class="rv"><i>{i+1:02d}</i><b>{a}</b><p>{b}</p></div>' for i, (a, b) in enumerate(FASES_SEO))
    return f'''<section class="scr"><p class="eye rv">El método</p><h2 class="rv">12 fases.<br><span class="gt">Las mismas en cada sitio.</span></h2>
<p class="sub rv" style="max-width:52ch">No improvisamos. Cada web pasa por las mismas doce fases, en orden, con una lista de control en cada una.</p>
<div class="sx-fa">{fh}</div></section>'''

def e_iavis(p, d):
    pasos = ['Una tarea programada escribe el artículo', 'Llega el borrador con vista previa a tu correo', 'Lo revisas y pides cambios', 'Se publica solo cuando das el OK']
    ph = ''.join(f'<div class="rv{" hi" if i == 3 else ""}"><span>{i+1}</span>{t}</div>' for i, t in enumerate(pasos))
    return f'''<section class="scr light tech"><p class="mono-l rv"><i></i>Visibilidad en IA</p><h2 class="rv">Hoy también te buscan<br><span class="gt">preguntándole a la IA.</span></h2>
<p class="sub rv" style="max-width:54ch">Escribimos para personas y para los buscadores con IA. Así, cuando alguien le pregunta a Google o a ChatGPT, tu web aparece como fuente.</p>
<div class="sx-ai"><div class="sx-ov rv"><div class="q">{S("search")}<span>mejor fotógrafo de bodas y XV años cerca de mí</span></div>
<div class="lb"><i></i>Vista creada con IA</div><p>Para bodas y XV años, uno de los estudios mejor valorados de la zona ofrece <mark>foto y video, photobook y cobertura completa del evento</mark>, con paquetes y preguntas frecuentes en su web…</p>
<div class="ct"><span><b>Tu web</b>tuempresa.com › fotografo-de-bodas</span><em>Fuente citada</em></div></div>
<div class="sx-bl"><p class="tg" style="margin:0 0 4px;font:500 12px JetBrains Mono,monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--acc2)">El blog que se escribe solo</p>{ph}</div></div>
<p class="src">En el caso real, la IA de Google ya cita la web del estudio con el texto de su página local.</p></section>'''

def e_plataformas(p, d):
    g = [('Sitio web', ['Dominio y hosting', 'Cloudflare', 'GitHub', 'IndexNow']), ('Google', ['Perfil de Empresa', 'Search Console', 'Planificador de Ads', 'YouTube', 'Sheets y Apps Script']),
         ('Ventas y medición', ['Instagram y Facebook', 'Kommo y WhatsApp', 'Píxel de Meta', 'Avisos push']), ('Mapas y directorios', ['Bing Places', 'Bing Webmaster', 'Apple Maps', 'Foursquare', 'Directorios del sector'])]
    gh = ''.join(f'<div class="rv"><h3>{a}</h3><p>{"".join(f"<span>{x}</span>" for x in xs)}</p></div>' for a, xs in g)
    return f'''<section class="scr"><p class="eye rv">Todo conectado</p><h2 class="rv">Veinte plataformas<br><span class="gt">trabajando para ti.</span></h2>
<p class="sub rv" style="max-width:52ch">Tu web no vive sola. La conectamos con Google, los mapas, tus redes y tu sistema de ventas para que cada visita se mida.</p>
<div class="sx-pl">{gh}</div></section>'''

ESP.update(casoseo=e_casoseo, mmp=e_mmp, fases=e_fases, iavis=e_iavis, plataformas=e_plataformas)
DISENO['posicionamiento-seo']['orden'] = ['seo', 'dolor', 'casoseo', 'mmp', 'fases', 'iavis', 'plataformas', 'kw', 'faq', 'cierre']
DISENO['posicionamiento-seo']['mq'] = ['Método Mil Puertas', 'SEO local', 'Visibilidad en IA', 'Google Maps', 'Search Console', 'Datos estructurados', 'Blog que posiciona', 'YouTube SEO', '12 fases']

# ---------- héroe con búsqueda de Google (SEO y Google Ads) ----------
GQ_CSS = '''
.gq{position:relative;z-index:1;width:100%;max-width:520px;justify-self:end;background:#fff;border:1px solid #E3E3E3;border-radius:24px;padding:18px;box-shadow:0 50px 90px -45px rgba(20,17,15,.5);font-family:"Inter",Arial,sans-serif;text-align:left;animation:gqin .8s cubic-bezier(.2,.7,.2,1) both .2s}
@keyframes gqin{from{opacity:0;transform:translateY(24px)}}
.gq-top{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.gq-g{font:600 22px "Inter Tight",sans-serif;letter-spacing:-0.02em}.gq-g i{font-style:normal}.gq-g i:nth-child(1){color:#4285F4}.gq-g i:nth-child(2){color:#EA4335}.gq-g i:nth-child(3){color:#FBBC05}.gq-g i:nth-child(4){color:#4285F4}.gq-g i:nth-child(5){color:#34A853}.gq-g i:nth-child(6){color:#EA4335}
.gq-q{flex:1;display:flex;align-items:center;gap:8px;border:1px solid #DFE1E5;border-radius:999px;padding:9px 14px;font-size:14.5px;color:#202124;box-shadow:0 1px 6px rgba(32,33,36,.12);min-width:0}
.gq-q svg{flex:none;width:16px;height:16px;color:#9AA0A6}
.gq-t{display:inline-block;overflow:hidden;white-space:nowrap;max-width:0;animation:gqty 1.6s steps(30,end) forwards .7s;vertical-align:bottom}
@keyframes gqty{to{max-width:100%}}
.gq-c{display:inline-block;width:1.5px;height:17px;background:#202124;vertical-align:-3px;animation:pul 1s infinite}
.gq-tabs{display:flex;gap:16px;font-size:12.5px;color:#5F6368;border-bottom:1px solid #EBEBEB;padding:0 4px 8px;margin-bottom:12px}.gq-tabs b{color:#1A73E8;font-weight:500;border-bottom:2px solid #1A73E8;padding-bottom:6px;margin-bottom:-9px}
.gq-r{border-radius:14px;padding:11px 12px;margin-top:6px;opacity:0;animation:gqr .6s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:var(--d)}
@keyframes gqr{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.gq-r small{display:flex;align-items:center;gap:8px;font-size:12px;color:#202124}
.gq-r small i{width:22px;height:22px;border-radius:50%;background:#F1F3F4;flex:none}
.gq-r small span{color:#4D5156}
.gq-r b{display:block;font:400 17px/1.3 Arial,"Inter",sans-serif;color:#1A0DAB;margin:5px 0 3px}
.gq-r p{margin:0;font-size:13px;line-height:1.45;color:#4D5156}
.gq-r.y{background:var(--tint);border:1.5px solid var(--acc2);box-shadow:0 14px 30px -18px rgba(181,83,43,.6)}
.gq-r.y small i{background:var(--acc2)}
.gq-r.o{opacity:0;animation-name:gqo}
@keyframes gqo{from{opacity:0}to{opacity:.5}}
.gq-sp{font:700 12px Arial,sans-serif;color:#202124;margin:0 0 2px}
.gq-sl{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.gq-sl span{font-size:12.5px;color:#1A0DAB;border:1px solid #DADCE0;border-radius:999px;padding:4px 10px;background:#fff}
.gq-bd{position:absolute;right:-14px;top:-14px;background:#1D1D1F;color:#fff;border-radius:999px;padding:8px 14px;font:600 13px "Inter",sans-serif;box-shadow:0 12px 24px -10px rgba(0,0,0,.5);opacity:0;animation:gqr .6s forwards 3.4s;display:flex;gap:6px;align-items:center}
.gq-bd i{width:8px;height:8px;border-radius:50%;background:#34A853;animation:pul 1.4s infinite}
.gq-mp{display:grid;grid-template-columns:110px minmax(0,1fr);gap:10px;align-items:center}
.gq-mp .m{height:86px;border-radius:12px;background:#E8EEF2;background-image:linear-gradient(90deg,rgba(255,255,255,.8) 2px,transparent 2px),linear-gradient(rgba(255,255,255,.8) 2px,transparent 2px);background-size:26px 26px;position:relative}
.gq-mp .m i{position:absolute;left:46%;top:30%;width:16px;height:16px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:var(--acc2);box-shadow:0 0 0 6px rgba(181,83,43,.18);animation:pul 1.6s infinite}
.gq-st{color:#E37400;font-size:12.5px}
@media (max-width:900px){.gq{justify-self:center;margin-top:28px}}
@media (max-width:734px){.gq{padding:14px;border-radius:20px}.gq-r b{font-size:15.5px}.gq-bd{right:8px;top:-16px;font-size:12px}.gq-tabs{gap:12px;font-size:12px}.gq-g{font-size:19px}.gq-q{font-size:13.5px;padding:8px 12px}}
'''
EXTRA += GQ_CSS
def _gq(q, cuerpo, badge):
    return f'''<div class="gq" aria-label="Ejemplo de búsqueda en Google"><span class="gq-bd"><i></i>{badge}</span>
<div class="gq-top"><span class="gq-g"><i>G</i><i>o</i><i>o</i><i>g</i><i>l</i><i>e</i></span><div class="gq-q">{S("search")}<span><span class="gq-t">{q}</span><span class="gq-c"></span></span></div></div>
<div class="gq-tabs"><b>Todo</b><span>Maps</span><span>Imágenes</span><span>Videos</span><span>Noticias</span></div>{cuerpo}</div>'''
_seo_body = '''<div class="gq-r y" style="--d:2.4s"><div class="gq-mp"><div class="m"><i></i></div><div><small><i></i>Tu empresa</small><b>Tu empresa · Consultoría</b><p><span class="gq-st">★★★★★ 4,9</span> · Abierto · A 1,2 km</p></div></div></div>
<div class="gq-r y" style="--d:2.9s"><small><i></i><span>tuempresa.com › servicio</span></small><b>Tu servicio en tu ciudad | Tu empresa</b><p>Lo que buscan, explicado claro. Casos reales, preguntas frecuentes y un siguiente paso.</p></div>
<div class="gq-r o" style="--d:3.3s"><small><i></i><span>competencia.com</span></small><b>Inicio · Competencia</b><p>Bienvenidos a nuestra página web…</p></div>'''
_ads_body = '''<div class="gq-r y" style="--d:2.4s"><p class="gq-sp">Patrocinado</p><small><i></i><span>tuempresa.com › cotiza</span></small><b>Tu servicio hoy · Cotiza en 2 minutos</b><p>Atención inmediata y casos reales. Agenda tu cita sin compromiso.</p><div class="gq-sl"><span>Cotizar</span><span>Servicios</span><span>Casos</span><span>Contacto</span></div></div>
<div class="gq-r o" style="--d:3s"><p class="gq-sp">Patrocinado</p><small><i></i><span>competencia.com</span></small><b>Competencia · Servicios generales</b><p>Conoce nuestros servicios…</p></div>'''
DISENO['posicionamiento-seo']['vis_html'] = _gq('consultora de ventas cerca de mí', _seo_body, '1.º en Google · sin pagar el clic')
DISENO['experta-google-ads']['vis_html'] = _gq('servicio que vendes cerca de mí', _ads_body, 'Solo pagas si te eligen')

GQ2_CSS = '''
.gq.wide{max-width:780px;justify-self:auto;margin:40px auto 0;animation:none}
.gq.wide .gq-r{animation-timeline:view();animation-range:entry 0% cover 30%;animation-delay:0s}
.gq.wide .gq-t{animation-timeline:view();animation-range:entry 10% cover 35%;animation-delay:0s}
.gq-paa{border-top:1px solid #EBEBEB;margin-top:12px;padding-top:10px}
.gq-paa h5{margin:0 0 6px;font:500 16px Arial,"Inter",sans-serif;color:#202124}
.gq-paa div{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #EBEBEB;padding:11px 4px;font-size:14px;color:#202124}
.gq-paa div::after{content:"⌄";color:#5F6368}
.gq-lc{display:flex;flex-direction:column;gap:8px}
.gq-lc div{display:flex;justify-content:space-between;gap:10px;font-size:13px;color:#4D5156}
.gq-lc b{font:500 14px Arial,sans-serif!important;color:#202124!important;margin:0!important}
'''
EXTRA += GQ2_CSS
def e_serp(p, d):
    cuerpo = f'''<div class="gq-r y"><p class="gq-sp">Patrocinado</p><small><i></i><span>tuempresa.com › diagnostico</span></small><b>Experta en Google Ads | Campañas que venden</b><p>Pagas por clientes, no por clics. Auditoría y gestión de tu cuenta. Pide tu diagnóstico.</p><div class="gq-sl"><span>Solicitar diagnóstico</span><span>Casos reales</span><span>Planes</span><span>Cómo trabajo</span></div></div>
<div class="gq-r o"><p class="gq-sp">Patrocinado</p><small><i></i><span>agencia-generica.com</span></small><b>Agencia de marketing digital · Todo en uno</b><p>Redes sociales, diseño y publicidad. Planes desde el primer mes…</p></div>
<div class="gq-r o"><p class="gq-sp">Patrocinado</p><small><i></i><span>cursosads.com</span></small><b>Aprende Google Ads en 7 días · Curso online</b><p>Certifícate y maneja tus propias campañas…</p></div>
<div class="gq-r"><div class="gq-mp"><div class="m"><i></i></div><div class="gq-lc"><div><b>Tu empresa</b><span class="gq-st">★ 4,9</span></div><div><b>Agencia A</b><span>★ 4,1</span></div><div><b>Consultor B</b><span>★ 3,8</span></div></div></div></div>
<div class="gq-r o"><small><i></i><span>es.wikipedia.org › Google_Ads</span></small><b>Google Ads – Wikipedia, la enciclopedia libre</b><p>Google Ads es el servicio de publicidad de Google…</p></div>
<div class="gq-r o"><small><i></i><span>directorio-empresas.com</span></small><b>Los 10 mejores especialistas en Google Ads de 2026</b><p>Compara agencias, opiniones y precios…</p></div>
<div class="gq-paa"><h5>Más preguntas</h5><div>¿Cuánto cobra un especialista en Google Ads?</div><div>¿Conviene contratar una agencia o una consultora?</div><div>¿Cuánto tarda en dar resultados Google Ads?</div></div>'''
    q = 'especialista en google ads cerca de mí'
    serp = f'''<div class="gq wide rv" aria-label="Ejemplo de resultados de Google"><div class="gq-top"><span class="gq-g"><i>G</i><i>o</i><i>o</i><i>g</i><i>l</i><i>e</i></span><div class="gq-q">{S("search")}<span><span class="gq-t">{q}</span><span class="gq-c"></span></span></div></div>
<div class="gq-tabs"><b>Todo</b><span>Maps</span><span>Imágenes</span><span>Videos</span><span>Noticias</span><span>Más</span></div><p style="margin:0 0 4px;font-size:12.5px;color:#70757A">Cerca de 2.430.000 resultados (0,41 segundos)</p>{cuerpo}</div>'''
    return f'''<section class="scr tech"><p class="mono-l rv"><i></i>Así te encuentran</p><h2 class="rv">Primero en Google.<br><span class="gt">Frente a quien quiere contratar.</span></h2>{serp}
<div class="x-neg"><div class="fu"><h3>{S("filter")}Bloqueo a quien no compra</h3><div class="x-chips"><span>gratis</span><span>curso</span><span>qué es</span><span>empleo</span><span>tutorial</span><span>pdf</span><span>sueldo</span></div></div>
<div class="en"><h3>{S("target")}Apuesto a quien contrata</h3><div class="x-chips"><span>agencia</span><span>contratar</span><span>precio</span><span>especialista</span><span>cotización</span><span>cerca de mí</span></div></div></div></section>'''
ESP['serp'] = e_serp

# ---------- Ventas: embudo interactivo ----------
FN_CSS = '''
.fn{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:28px;align-items:center;width:min(1120px,100%);margin:44px auto 0;text-align:left}
.fn-f{display:flex;flex-direction:column;align-items:center;gap:8px;position:relative}
.fn-s{all:unset;box-sizing:border-box;cursor:pointer;width:var(--w);min-height:64px;border-radius:16px;background:linear-gradient(90deg,color-mix(in srgb,var(--c) 88%,#fff),var(--c));color:#fff;display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 20px;position:relative;overflow:hidden;transition:transform .3s,box-shadow .3s,filter .3s;animation:fnw 1s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d);animation-timeline:view();animation-range:entry 0% cover 35%}
@keyframes fnw{from{width:18%;opacity:0}}
.fn-s:hover,.fn-s:focus-visible{transform:scale(1.03);box-shadow:0 18px 34px -16px var(--c)}
.fn-s[aria-pressed=true]{box-shadow:0 0 0 3px #fff,0 0 0 6px var(--c);transform:scale(1.04)}
.fn-s b{font:600 clamp(20px,2.2vw,28px)/1 "Inter Tight",sans-serif;font-variant-numeric:tabular-nums}
.fn-s span{font:600 15px/1.2 "Inter",sans-serif}
.fn-s small{display:block;font:500 12px "JetBrains Mono",monospace;opacity:.85;margin-top:3px}
.fn-s::after{content:"";position:absolute;top:0;bottom:0;width:40%;left:-45%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.28),transparent);animation:fnsh 3.2s infinite;animation-delay:var(--d)}
@keyframes fnsh{60%,100%{left:110%}}
.fn-dots{position:absolute;inset:0;pointer-events:none}
.fn-dots i{position:absolute;top:-10px;left:var(--x);width:9px;height:9px;border-radius:50%;background:var(--acc2);opacity:0;animation:fnd 3.4s linear infinite;animation-delay:var(--t)}
@keyframes fnd{0%{opacity:0;transform:translate(0,0)}8%{opacity:.9}70%{opacity:.8}100%{opacity:0;transform:translate(var(--dx),calc(var(--h) * 1px))}}
.fn-p{background:#fff;border:1px solid var(--rule);border-radius:24px;padding:26px;box-shadow:0 40px 70px -45px rgba(20,17,15,.4);min-height:280px}
.fn-p .tg{font:500 12px "JetBrains Mono",monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--acc2)}
.ap .fn-p h3{font:600 clamp(24px,2.6vw,32px)/1.1 "Inter Tight",sans-serif;letter-spacing:-0.03em;margin:8px 0 10px}
.fn-p p{margin:0 0 14px;font-size:16.5px;line-height:1.5;color:var(--gray)}
.fn-p ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.fn-p li{display:flex;gap:10px;font-size:15.5px;line-height:1.4}.fn-p li::before{content:"✓";color:var(--acc2);font-weight:700}
.fn-p .rt{display:flex;gap:10px;align-items:baseline;margin-top:16px;padding-top:14px;border-top:1px solid var(--rule)}
.fn-p .rt b{font:600 34px/1 "Inter Tight",sans-serif;color:var(--acc2)}.fn-p .rt span{font-size:14px;color:var(--gray)}
.fn-p>div{animation:fade .45s both}
.fn-h{text-align:center;font-size:14px;color:var(--gray);margin:14px 0 0}
@media (max-width:860px){.fn{grid-template-columns:minmax(0,1fr)}.fn-s{padding:10px 14px;min-height:56px}.fn-s span{font-size:13.5px}.fn-p{min-height:0}}
'''
EXTRA += FN_CSS
ETAPAS_FN = [
 ('Contactos', 1000, 'Llegan de Google, Meta, la web y recomendados.', 'Atraer', ['Publicidad que trae a quien busca comprar', 'Formularios que filtran desde el inicio', 'Cada contacto entra solo al CRM con su origen'], None),
 ('Respondidos', 820, 'Nadie espera: respuesta en minutos, con IA o con tu equipo.', 'Atender', ['Respuesta automática al instante', 'Guion de primera conversación', 'Alertas si alguien queda sin respuesta'], 82),
 ('Calificados', 410, 'Separamos a quien compra de quien solo pregunta.', 'Filtrar', ['Preguntas que califican presupuesto y urgencia', 'Etiquetas por interés y canal', 'Seguimiento con fecha para cada uno'], 50),
 ('Cita o propuesta', 160, 'La conversación se convierte en una reunión o una cotización.', 'Cerrar', ['Agenda con recordatorios automáticos', 'Propuesta clara con siguiente paso', 'Seguimiento a las 24 h y a los 3 días'], 39),
 ('Ventas', 48, 'Y sabes de qué canal vino cada venta y cuánto costó.', 'Medir', ['Venta registrada con su origen', 'Costo por cliente por canal', 'Remarketing para recompra y referidos'], 30),
]
def e_embudo(p, d):
    cols = ['#E8A27F', '#D98A62', '#C8714A', '#B5532B', '#1D1D1F']
    ws = [100, 84, 68, 52, 38]
    st = ''.join(f'<button class="fn-s" type="button" aria-pressed="{"true" if i == 0 else "false"}" data-i="{i}" style="--w:{ws[i]}%;--c:{cols[i]};--d:{i*0.12:.2f}s"><span>{n}<small>{"" if r is None else f"{r}% avanza"}</small></span><b data-c="{v}">{v:,}</b></button>'.replace(',', '.') for i, (n, v, _, _, _, r) in enumerate(ETAPAS_FN))
    dots = ''.join(f'<i style="--x:{12+ (k*13)%76}%;--t:{k*0.42:.2f}s;--dx:{(50-(12+(k*13)%76))*0.6:.0f}%;--h:{300 if k%3 else 360}"></i>' for k in range(8))
    import json
    data = json.dumps([dict(n=n, t=t, f=f, l=l, r=r) for n, v, t, f, l, r in ETAPAS_FN], ensure_ascii=False)
    return f'''<section class="scr light tech"><p class="mono-l rv"><i></i>Tu embudo de ventas</p><h2 class="rv">De mil contactos<br><span class="gt">a ventas que se miden.</span></h2>
<p class="sub rv" style="max-width:52ch">Cada etapa filtra. Mi trabajo es que en cada una pase más gente y que nadie se pierda en el camino. Toca una etapa.</p>
<div class="fn"><div class="fn-f"><div class="fn-dots" aria-hidden="true">{dots}</div>{st}</div><div class="fn-p" aria-live="polite"></div></div>
<p class="src">Ejemplo ilustrativo con datos ficticios.</p>
<script>(function(){{var D={data},s=document.querySelectorAll('.fn-s'),p=document.querySelector('.fn-p'),cur=0,auto=true;
function ver(i){{cur=i;s.forEach(function(b,k){{b.setAttribute('aria-pressed',k===i)}});var e=D[i];
p.innerHTML='<div><span class="tg">Etapa '+(i+1)+' · '+e.f+'</span><h3>'+e.n+'</h3><p>'+e.t+'</p><ul>'+e.l.map(function(x){{return '<li>'+x+'</li>'}}).join('')+'</ul>'+(e.r?'<div class="rt"><b>'+e.r+'%</b><span>de la etapa anterior llega hasta aquí</span></div>':'<div class="rt"><b>100%</b><span>de los contactos, con su origen registrado</span></div>')+'</div>'}}
s.forEach(function(b){{b.onclick=function(){{auto=false;ver(+b.dataset.i)}}}});ver(0);
setInterval(function(){{if(auto&&p.getBoundingClientRect().top<innerHeight)ver((cur+1)%D.length)}},3800);}})();</script></section>'''
ESP['kanban'] = e_embudo

EXTRA += '''
.hero1.x-dark{padding-bottom:0 !important;justify-content:flex-end !important}
.x-dark .hero-g{align-items:end}
.x-dark .hero-t{align-self:center;padding-bottom:150px}
.x-dark .x-pic{align-self:end;margin:0;max-width:460px;justify-self:end;width:100%}
.x-dark .x-pic img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:50% 100%;-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent),linear-gradient(180deg,transparent 0,#000 16%);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent),linear-gradient(180deg,transparent 0,#000 16%);mask-composite:intersect}
@media (max-width:900px){.x-dark .hero-t{padding-bottom:28px}.x-dark .x-pic{justify-self:center;max-width:340px}}
'''
EXTRA += '''
.gq-top{flex-wrap:wrap}
.gq-q{flex:1 1 240px;white-space:nowrap;overflow:hidden}
.gq-q>span{display:flex;align-items:center;min-width:0;overflow:hidden;white-space:nowrap}
.gq-t{flex:0 1 auto;min-width:0;text-overflow:clip}
.gq-c{flex:none;margin-left:1px}
.gq-sl{flex-wrap:nowrap;overflow:hidden}.gq-sl span{flex:none}
'''
EXTRA += '''
.gq .gq-t,.gq .gq-q,.gq .gq-q>span{white-space:nowrap !important}
@media (max-width:980px){.hero-g:has(.gq){grid-template-columns:minmax(0,1fr) !important}.hero-g:has(.gq) .gq{justify-self:center;max-width:560px}}
'''

# ---- Páginas web: ejemplos reales de la web del estudio de fotografía ----
from PIL import Image as _ImW
WEB_EJ = [
 ('web-ejemplo-pagina-videografo-bodas.jpg', 'davidrochephotography.mx/videografo-de-bodas', 'Servicio', 'Una página por servicio', 'Título con la búsqueda exacta de Google, una foto que lo cuenta todo y migas de pan para no perderse.', 'Página de servicio de videógrafo de bodas con foto principal a todo el ancho'),
 ('web-ejemplo-pagina-primera-comunion.jpg', 'davidrochephotography.mx/fotografia-primera-comunion', 'Servicio', 'Cada evento, su página', 'Primera comunión, bautizo, XV años y bodas. Cada una entra a Google con sus propias palabras.', 'Página de fotografía de primera comunión con foto en la iglesia'),
 ('web-ejemplo-invitaciones-digitales.jpg', 'davidrochephotography.mx/invitaciones-digitales', 'Producto', 'Catálogo que se vende solo', 'Diseños a la vista, dos caminos claros y un botón para pedirla. Sin llamadas ni idas y vueltas.', 'Catálogo de invitaciones digitales con cuatro diseños para boda y XV años'),
 ('web-ejemplo-pagina-sesion-pareja.jpg', 'davidrochephotography.mx/sesion-de-fotos-de-pareja', 'Servicio', 'Servicios de temporada baja', 'Páginas para vender sesiones de pareja y preboda en los meses tranquilos.', 'Página de sesión de fotos de pareja y preboda'),
 ('web-ejemplo-portada-revista.jpg', 'davidrochephotography.mx', 'Portada', 'Portada tipo revista', 'Cada servicio con su foto y su título. El cliente elige por dónde entrar en un vistazo.', 'Portada de la web del estudio de fotografía con diseño tipo revista'),
]
_WD = {f: _ImW.open(OUT + 'img/' + f).size for f, *_ in WEB_EJ}
WD_CSS = '''
.wd{display:grid;grid-template-columns:300px minmax(0,1fr);gap:28px;--W:min(1120px,calc(100vw - 48px));width:var(--W);max-width:none;margin:34px 0 0 calc((100% - var(--W))/2);text-align:left;align-items:start}
.wd-l{display:flex;flex-direction:column;gap:8px}
.wd-b{all:unset;box-sizing:border-box;cursor:pointer;display:block;padding:14px 16px;border-radius:16px;border:1px solid var(--line,#E7E2DC);background:#fff;transition:background .25s,border-color .25s,box-shadow .25s}
.wd-b small{display:block;font:600 11px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--acc,#B5532B);margin-bottom:4px}
.wd-b b{display:block;font:600 16px/1.25 "Inter Tight",sans-serif;color:#14110F}
.wd-b p{margin:6px 0 0;font:14px/1.45 "Inter",sans-serif;color:#5b5550;display:none}
.wd-b[aria-pressed=true]{border-color:var(--acc,#B5532B);background:color-mix(in srgb,var(--acc,#B5532B) 7%,#fff);box-shadow:0 18px 36px -26px rgba(181,83,43,.6)}
.wd-b[aria-pressed=true] p{display:block}
.wd-b:focus-visible{outline:2px solid var(--acc,#B5532B);outline-offset:2px}
.wd-f{border-radius:18px;overflow:hidden;background:#fff;border:1px solid #E7E2DC;box-shadow:0 40px 80px -50px rgba(20,17,15,.5)}
.wd-f .bar{display:flex;align-items:center;gap:6px;padding:10px 14px;background:#F5F2EE;border-bottom:1px solid #E7E2DC}
.wd-f .bar i{width:10px;height:10px;border-radius:50%;background:#D9D3CC}.wd-f .bar i:first-child{background:#E8775F}.wd-f .bar i:nth-child(2){background:#E9B949}.wd-f .bar i:nth-child(3){background:#6CC070}
.wd-f .bar span{margin-left:10px;flex:1;min-width:0;background:#fff;border-radius:999px;padding:5px 12px;font:12.5px "JetBrains Mono",monospace;color:#5b5550;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.wd-v{position:relative;aspect-ratio:1200/660;background:#fff}
.wd-v img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 0;opacity:0;transition:opacity .5s ease}
.wd-v img.on{opacity:1}
.wd-n{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:14px;font:13px "Inter",sans-serif;color:#5b5550}
.wd-n a{color:var(--acc,#B5532B);font-weight:600;text-decoration:none}
@media (max-width:900px){.wd{grid-template-columns:minmax(0,1fr);gap:16px;--W:calc(100vw - 36px)}.wd-l{flex-direction:row;overflow-x:auto;scrollbar-width:none;margin:0 -18px;padding:0 18px 4px}.wd-l::-webkit-scrollbar{display:none}.wd-b{flex:none;padding:10px 14px}.wd-b p{display:none !important}.wd-b b{font-size:14.5px;white-space:nowrap}}
.wd-cap{display:none;margin:12px 2px 0;font:15px/1.5 "Inter",sans-serif;color:#3d3833}
@media (max-width:900px){.wd-cap{display:block}}
'''
EXTRA += WD_CSS
def e_webdrp(p, d):
    btn = ''.join(f'<button class="wd-b" type="button" data-i="{i}" aria-pressed="{"true" if i == 0 else "false"}"><small>{tg}</small><b>{t}</b><p>{tx}</p></button>' for i, (f, u, tg, t, tx, alt) in enumerate(WEB_EJ))
    imgs = ''.join(f'<img src="img/{f}" alt="{alt}" width="{_WD[f][0]}" height="{_WD[f][1]}" loading="lazy" decoding="async" class="{"on" if i == 0 else ""}">' for i, (f, u, tg, t, tx, alt) in enumerate(WEB_EJ))
    urls = '[' + ','.join('"' + u + '"' for f, u, *_ in WEB_EJ) + ']'
    caps = '[' + ','.join('"' + tx + '"' for f, u, tg, t, tx, alt in WEB_EJ) + ']'
    return f'''<section class="scr light"><p class="eye rv">Caso real · estudio de fotografía</p><h2 class="rv">Una web completa,<br><span class="gt">página por página.</span></h2>
<p class="sub rv" style="max-width:54ch">Así quedó la web de David Roche Photography: portada, una página por servicio y un catálogo que vende solo. Toca cada página para verla.</p>
<div class="wd rv"><div class="wd-l" role="group" aria-label="Páginas de ejemplo">{btn}</div>
<div><div class="wd-f"><div class="bar"><i></i><i></i><i></i><span class="wd-u">{WEB_EJ[0][1]}</span></div><div class="wd-v">{imgs}</div></div><p class="wd-cap">{WEB_EJ[0][4]}</p>
<div class="wd-n"><span>Capturas de la web publicada.</span><a href="https://davidrochephotography.mx/" target="_blank" rel="noopener">Verla en vivo →</a></div></div></div>
<script>(function(){{var U={urls},C={caps},b=document.querySelectorAll('.wd-b'),im=document.querySelectorAll('.wd-v img'),u=document.querySelector('.wd-u'),c=document.querySelector('.wd-cap'),cur=0,auto=true;
function ver(i){{cur=i;b.forEach(function(x,k){{x.setAttribute('aria-pressed',k===i)}});im.forEach(function(x,k){{x.classList.toggle('on',k===i);if(k===i)x.loading='eager'}});u.textContent=U[i];c.textContent=C[i];var L=b[i].parentNode;if(L.scrollWidth>L.clientWidth)L.scrollTo({{left:b[i].offsetLeft-L.offsetLeft-18,behavior:'smooth'}})}}
b.forEach(function(x){{x.onclick=function(){{auto=false;ver(+x.dataset.i)}}}});
setInterval(function(){{var r=c.getBoundingClientRect();if(auto&&r.top<innerHeight&&r.bottom>0)ver((cur+1)%U.length)}},4200);}})();</script></section>'''
ESP['web'] = e_webdrp

# ---- Casos con foto y logo del negocio (como en la web anterior) ----
CASO_IMG = {
 'viajes': ('caso-agencia-viajes-logo.jpg', 'Bus de la agencia de viajes con su logo'),
 'estetica_fl': ('caso-consultorio-estetico-logo.jpg', 'Médico en su consultorio estético con el logo del consultorio'),
 'cierre': ('caso-consultorio-estetico-logo.jpg', 'Médico en su consultorio estético con el logo del consultorio'),
 'plantas_g': ('caso-tienda-plantas-logo.jpg', 'Tienda de plantas por dentro, con su logo'),
 'plantas_e': ('caso-tienda-plantas-logo.jpg', 'Tienda de plantas por dentro, con su logo'),
 'clinica_uy': ('caso-clinica-dental-logo.jpg', 'Dentista atendiendo a un paciente, con el logo de la clínica'),
 'clinica_est': ('caso-clinica-estetica-dental-logo.jpg', 'Equipo de odontología estética atendiendo a un paciente, con el logo de la clínica'),
 'floreria': ('blog-floreria-arreglo-flores.jpg', 'Florista armando un arreglo de flores en su tienda'),
}
_CD = {v[0]: _ImW.open(OUT + 'img/' + v[0]).size for v in CASO_IMG.values()}
EXTRA += '''
.x-cs.k3{grid-template-columns:repeat(3,minmax(0,1fr))}.x-cs.k2{grid-template-columns:repeat(2,minmax(0,1fr));width:min(820px,100%)}
.x-c1.ph{padding:0;overflow:hidden;gap:0}
.x-c1.ph figure{margin:0;position:relative;aspect-ratio:4/3;background:linear-gradient(160deg,#fff,color-mix(in srgb,var(--acc2) 10%,#fff));display:flex;align-items:center;justify-content:center;padding:14px;border-bottom:1px solid var(--rule)}
.x-c1.ph figure img{position:absolute;inset:12px;width:calc(100% - 24px);height:calc(100% - 24px);object-fit:contain;display:block}
.x-c1.ph figure.fl img{width:100%;height:100%;object-fit:contain}
.x-c1.ph .bd{padding:22px 24px 26px;display:flex;flex-direction:column;gap:10px;flex:1}
@media (max-width:900px){.x-cs.k3,.x-cs.k2{grid-template-columns:minmax(0,1fr);width:min(520px,100%)}}
'''
# Marcas con nombre: captura de su web (pedido de Yinet). Clínicas: foto del rubro, sin logo ni nombre.
CASO_WEB = {'plantas_g': ('caso-brote-web.jpg', 'Web de la tienda de plantas Brote', 'www.brote.uy'),
            'plantas_e': ('caso-brote-web.jpg', 'Web de la tienda de plantas Brote', 'www.brote.uy'),
            'viajes': ('caso-gallo-travel-web.jpg', 'Web de la agencia Gallo Travel', 'gallotravelagency.us')}
CASO_MOCK = {'clinica_est': ('carillas dentales montevideo', 'Clínica estética dental · Montevideo', 'Carillas y diseño de sonrisa | Primera consulta de evaluación', 'Agenda tu evaluación. Tratamientos estéticos con plan a tu medida.'),
             'estetica_fl': ('tratamientos faciales cerca de mí', 'Consultorio estético', 'Tratamientos faciales | Evaluación con el médico', 'Resultados naturales y plan a tu medida. Agenda tu cita.'),
             'cierre': ('tratamientos faciales cerca de mí', 'Consultorio estético', 'Tratamientos faciales | Evaluación con el médico', 'Resultados naturales y plan a tu medida. Agenda tu cita.'),
             'clinica_uy': ('ig', 'consultorio · Publicidad', '¿Hace cuánto no te haces un control?', 'Enviar mensaje')}
CASO_PF = {'plantas_g': 'portafolio-brote.html', 'plantas_e': 'portafolio-brote.html', 'viajes': 'portafolio-gallo-travel.html', 'clinica_est': 'portafolio-clinicas-dentales-montevideo.html'}
EXTRA += '''
.x-c1.ph figure.wb{aspect-ratio:auto;padding:0;display:block;background:#fff}
.x-c1.ph figure.wb img{position:static;width:100%;height:auto;object-fit:cover;aspect-ratio:16/7;object-position:left top}
.x-c1.ph figure.gm{aspect-ratio:auto;flex-direction:column;align-items:stretch;justify-content:center;gap:12px;padding:22px 18px;min-height:0;text-align:left}
.x-c1.ph figure.gm .q{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--rule);border-radius:999px;padding:9px 14px;font-size:14px;box-shadow:0 8px 20px -14px rgba(20,17,15,.3)}
.x-c1.ph figure.gm .q svg{width:16px;height:16px;color:#8a817a;flex:none}
.x-c1.ph figure.gm .ad{background:#fff;border-radius:12px;padding:12px 14px;border:1px solid var(--rule)}
.x-c1.ph figure.gm .ad small{display:block;font:400 11.5px 'Inter',sans-serif;letter-spacing:0;text-transform:none;color:#5a524c}.x-c1.ph figure.gm .ad small .sp{font-weight:700;color:#202124}
.x-c1.ph figure.gm .ad strong{display:block;margin-top:4px;color:#1a4fbf;font:500 15px/1.3 "Inter",sans-serif}
.x-c1.ph figure.gm .ad p{margin:4px 0 0;font-size:12.5px;line-height:1.4;color:#5a524c}
.x-c1.ph .bar{display:flex;align-items:center;gap:5px;padding:8px 12px;border-bottom:1px solid var(--rule);background:#faf7f4}
.x-c1.ph .bar i{width:7px;height:7px;border-radius:50%;background:#e2d8cf}
.x-c1.ph .bar span{margin-left:8px;font:500 11px "JetBrains Mono",monospace;color:#8a817a}
.x-c1.ph .bd a+a{margin-top:-4px}
.x-pf{display:inline-flex;margin:32px auto 0;padding:13px 24px;border-radius:999px;background:var(--ink);color:#fff !important;font-weight:600;text-decoration:none;font-size:15.5px}.x-pf:hover{background:var(--acc2)}
.x-c1.ph figure.ig .ad{padding:12px}.x-c1.ph figure.ig small{display:flex;align-items:center;gap:7px}.x-c1.ph figure.ig small i{width:22px;height:22px;border-radius:50%;background:linear-gradient(45deg,#F58529,#DD2A7B,#8134AF);flex:none}
.x-c1.ph figure.ig .ph{margin-top:10px;border-radius:10px;aspect-ratio:16/7;background:linear-gradient(150deg,#EAF2F4,#D7E6EA);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;text-align:center;padding:10px}
.x-c1.ph figure.ig .ph svg{width:26px;height:26px;color:#2B6F82}.x-c1.ph figure.ig .ph p{margin:0;font:600 15px/1.25 "Inter Tight",sans-serif;color:#17303A}
.x-c1.ph figure.ig strong.cta{display:block;margin-top:10px;text-align:center;background:#0866FF;color:#fff;border-radius:8px;padding:8px;font:600 13px "Inter",sans-serif}
'''
def e_casos(p, d):
    cards = ''
    for k in d['casos']:
        ic, rub, num, t, li, url = CASOS[k]
        lis = ''.join(f'<li>{x}</li>' for x in li)
        a = f'<a href="{url}" target="_blank" rel="noopener">Leer el caso completo →</a>' if url else ''
        f, alt = CASO_IMG[k]; w, h = _CD[f]
        wb = CASO_WEB.get(k)
        if not url:
            a = f'<a href="{CASO_PF.get(k, "portafolio.html")}">Ver en el portafolio →</a>'
        if wb:
            f, alt, dom = wb; w, h = _ImW.open(OUT + 'img/' + f).size
            fig = f'<figure class="wb"><div class="bar"><i></i><i></i><i></i><span>{dom.replace("www.", "")}</span></div><img src="img/{f}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"></figure>'
        else:
            fig = f'<figure><img src="img/{f}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"></figure>'
            if k in CASO_MOCK and CASO_MOCK[k][0] == 'ig':
                _, u, ti, cta = CASO_MOCK[k]
                fig = f'<figure class="gm ig" aria-label="Ejemplo de anuncio en Instagram"><div class="ad"><small><i></i><span class="sp">{u.split(" · ")[0]}</span> · {u.split(" · ")[1]}</small><div class="ph">{S("cal")}<p>{ti}</p></div><strong class="cta">{cta}</strong></div></figure>'
            elif k in CASO_MOCK:
                q, u, ti, de = CASO_MOCK[k]
                fig = f'<figure class="gm" aria-label="Ejemplo de anuncio de búsqueda en Google"><div class="q">{S("search")}<span>{q}</span></div><div class="ad"><small><span class="sp">Patrocinado</span> · {u}</small><strong>{ti}</strong><p>{de}</p></div></figure>'
        cards += f'<article class="x-c1 ph rv">{fig}<div class="bd"><small>{S(ic)}{rub}</small><b>{num}</b><h3>{t}</h3><ul>{lis}</ul>{a}</div></article>'
    tit = d.get('casos_t', ('Casos reales.', 'Resultados medibles.'))
    n = len(d['casos'])
    return f'<section class="scr light tech"><p class="mono-l rv"><i></i>Casos de clientes</p><h2 class="rv">{tit[0]}<br><span class="gt">{tit[1]}</span></h2><div class="x-cs k{n}">{cards}</div><a class="x-pf rv" href="portafolio.html">Ver todos los casos en el portafolio →</a><p class="src">Resultados reales de negocios que acompaño. Cada negocio es distinto.</p></section>'
ESP['casos'] = e_casos
EXTRA += '''
.x-dark .x-pic img{aspect-ratio:auto !important;object-fit:fill !important;height:auto !important;-webkit-mask-image:none !important;mask-image:none !important;border-radius:22px 22px 0 0}
.x-dark .x-pic{max-width:400px}
@media (max-width:900px){.x-dark .x-pic{max-width:300px}}
'''

EXTRA += '''
.sx-fl span small{display:block;margin-top:4px;font:400 12.5px/1.35 "Inter",sans-serif;letter-spacing:0;text-transform:none;opacity:.75}
'''
EXTRA += '''
@media (max-width:734px){.sx-fl{flex-direction:column !important;align-items:stretch !important;flex-wrap:nowrap !important;gap:6px !important}.sx-fl span{width:auto !important;text-align:center}.sx-fl em{align-self:center;line-height:1;margin:0}}
'''

# Caso real de ecommerce: tienda de moda de Sarah Guilhem (Uruguay). Sin cifras de ventas de la clienta.
def e_casotienda(p, d):
    flujo = [('chart', 'Análisis de mercado'), ('mega', 'Instagram'), ('search', 'Google'), ('bag', 'Tienda Shopify'), ('msg', 'Correos y push')]
    fl = ''.join(f'<span class="rv" style="--i:{i}">{S(ic)}<b>{t}</b></span>' for i, (ic, t) in enumerate(flujo))
    hechos = [('chart', 'Análisis de mercado.'),
              ('mega', 'Publicidad en Instagram y Google.'),
              ('msg', 'Correos y avisos push.'),
              ('bag', 'Estructura de la tienda en Shopify.'),
              ('layout', 'Experiencia de usuario y diseño web.')]
    li = ''.join(f'<li>{S(i)}<span>{t}</span></li>' for i, t in hechos)
    hb = [('search', 'Google Ads: Shopping y búsqueda.'),
          ('mega', 'Meta Ads: Instagram y Facebook.'),
          ('target', 'Campañas de temporada: Black Friday y Navidad.')]
    lb = ''.join(f'<li>{S(i)}<span>{t}</span></li>' for i, t in hb)
    return f'''<section class="scr"><p class="eye rv">Casos reales</p><h2 class="rv">Tiendas en Uruguay.<br><span class="gt">De punta a punta.</span></h2>
<div class="x-cs2"><figure class="rv"><img src="img/caso-tienda-moda.jpg" alt="Tienda online Sarah Guilhem: vestidos, camisas y cardigans" width="1280" height="699" loading="lazy" decoding="async"></figure>
<div class="rv"><span class="tg">Sarah Guilhem · moda femenina · Montevideo, Uruguay</span><h3>Publicidad, tienda y recompra bajo una sola dirección.</h3><ul>{li}</ul>
<a href="https://sarahguilhem.com" target="_blank" rel="noopener">Ver sarahguilhem.com →</a></div></div>
<div class="x-fl6">{fl}</div>
<div class="x-cs2 x-inv"><figure class="rv"><img src="img/caso-brote-web.jpg" alt="Tienda online Brote: plantas y macetas en Montevideo" width="1280" height="529" loading="lazy" decoding="async"></figure>
<div class="rv"><span class="tg">Brote · tienda de plantas · Montevideo, Uruguay</span><h3>Google y Meta trabajando juntos para vender.</h3><ul>{lb}</ul>
<a href="https://www.brote.uy" target="_blank" rel="noopener">Ver brote.uy →</a></div></div></section>'''

EXTRA += '''
.x-inv{margin-top:72px;grid-template-columns:1fr 1.1fr}.x-inv figure{order:2}
@media (max-width:734px){.x-inv{grid-template-columns:minmax(0,1fr);margin-top:56px}.x-inv figure{order:0}}
.x-fl6{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;width:min(1080px,100%);margin:40px auto 0;position:relative}
.x-fl6 span{display:inline-flex;align-items:center;gap:8px;padding:11px 16px;border-radius:999px;background:#fff;border:1px solid var(--rule);font-size:15px;position:relative;animation:fl6 4.8s ease-in-out infinite;animation-delay:calc(var(--i)*.8s)}
.x-fl6 span svg{width:18px;height:18px;color:var(--acc2)}
.x-fl6 span b{font-weight:600}
.x-fl6 span:not(:last-child)::after{content:"→";margin-left:6px;color:var(--acc2);opacity:.6}
@keyframes fl6{0%,70%,100%{box-shadow:0 0 0 0 rgba(180,100,60,0);transform:none}12%{box-shadow:0 0 0 6px rgba(180,100,60,.14);transform:translateY(-3px)}}
@media (prefers-reduced-motion:reduce){.x-fl6 span{animation:none}}
@media (max-width:734px){.x-fl6{gap:8px}.x-fl6 span{font-size:13.5px;padding:9px 12px}}
'''
ESP['casotienda'] = e_casotienda
DISENO['gestion-ecommerce']['orden'] = ['tienda', 'casotienda', 'incluye', 'pasos', 'casos', 'faq', 'cierre']

# Carrusel de tiendas: ejemplos de rubros con lo que Google Ads puede lograr. Cifras solo del caso real (sin nombre).
def e_carrusel(p, d):
    real = ('cart', 'Tienda de plantas', '«plantas de interior»', '+60 % de conversiones desde Google Ads', '+20 % de ventas en Black Friday y Navidad')
    ej = [('bag', 'Moda y accesorios', '«vestido midi negro»', 'Cada prenda en Shopping, con foto y precio.'),
          ('spark', 'Cosmética y cuidado', '«sérum vitamina c»', 'Recompra con correos y remarketing.'),
          ('target', 'Joyería y relojes', '«anillo de compromiso oro»', 'Picos de venta en fechas de regalo.'),
          ('zap', 'Electrónica', '«auriculares inalámbricos»', 'Ventas de quien compara precios.'),
          ('users', 'Mascotas', '«alimento para perro adulto»', 'Compras que se repiten cada mes.'),
          ('layout', 'Hogar y decoración', '«lámpara de pie nórdica»', 'Tickets altos con búsquedas precisas.'),
          ('trend', 'Deporte', '«zapatillas para correr mujer»', 'Temporadas medidas venta por venta.'),
          ('clock', 'Café y gourmet', '«café de especialidad en grano»', 'Suscripciones y pedidos recurrentes.')]
    def card(ic, t, q, r, r2=None, cls=''):
        extra = f'<p>{S("trend")}{r2}</p>' if r2 else ''
        tag = '<em>Resultado real · Montevideo</em>' if cls else '<em>Lo que se puede lograr</em>'
        return f'<article class="{cls}"><i>{S(ic)}</i>{tag}<h3>{t}</h3><code>{q}</code><p>{S("trend")}{r}</p>{extra}</article>'
    cards = card(*real[:4], r2=real[4], cls='on') + ''.join(card(*c) for c in ej)
    return f'''<section class="scr light"><p class="eye rv">Ejemplos</p><h2 class="rv">Tiendas que venden<br><span class="gt">con Google Ads.</span></h2>
<p class="sub rv">Lo que la gente escribe en Google y lo que una tienda puede lograr con eso.</p>
<div class="x-car rv" aria-label="Ejemplos de tiendas"><div>{cards}{cards.replace('<article', '<article aria-hidden="true"')}</div></div>
<p class="x-car-n rv">Resultados reales de negocios que acompaño. Cada negocio es distinto.</p></section>'''

EXTRA += '''
.x-car{overflow:hidden;width:100%;margin:40px auto 0;-webkit-mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.x-car>div{display:flex;gap:16px;width:max-content;animation:car 60s linear infinite;padding:8px 0 14px}
.x-car:hover>div{animation-play-state:paused}
@keyframes car{to{transform:translateX(calc(-50% - 8px))}}
.x-car article{flex:none;width:248px;background:#fff;border:1px solid var(--rule);border-radius:18px;padding:18px 18px 16px;text-align:left;box-shadow:0 18px 40px -30px rgba(20,17,15,.35);transition:transform .3s}
.x-car article:hover{transform:translateY(-4px)}
.x-car article>i{display:inline-flex;width:36px;height:36px;border-radius:50%;align-items:center;justify-content:center;background:rgba(180,100,60,.1);color:var(--acc2)}
.x-car article>i svg{width:18px;height:18px}
.x-car em{display:block;margin-top:12px;font:500 10.5px "JetBrains Mono",monospace;letter-spacing:.1em;text-transform:uppercase;font-style:normal;color:var(--acc2)}
.ap .x-car h3{font:600 18px/1.2 "Inter Tight",sans-serif;letter-spacing:-.02em;margin:4px 0 10px}
.x-car code{display:block;font:400 12.5px/1.3 "JetBrains Mono",monospace;color:#5a524c;background:#f6f1ec;border-radius:8px;padding:7px 9px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.x-car p{display:flex;gap:8px;align-items:flex-start;margin:10px 0 0;font-size:14.5px;line-height:1.4}
.x-car p svg{flex:none;width:16px;height:16px;margin-top:2px;color:var(--acc2)}
.x-car article.on{background:var(--ink);color:#fff;border-color:transparent}
.x-car article.on code{background:rgba(255,255,255,.1);color:#f1e6dd}
.x-car article.on em,.x-car article.on p svg{color:#e7a67f}
.x-car article.on>i{background:rgba(231,166,127,.18);color:#e7a67f}
.x-car-n{margin:18px auto 0;font:500 11px "JetBrains Mono",monospace;letter-spacing:.1em;text-transform:uppercase;color:#8a817a;text-align:center}
.x-car article p:last-child{margin-bottom:0}
@media (prefers-reduced-motion:reduce){.x-car{overflow-x:auto}.x-car>div{animation:none}}
@media (max-width:734px){.x-car article{width:228px}.x-car>div{animation-duration:48s}}
'''
ESP['carrusel'] = e_carrusel
DISENO['gestion-ecommerce']['orden'] = ['tienda', 'casotienda', 'incluye', 'pasos', 'carrusel', 'faq', 'cierre']

# ---- Experta en Meta Ads: portada con el Administrador de anuncios y casos en un solo bloque ----
def _meta_hero():
    camp = [('msg', 'Mensajes a WhatsApp', 'Consultas listas para comprar', 92),
            ('users', 'Clientes potenciales', 'Formulario que filtra antes de llegar a ti', 74),
            ('cart', 'Ventas en la web', 'Cada compra medida con el píxel', 86)]
    rows = ''.join(f'<div class="mh-r" style="--d:{1.2 + i * .45}s"><i>{S(ic)}</i><div><b>{t}</b><small>{s}</small><span class="mh-b"><em style="--w:{w}%"></em></span></div><span class="mh-on">Activa</span></div>' for i, (ic, t, s, w) in enumerate(camp))
    return f'''<div class="mh" aria-label="Ejemplo del Administrador de anuncios de Meta">
<div class="mh-top"><span class="mh-lg">{S("mega")}Administrador de anuncios</span><span class="mh-ch"><i>Instagram</i><i>Facebook</i></span></div>
<div class="mh-h"><span>Campaña</span><span>Estado</span></div>{rows}
<div class="mh-t"><i>{S("msg")}</i><div><b>Nuevo mensaje de WhatsApp</b><small>Desde un anuncio de Instagram · hace 1 min</small></div></div></div>'''
EXTRA += '''
.mh{position:relative;width:100%;max-width:470px;justify-self:end;align-self:center;background:#fff;color:#1D1D1F;border-radius:24px;padding:18px 18px 22px;box-shadow:0 40px 80px -40px rgba(0,0,0,.8);margin-bottom:60px;text-align:left}
.mh-top{display:flex;justify-content:space-between;align-items:center;gap:10px;padding-bottom:12px;border-bottom:1px solid #EEE}
.mh-lg{display:inline-flex;align-items:center;gap:8px;font:600 14px "Inter",sans-serif}.mh-lg svg{width:18px;height:18px;color:#0866FF}
.mh-ch{display:flex;gap:6px}.mh-ch i{font:500 11px "Inter",sans-serif;font-style:normal;padding:4px 9px;border-radius:999px;background:#F0F2F5;color:#4B4F56}
.mh-h{display:flex;justify-content:space-between;font:500 10.5px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#8A8D91;padding:12px 4px 4px}
.mh-r{display:grid;grid-template-columns:36px minmax(0,1fr) auto;gap:12px;align-items:center;padding:12px 4px;border-top:1px solid #F2F2F2;opacity:0;animation:gqr .6s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:var(--d)}
.mh-r>i{width:36px;height:36px;border-radius:10px;background:#EEF3FF;color:#0866FF;display:flex;align-items:center;justify-content:center}.mh-r>i svg{width:18px;height:18px}
.mh-r b{display:block;font:600 14.5px/1.25 "Inter",sans-serif}.mh-r small{display:block;font-size:12px;color:#65676B;margin-top:2px}
.mh-b{display:block;height:5px;border-radius:9px;background:#F0F2F5;margin-top:8px;overflow:hidden}.mh-b em{display:block;height:100%;width:0;background:linear-gradient(90deg,#0866FF,#B5532B);border-radius:9px;animation:mhw 1.4s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:inherit}
@keyframes mhw{to{width:var(--w)}}
.mh-on{font:500 11.5px "Inter",sans-serif;color:#1E8E3E;display:inline-flex;align-items:center;gap:6px}.mh-on::before{content:"";width:7px;height:7px;border-radius:50%;background:#34A853;animation:pul 1.4s infinite}
.mh-t{position:absolute;left:-28px;bottom:-34px;display:flex;gap:10px;align-items:center;background:#1D1D1F;color:#fff;border-radius:16px;padding:11px 14px;box-shadow:0 18px 30px -14px rgba(0,0,0,.6);opacity:0;animation:gqr .6s forwards 3s;max-width:300px}
.mh-t>i{width:30px;height:30px;border-radius:50%;background:#25D366;display:flex;align-items:center;justify-content:center;flex:none}.mh-t>i svg{width:16px;height:16px;color:#fff}
.mh-t b{display:block;font:600 13px "Inter",sans-serif}.mh-t small{display:block;font-size:11.5px;opacity:.7}
.x-dark .hero-g:has(.mh){align-items:center}.x-dark .hero-t:has(~.mh){padding-bottom:60px}
@media (max-width:900px){.mh{justify-self:center;margin:10px auto 70px}.mh-t{left:8px;bottom:-40px}}
@media (prefers-reduced-motion:reduce){.mh-r,.mh-t{opacity:1;animation:none}.mh-b em{width:var(--w);animation:none}}
'''
DISENO['experta-meta-ads']['vis_html'] = _meta_hero()

def e_casosmeta(p, d):
    hace = [('target', 'Estrategia y presupuesto'), ('spark', 'Creatividades y videos'), ('chart', 'Píxel y API de conversiones'),
            ('msg', 'Campañas de mensajes'), ('users', 'Clientes potenciales'), ('cart', 'Campañas de ventas'), ('eye', 'Control de saturación'), ('trend', 'Informe de facturación')]
    ch = ''.join(f'<span>{S(i)}{t}</span>' for i, t in hace)
    res = [('cal', 'Consultorio médico', 'Montevideo', 'Mensajes', '+75 %', 'pacientes gracias a Meta Ads'),
           ('trend', 'Agencia de viajes', 'Miami', 'Ventas', '+50 %', 'viajes por carretera en temporada alta'),
           ('spark', 'Florería de barrio', 'Montevideo', 'Ventas', '51x', 'retorno en 5 días de campaña')]
    cols = ''.join(f'<div class="rv"><small>{S(ic)}{r} · {c}</small><em>Campaña de {o.lower()}</em><b>{n}</b><p>{t}</p></div>' for ic, r, c, o, n, t in res)
    return f'''<section class="scr light"><p class="eye rv">Casos reales</p><h2 class="rv">Lo que hacemos en Meta.<br><span class="gt">Y lo que da.</span></h2>
<div class="x-cm rv"><div class="x-cm-h">{ch}</div><div class="x-cm-r">{cols}</div></div>
<p class="src">Resultados reales de negocios que acompaño. Cada negocio es distinto.</p></section>'''
EXTRA += '''
.x-cm{width:min(1080px,100%);margin:40px auto 0;background:#fff;border:1px solid var(--rule);border-radius:28px;overflow:hidden;box-shadow:0 40px 80px -50px rgba(20,17,15,.4);text-align:left}
.x-cm-h{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;padding:26px 24px;background:var(--ink);}
.x-cm-h span{display:inline-flex;align-items:center;gap:7px;padding:8px 13px;border-radius:999px;background:rgba(255,255,255,.08);color:#fff;font-size:13.5px}
.x-cm-h svg{width:15px;height:15px;color:#e7a67f}
.x-cm-r{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.x-cm-r>div{padding:28px 28px 30px}.x-cm-r>div+div{border-left:1px solid var(--rule)}
.x-cm-r small{display:flex;align-items:center;gap:7px;font:500 11px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#8a817a}.x-cm-r small svg{width:15px;height:15px;color:var(--acc2)}
.x-cm-r em{display:inline-block;margin-top:14px;font-style:normal;font-size:12px;padding:4px 10px;border-radius:999px;background:#EEF3FF;color:#0866FF}
.x-cm-r b{display:block;margin-top:10px;font:700 clamp(40px,4.4vw,56px)/1 "Inter Tight",sans-serif;letter-spacing:-.04em}
.x-cm-r p{margin:8px 0 0;font-size:15.5px;line-height:1.4;color:#3a3430}
@media (max-width:820px){.x-cm-r{grid-template-columns:minmax(0,1fr)}.x-cm-r>div+div{border-left:0;border-top:1px solid var(--rule)}.x-cm-h{padding:20px 16px}.x-cm-h span{font-size:12.5px;padding:7px 11px}}
'''
ESP['casosmeta'] = e_casosmeta
DISENO['experta-meta-ads']['orden'] = [('casosmeta' if x == 'casos' else x) for x in DISENO['experta-meta-ads']['orden']]
EXTRA += '''
.hero1.x-dark:has(.mh){justify-content:center !important;padding-bottom:90px !important}
.scr:has(> .say-sm){min-height:0 !important;padding-top:110px !important;padding-bottom:110px !important}
@media (max-width:734px){.scr:has(> .say-sm){padding-top:80px !important;padding-bottom:80px !important}}
'''
