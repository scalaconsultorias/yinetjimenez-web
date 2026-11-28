# Diseño propio por página: héroe, sección especial y orden de bloques distintos.
# Se ejecuta después de base_head.py (usa svg, PIN, ROM, nav, modal, lo_que_hago, doc, IC).

VCSS = r'''
/* ===== variantes por página ===== */
.x-w{width:min(1160px,100%);margin:0 auto}
.ap .x-h1{font-size:clamp(42px,5.4vw,84px)}
.x-pic{margin:0;justify-self:end;width:min(100%,340px)}
.x-pic.wide{width:min(100%,540px)}
.x-pic img{display:block;width:100%;height:auto;border-radius:24px;box-shadow:0 30px 60px -28px rgba(20,17,15,.45);background:var(--stone)}
/* héroe partido: foto a la izquierda */
.x-rev .hero-g{grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr)}
.x-rev .x-pic{order:-1;justify-self:start}
/* héroe oscuro */
.x-dark{background:#0A0A0A;color:#fff}
.x-dark .sub{color:rgba(255,255,255,.66) !important}
.x-dark .gt{background-image:linear-gradient(100deg,#fff 20%,var(--acc) 100%) !important}
.x-dark .loc{background:transparent;border-color:rgba(255,255,255,.2);color:rgba(255,255,255,.7)}
.x-dark .lnk{color:var(--acc)}
.x-dark .x-pic img{box-shadow:none;border-radius:0}
.x-dark .nav,.x-dark .lw2,.x-full .lw2{color:#fff !important}
.x-dark .sb,.x-full .sb{color:#fff !important}
.x-dark .btn-a,.x-full .btn-a{background:var(--acc) !important;color:#0A0A0A !important}
.x-dark .lt{color:rgba(255,255,255,.6) !important}
/* héroe a pantalla completa (sin la cara: tienda del cliente) */
.x-full{min-height:min(100svh,900px);justify-content:flex-end;align-items:stretch;text-align:left;color:#fff;background:#111 center/cover no-repeat;padding-bottom:72px}
.x-full::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,10,.45) 0%,rgba(10,10,10,.2) 28%,rgba(10,10,10,.85) 70%,rgba(10,10,10,.92) 100%)}
.x-full>*{position:relative;z-index:1}
.x-full .nav{position:absolute;color:#fff;z-index:3}
.x-full .lt{color:rgba(255,255,255,.7) !important}
.x-full .sub{color:rgba(255,255,255,.8) !important;margin-left:0 !important;max-width:34ch}
.x-full .gt{background-image:linear-gradient(100deg,#fff 20%,var(--acc) 100%) !important}
.x-full .loc{background:rgba(255,255,255,.12);border-color:rgba(255,255,255,.25);color:#fff;backdrop-filter:blur(8px)}
.x-full .lnk{color:#fff}
.x-full .x-w{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:40px;align-items:end}
.x-toast{background:#fff;color:var(--ink);border-radius:20px;padding:16px 18px;display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:center;box-shadow:0 24px 48px -20px rgba(0,0,0,.5);font-size:14px;margin-top:10px;animation:rise 1s cubic-bezier(.2,.7,.2,1) both}
.x-toast:nth-child(2){animation-delay:.9s}.x-toast:nth-child(3){animation-delay:1.6s}
.x-toast svg{width:22px;height:22px;color:var(--acc2)}
.x-toast b{display:block;font-size:15px}
.x-toast em{font-style:normal;font-weight:700;font-family:"Inter Tight",sans-serif;font-size:17px}
/* héroe centrado con foto abajo */
.x-stack .hero-t{text-align:center;max-width:900px;margin:0 auto}
.x-stack .sub{margin-left:auto !important;margin-right:auto !important}
.x-stack .hero-b{justify-content:center}
.x-stack .x-pic{width:min(330px,80%);margin:48px auto 0;justify-self:center}

/* comparación agencia vs. conmigo */
.x-vs{width:min(980px,100%);margin:56px auto 0;text-align:left;border-radius:28px;overflow:hidden;border:1px solid var(--rule);background:#fff}
.x-vs .r{display:grid;grid-template-columns:1.1fr 1fr 1fr;border-top:1px solid var(--rule)}
.x-vs .r:first-child{border-top:0;background:var(--soft);font-family:"JetBrains Mono",monospace;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--gray)}
.x-vs .r>*{padding:18px 22px;font-size:16px;line-height:1.4}
.x-vs .r>b{font-family:"Inter Tight",sans-serif;font-weight:600;font-size:17px}
.x-vs .no{color:var(--gray)}
.x-vs .yo{color:var(--ink);font-weight:600;background:var(--tint)}
.x-vs .r:first-child .si{color:var(--acc2);background:var(--tint)}
.x-vs .yo::before{content:"✓ ";color:var(--acc2)}
.x-vs .r:first-child .si::before{content:""}
/* banda de países */
.x-band .mono-l{background:rgba(255,255,255,.14) !important;border-color:rgba(255,255,255,.3) !important;color:#fff !important;backdrop-filter:blur(8px)}
.x-band{position:relative;min-height:min(86svh,760px);background:#222 center 88%/cover no-repeat;display:flex;align-items:flex-end;padding:0 24px 64px;color:#fff}
.x-band::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 35%,rgba(0,0,0,.78))}
.x-band .x-w{position:relative;z-index:1}
.x-band h2{font-size:clamp(38px,5.4vw,76px)}
.x-band .gt{background-image:linear-gradient(100deg,#fff 20%,var(--acc) 100%) !important}
.x-pais{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}
.x-pais span{font-size:14px;font-weight:600;padding:8px 14px;border-radius:999px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.28);backdrop-filter:blur(8px)}

/* buscador de Google */
.x-serp{width:min(720px,100%);margin:52px auto 0;text-align:left;background:#fff;border:1px solid var(--rule);border-radius:28px;padding:22px;box-shadow:0 30px 60px -36px rgba(20,17,15,.35)}
.x-q{display:flex;align-items:center;gap:12px;border:1px solid var(--rule);border-radius:999px;padding:12px 18px;font-size:17px}
.x-q svg{width:20px;height:20px;color:var(--gray);flex:none}
.x-q>span{display:inline-block;overflow:hidden;white-space:nowrap;border-right:2px solid var(--acc2);animation:typing 2.6s steps(34) .4s both,blink .9s step-end infinite}
@keyframes typing{from{width:0}to{width:100%}}
@keyframes blink{50%{border-color:transparent}}
.x-ad{margin-top:18px;padding:18px;border-radius:18px;background:var(--tint);border:1px solid var(--line);animation:rise 1s 2.8s both}
.x-ad small{font-size:13px;color:var(--gray)}
.x-ad small b{color:var(--ink)}
.x-ad h3{font-family:Arial,sans-serif !important;color:#1a0dab;font-size:20px;font-weight:400;letter-spacing:0;margin:6px 0 4px;line-height:1.3}
.x-ad p{font-size:15px;color:#4d5156;line-height:1.5}
.x-org{margin-top:14px;padding:0 18px;opacity:.45}
.x-org i{display:block;height:10px;border-radius:6px;background:var(--rule);margin:10px 0}
.x-org i:nth-child(2){width:70%}.x-org i:nth-child(3){width:85%}
.x-neg{display:grid;grid-template-columns:1fr 1fr;gap:16px;width:min(860px,100%);margin:48px auto 0;text-align:left}
.x-neg>div{border-radius:24px;padding:24px;background:#fff;border:1px solid var(--rule)}
.x-neg h3{font-size:19px;font-weight:600;margin-bottom:14px;display:flex;gap:10px;align-items:center}
.x-neg h3 svg{width:20px;height:20px;color:var(--acc2)}
.x-chips{display:flex;flex-wrap:wrap;gap:8px}
.x-chips span{font-family:"JetBrains Mono",monospace;font-size:13px;padding:7px 12px;border-radius:999px;background:var(--soft)}
.x-neg .fu span{text-decoration:line-through;color:var(--gray)}
.x-neg .en span{background:var(--tint);color:var(--acc2);font-weight:600}

/* teléfono de Meta */
.x-meta{display:grid;grid-template-columns:auto minmax(0,1fr);gap:64px;align-items:center;width:min(1000px,100%);margin:56px auto 0;text-align:left}
.x-ph{width:280px;aspect-ratio:9/18.5;border-radius:44px;background:#0A0A0A;padding:12px;box-shadow:0 40px 80px -40px rgba(0,0,0,.6);position:relative}
.x-ph .scrn{width:100%;height:100%;border-radius:34px;overflow:hidden;background:#000 url(img/yinet-cafe.jpg) center 20%/cover;position:relative;display:flex;flex-direction:column;justify-content:space-between;padding:18px 16px}
.x-ph .bars{display:flex;gap:4px}.x-ph .bars i{flex:1;height:3px;border-radius:2px;background:rgba(255,255,255,.35)}.x-ph .bars i:first-child{background:#fff}
.x-ph .who{display:flex;align-items:center;gap:8px;color:#fff;font-size:12px;font-weight:600;margin-top:10px}.x-ph .who i{width:26px;height:26px;border-radius:50%;background:var(--acc)}
.x-ph .who small{font-weight:400;opacity:.7}
.x-ph .cta{background:#fff;color:#000;border-radius:14px;padding:12px;font-size:13px;font-weight:700;text-align:center}
.x-ph .cap{color:#fff;font-size:15px;font-weight:600;line-height:1.3;margin-bottom:12px;text-shadow:0 2px 12px rgba(0,0,0,.6)}
.x-cost h3{font-size:clamp(26px,2.6vw,34px);font-weight:600;letter-spacing:-.03em;margin-bottom:6px}
.x-cost>p{color:var(--gray);font-size:16px;margin-bottom:28px}
.x-bar{margin:18px 0}
.x-bar div{display:flex;justify-content:space-between;font-size:15px;margin-bottom:8px}
.x-bar div b{font-family:"Inter Tight",sans-serif;font-size:22px}
.x-bar i{display:block;height:16px;border-radius:999px;background:var(--rule);transform-origin:left;animation:grow linear both;animation-timeline:view();animation-range:entry 10% cover 40%}
.x-bar.ok i{background:linear-gradient(90deg,var(--acc2),var(--acc))}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}

/* fórmula de respuesta */
.x-form{display:flex;align-items:stretch;justify-content:center;gap:14px;width:min(980px,100%);margin:52px auto 0}
.x-form>div{flex:1;border-radius:24px;padding:26px 22px;background:#fff;border:1px solid var(--rule);text-align:left;animation:heavy linear both;animation-timeline:view();animation-range:entry 0% cover 30%}
.x-form>div:last-child{background:var(--tint);border-color:var(--line)}
.x-form svg{width:28px;height:28px;color:var(--acc2)}
.x-form b{display:block;font-family:"Inter Tight",sans-serif;font-size:24px;letter-spacing:-.03em;margin:14px 0 6px}
.x-form span{font-size:15px;color:var(--gray)}
.x-form .ar{flex:none;align-self:center;border:0;background:none;padding:0;width:auto;font-size:26px;color:var(--acc2);animation:none}
.x-res{margin:26px auto 0;width:min(980px,100%);border-radius:22px;background:var(--ink);color:#fff;padding:20px 24px;font-size:18px;display:flex;gap:14px;align-items:center;justify-content:center;text-align:left}
.x-res svg{width:24px;height:24px;color:var(--acc);flex:none}
/* reseñas */
.x-rev2{display:grid;grid-template-columns:1fr 1fr;gap:16px;width:min(1000px,100%);margin:52px auto 0;text-align:left}
.x-rv{border-radius:26px;padding:28px;background:#fff;border:1px solid var(--rule);display:flex;flex-direction:column;gap:16px}
.x-rv .st{color:#F5B400;letter-spacing:2px;font-size:18px}
.x-rv p{font-size:18px;line-height:1.55;color:var(--ink);text-wrap:pretty !important}
.x-rv footer{display:flex;align-items:center;gap:12px;margin-top:auto;font-size:15px}
.x-rv footer i{width:40px;height:40px;border-radius:50%;background:var(--tint);color:var(--acc2);display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:700}
.x-rv footer small{display:block;color:var(--gray);font-size:13px}
/* tablero tipo CRM */
.x-kb{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;width:min(1060px,100%);margin:52px auto 0;text-align:left}
.x-kb>div{background:var(--soft);border-radius:20px;padding:14px}
.x-kb h4{margin:0 0 12px;font-family:"JetBrains Mono",monospace;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--gray);display:flex;justify-content:space-between}
.x-kb p{background:#fff;border-radius:14px;padding:12px;margin:0 0 8px !important;font-size:14px;box-shadow:0 1px 0 var(--rule);animation:heavy linear both;animation-timeline:view();animation-range:entry 0% cover 35%}
.x-kb p small{display:block;color:var(--gray);font-size:12px;margin-top:2px}
.x-kb>div:last-child{background:var(--tint)}
.x-kb>div:last-child h4{color:var(--acc2)}

/* números en regla: antes y después */
.x-ord{display:grid;grid-template-columns:.8fr 1.2fr;gap:16px;width:min(1080px,100%);margin:52px auto 0;text-align:left}
.x-ord>div{border-radius:28px;padding:28px}
.x-bef{background:var(--soft)}
.x-bef h3,.x-aft h3{font-family:"JetBrains Mono",monospace !important;font-size:12px !important;letter-spacing:.1em;text-transform:uppercase;color:var(--gray);font-weight:500 !important;margin-bottom:18px !important}
.x-bef ul{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.x-bef li{display:flex;gap:12px;align-items:center;font-size:16px;color:var(--gray);background:#fff;border-radius:14px;padding:12px 14px}
.x-bef li:nth-child(odd){rotate:-1.2deg}.x-bef li:nth-child(even){rotate:1deg;margin-left:14px}
.x-bef li svg{width:18px;height:18px;flex:none}
.x-aft{background:#fff;border:1px solid var(--rule);box-shadow:0 30px 60px -40px rgba(20,17,15,.35)}
.x-aft h3{color:var(--acc2) !important}
.x-kpi b{white-space:nowrap}
.x-kpi{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.x-kpi>div{border:1px solid var(--rule);border-radius:18px;padding:16px}
.x-kpi small{font-size:13px;color:var(--gray);display:flex;gap:6px;align-items:center}
.x-kpi small svg{width:15px;height:15px;color:var(--acc2)}
.x-kpi b{display:block;font-family:"Inter Tight",sans-serif;font-size:clamp(26px,2.6vw,34px);letter-spacing:-.04em;margin-top:6px}
.x-kpi em{font-style:normal;font-size:13px;font-weight:600;color:#1E8E3E}
.x-kpi em.dn{color:#C5221F}
.x-spark{margin-top:12px;border:1px solid var(--rule);border-radius:18px;padding:14px 16px}
.x-spark small{font-size:13px;color:var(--gray)}
.x-spark svg{display:block;width:100%;height:90px;margin-top:6px}
.x-spark path.l{stroke:var(--acc2);stroke-width:2.5;fill:none;stroke-dasharray:600;stroke-dashoffset:600;animation:draw linear both;animation-timeline:view();animation-range:entry 10% cover 45%}
.x-spark path.a{fill:color-mix(in srgb,var(--acc) 22%,transparent)}
@keyframes draw{to{stroke-dashoffset:0}}
.x-demo{font-size:12px;color:var(--gray);margin-top:10px}

/* tienda: gráfico de ventas */
.x-shop{display:grid;grid-template-columns:1.25fr .75fr;gap:16px;width:min(1080px,100%);margin:52px auto 0;text-align:left}
.x-shop>div{border-radius:28px;padding:26px;background:#fff;border:1px solid var(--rule)}
.x-shop h3{font-size:20px;font-weight:600;letter-spacing:-.02em}
.x-shop .sm{font-size:14px;color:var(--gray);margin-top:4px}
.x-chart{display:flex;align-items:flex-end;gap:8px;height:220px;margin-top:22px;border-bottom:1px solid var(--rule)}
.x-chart i{flex:1;border-radius:8px 8px 0 0;background:var(--rule);transform-origin:bottom;animation:growy linear both;animation-timeline:view();animation-range:entry 10% cover 45%}
.x-chart i.h{background:linear-gradient(180deg,var(--acc),var(--acc2))}
@keyframes growy{from{transform:scaleY(0)}to{transform:scaleY(1)}}
.x-lab{display:flex;justify-content:space-between;font-family:"JetBrains Mono",monospace;font-size:11px;color:var(--gray);margin-top:8px}
.x-top>div{display:grid;grid-template-columns:1fr auto;gap:6px 12px;margin-top:16px;font-size:15px}
.x-top b{font-family:"Inter Tight",sans-serif}
.x-top i{grid-column:1/-1;height:8px;border-radius:999px;background:linear-gradient(90deg,var(--acc2),var(--acc));transform-origin:left;animation:grow linear both;animation-timeline:view();animation-range:entry 10% cover 40%}
.x-shop .pic2{padding:0;overflow:hidden;position:relative;min-height:300px;background:#ddd url(img/tienda-plantas.jpg) center/cover}
.x-shop .pic2 .x-toast{position:absolute;left:14px;right:14px;bottom:14px;margin:0}

/* web: navegador + celular */
.x-dev{position:relative;width:min(980px,100%);margin:56px auto 0;padding-bottom:40px}
.x-br{border-radius:22px;background:#fff;border:1px solid var(--rule);box-shadow:0 40px 80px -50px rgba(20,17,15,.5);overflow:hidden;text-align:left}
.x-br .bar{display:flex;gap:7px;align-items:center;padding:12px 16px;background:var(--soft);border-bottom:1px solid var(--rule)}
.x-br .bar i{width:11px;height:11px;border-radius:50%;background:var(--rule)}
.x-br .bar span{margin-left:12px;flex:1;max-width:340px;background:#fff;border-radius:999px;font-size:12px;color:var(--gray);padding:5px 14px;font-family:"JetBrains Mono",monospace}
.x-br .pg{display:grid;grid-template-columns:1.2fr .8fr;gap:28px;padding:40px 40px 48px;align-items:center}
.x-br .pg b{display:block;font-family:"Inter Tight",sans-serif;font-size:clamp(26px,3.2vw,42px);letter-spacing:-.04em;line-height:1.05}
.x-br .pg p{color:var(--gray);font-size:15px;margin-top:12px}
.x-br .pg u{display:inline-block;margin-top:18px;text-decoration:none;background:var(--ink);color:#fff;border-radius:999px;padding:10px 20px;font-size:14px;font-weight:600}
.x-br .pg img{width:100%;border-radius:16px;display:block}
.x-mob{position:absolute;right:-10px;bottom:0;width:190px;border-radius:30px;background:#0A0A0A;padding:8px;box-shadow:0 30px 60px -30px rgba(0,0,0,.6)}
.x-mob>div{border-radius:23px;background:#fff;overflow:hidden;padding:14px 12px;text-align:left}
.x-mob img{width:100%;border-radius:12px;display:block}
.x-mob b{display:block;font-family:"Inter Tight",sans-serif;font-size:17px;letter-spacing:-.03em;line-height:1.1;margin-top:10px}
.x-mob u{display:block;text-decoration:none;text-align:center;margin-top:10px;background:var(--ink);color:#fff;border-radius:999px;padding:8px;font-size:12px;font-weight:600}
.x-gauge{position:absolute;left:-28px;top:-30px;background:#fff;border-radius:20px;padding:14px 18px;box-shadow:0 24px 48px -24px rgba(20,17,15,.45);display:flex;gap:12px;align-items:center;text-align:left}
.x-gauge svg{width:44px;height:44px}
.x-gauge b{display:block;font-family:"Inter Tight",sans-serif;font-size:24px;letter-spacing:-.03em}
.x-gauge small{font-size:12px;color:var(--gray)}

/* agenda médica */
.x-ag{width:min(980px,100%);margin:52px auto 0;background:#fff;border:1px solid var(--rule);border-radius:28px;padding:22px;text-align:left;box-shadow:0 30px 60px -40px rgba(20,17,15,.35)}
.x-ag .hd{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px}
.x-ag .hd b{font-family:"Inter Tight",sans-serif;font-size:20px;letter-spacing:-.02em}
.x-ag .hd span{font-size:13px;font-weight:600;color:var(--acc2);background:var(--tint);padding:6px 12px;border-radius:999px}
.x-gr{display:grid;grid-template-columns:54px repeat(6,minmax(0,1fr));gap:6px}
.x-gr>small{font-family:"JetBrains Mono",monospace;font-size:11px;color:var(--gray);text-align:center;padding:4px 0}
.x-gr>small.t{text-align:right;padding-right:6px}
.x-gr>i{height:34px;border-radius:9px;background:var(--soft)}
.x-gr>i.f{background:linear-gradient(135deg,var(--acc),var(--acc2));animation:pop linear both;animation-timeline:view();animation-range:entry 10% cover 45%}
.x-gr>i.c{background:var(--tint);border:1px dashed var(--acc)}
@keyframes pop{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}}
.x-leg{display:flex;gap:18px;margin-top:14px;font-size:13px;color:var(--gray)}
.x-leg i{display:inline-block;width:12px;height:12px;border-radius:4px;margin-right:6px;vertical-align:-1px}

/* lista de servicios (alternativa al bento) */
.x-list{width:min(1000px,100%);margin:48px auto 0;text-align:left;display:grid;grid-template-columns:1fr 1fr;column-gap:48px}
.x-list>div{display:grid;grid-template-columns:auto 1fr;gap:6px 18px;padding:24px 0;border-top:1px solid var(--rule)}
.x-list svg{width:26px;height:26px;color:var(--acc2);grid-row:span 2;margin-top:2px}
.x-list h3{font-size:21px;font-weight:600;letter-spacing:-.02em}
.x-list p{color:var(--gray);font-size:16px}
/* pasos en línea */
.x-steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;width:min(1120px,100%);margin:56px auto 0;text-align:left;counter-reset:s}
.x-steps>div{padding:0 22px 0 0;position:relative}
.x-steps>div::before{counter-increment:s;content:"0" counter(s);display:flex;align-items:center;justify-content:center;width:48px;height:48px;border-radius:50%;background:var(--ink);color:#fff;font-family:"Inter Tight",sans-serif;font-weight:600;font-size:16px;position:relative;z-index:1}
.x-steps>div::after{content:"";position:absolute;left:48px;right:0;top:24px;height:2px;background:linear-gradient(90deg,var(--acc2),var(--rule))}
.x-steps>div:last-child::after{display:none}
.x-steps h3{font-size:22px;font-weight:600;letter-spacing:-.02em;margin:20px 0 8px}
.x-steps p{font-size:16px;color:var(--gray)}
.x-dark2{background:#0A0A0A;color:#fff}
.x-dark2 .sub{color:rgba(255,255,255,.62) !important}
.x-dark2 .gt{background-image:linear-gradient(100deg,#fff 20%,var(--acc) 100%) !important}
.x-dark2 .x-steps>div::before{background:#fff;color:#0A0A0A}
.x-dark2 .x-steps p{color:rgba(255,255,255,.6)}
.x-dark2 .x-steps>div::after{background:linear-gradient(90deg,var(--acc),rgba(255,255,255,.15))}
/* un número grande */
.x-big{display:grid;grid-template-columns:1.2fr .8fr;gap:16px;width:min(1060px,100%);margin:52px auto 0;text-align:left}
.x-big>div{border-radius:28px;padding:30px;background:#fff;border:1px solid var(--rule)}
.x-big .m{background:var(--ink);color:#fff;border:0;display:flex;flex-direction:column;justify-content:flex-end;min-height:320px}
.x-big .m b{font-family:"Inter Tight",sans-serif;font-size:clamp(72px,10vw,150px);letter-spacing:-.06em;line-height:.9;background:linear-gradient(100deg,#fff 10%,var(--acc) 90%);-webkit-background-clip:text;background-clip:text;color:transparent}
.x-big .m span{color:rgba(255,255,255,.7);font-size:18px;margin-top:12px}
.x-big .m svg{width:30px;height:30px;color:var(--acc);margin-bottom:auto}
.x-big .s{display:grid;gap:16px;background:none;border:0;padding:0}
.x-big .s>div{border-radius:28px;padding:26px;background:#fff;border:1px solid var(--rule)}
.x-big .s svg{width:24px;height:24px;color:var(--acc2)}
.x-big .s b{display:block;font-family:"Inter Tight",sans-serif;font-size:clamp(34px,3.6vw,48px);letter-spacing:-.045em;line-height:1;margin:12px 0 6px}
.x-big .s span{font-size:15px;color:var(--gray)}

@media (max-width:734px){
.ap .x-h1{font-size:38px}
.x-pic{width:min(300px,86%);justify-self:center;margin:36px auto 0}
.x-rev .x-pic{order:0}
.x-rev .hero-g{grid-template-columns:minmax(0,1fr)}
.x-full{padding:0 18px 40px;min-height:92svh}
.x-full .x-w{grid-template-columns:minmax(0,1fr);gap:20px}
.x-full .x-toast:nth-child(n+2){display:none}
.x-vs .r{grid-template-columns:1fr 1fr}
.x-vs .r>b{grid-column:1/-1;padding:16px 16px 0}
.x-vs .r>*{padding:12px 16px;font-size:15px}
.x-vs .r:first-child>span:first-child{display:none}
.x-band{padding:0 18px 40px;min-height:70svh}
.x-serp{padding:14px;border-radius:22px}
.x-q{font-size:15px;padding:10px 14px}
.x-neg{grid-template-columns:minmax(0,1fr)}
.x-meta{grid-template-columns:minmax(0,1fr);gap:40px;justify-items:center}
.x-ph{width:240px}
.x-cost{width:100%}
.x-form{flex-direction:column;gap:8px}
.x-form .ar{rotate:90deg}
.x-res{font-size:16px;padding:16px 18px}
.x-rev2{grid-template-columns:minmax(0,1fr)}
.x-rv{padding:22px}
.x-rv p{font-size:17px}
.x-kb{grid-template-columns:repeat(4,minmax(220px,1fr));overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px;margin-left:-18px;margin-right:-18px;padding-left:18px;padding-right:18px;width:auto}
.x-kb>div{scroll-snap-align:start}
.x-ord{grid-template-columns:minmax(0,1fr)}
.x-ord>div{padding:20px}
.x-kpi b{font-size:22px}
.x-shop{grid-template-columns:minmax(0,1fr)}
.x-chart{height:160px;gap:5px}
.x-br .pg{grid-template-columns:minmax(0,1fr);padding:22px 20px 120px}
.x-br .pg img{display:none}
.x-mob{width:140px;right:-4px}
.x-gauge{left:4px;top:auto;bottom:6px;padding:10px 14px}
.x-br .pg b{font-size:24px}
.x-dev{padding-bottom:70px}
.x-ag{padding:14px;border-radius:22px}
.x-gr{grid-template-columns:40px repeat(6,minmax(0,1fr));gap:4px}
.x-gr>i{height:26px;border-radius:6px}
.x-list{grid-template-columns:minmax(0,1fr)}
.x-steps{grid-template-columns:minmax(0,1fr);gap:28px}
.x-steps>div{padding:0 0 0 68px;min-height:48px}
.x-steps>div::before{position:absolute;left:0;top:0}
.x-steps>div::after{left:23px;right:auto;top:48px;bottom:-28px;width:2px;height:auto;background:var(--rule)}
.x-steps h3{margin-top:10px}
.x-big{grid-template-columns:minmax(0,1fr)}
.x-big .m{min-height:240px}
}
'''
VCSS = VCSS + r'''
/* ===== más fuerza: animaciones livianas ===== */
.ap .hero1 .gt{background-size:220% 100%;animation:shine 7s ease-in-out infinite alternate}
@keyframes shine{from{background-position:0% 50%}to{background-position:100% 50%}}
.ap .btn-a{position:relative;overflow:hidden}
.ap .btn-a::after{content:"";position:absolute;inset:0;background:linear-gradient(110deg,transparent 30%,rgba(255,255,255,.45) 50%,transparent 70%);transform:translateX(-120%);animation:sweep 4.5s ease-in-out 1.5s infinite}
@keyframes sweep{0%,70%{transform:translateX(-120%)}100%{transform:translateX(120%)}}
.x-pic img{animation:kb 1.6s cubic-bezier(.2,.7,.2,1) both}
@keyframes kb{from{transform:scale(1.07);filter:saturate(.6)}to{transform:none;filter:none}}
.x-list>div,.x-rv,.x-neg>div,.x-shop>div,.x-form>div:not(.ar),.x-case{transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s}
.x-list>div:hover,.x-rv:hover,.x-neg>div:hover,.x-shop>div:hover,.x-form>div:not(.ar):hover,.x-case:hover{transform:translateY(-4px);box-shadow:0 24px 48px -30px rgba(20,17,15,.35)}
.x-mq{overflow:hidden;background:var(--ink);color:#fff;padding:16px 0;white-space:nowrap;position:relative}
.x-mq>div{display:inline-flex;gap:28px;animation:mq 38s linear infinite;padding-left:28px}
.x-mq span{white-space:nowrap;flex:none;text-wrap:nowrap !important;font-family:"Inter Tight",sans-serif;font-weight:600;font-size:clamp(16px,1.6vw,20px);letter-spacing:-.01em;display:inline-flex;align-items:center;gap:28px}
.x-mq span::after{content:"";width:7px;height:7px;border-radius:50%;background:var(--acc)}
@keyframes mq{to{transform:translateX(-50%)}}
/* caso Eventia */
.x-ev{display:grid;grid-template-columns:.95fr 1.05fr;gap:48px;align-items:center;width:min(1160px,100%);margin:0 auto;text-align:left}
.x-ev .tag{display:inline-flex;gap:8px;align-items:center;font-family:"JetBrains Mono",monospace;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--acc2);background:var(--tint);border-radius:999px;padding:7px 14px}
.x-ev .tag svg{width:16px;height:16px}
.x-ev h2{font-size:clamp(34px,4vw,56px);margin-top:18px}
.x-ev .lead{color:var(--gray);font-size:18px;margin-top:16px;max-width:46ch}
.x-ev ul{list-style:none;padding:0;margin:24px 0 0;display:grid;grid-template-columns:1fr 1fr;gap:10px 18px}
.x-ev li{display:flex;gap:10px;align-items:flex-start;font-size:15.5px;line-height:1.4}
.x-ev li svg{width:20px;height:20px;color:var(--acc2);flex:none;margin-top:1px}
.x-ev .go{display:inline-flex;margin-top:28px;gap:8px;align-items:center;font-weight:600;color:var(--acc2);text-decoration:none;font-size:17px}
.x-ev .go:hover{text-decoration:underline}
.x-shot{border-radius:20px;overflow:hidden;border:1px solid var(--rule);box-shadow:0 40px 80px -40px rgba(20,17,15,.45);background:#fff;transform:perspective(1400px) rotateY(-6deg) rotateX(2deg);transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.x-shot:hover{transform:none}
.x-shot .bar{display:flex;gap:7px;align-items:center;padding:10px 14px;background:var(--soft);border-bottom:1px solid var(--rule)}
.x-shot .bar i{width:10px;height:10px;border-radius:50%;background:var(--rule)}
.x-shot .bar span{margin-left:10px;font-family:"JetBrains Mono",monospace;font-size:11px;color:var(--gray)}
.x-shot img{display:block;width:100%;height:auto}
.x-evn{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;width:min(1160px,100%);margin:48px auto 0;text-align:left}
.x-evn>div{border-top:2px solid var(--ink);padding-top:14px}
.x-evn b{display:block;font-family:"Inter Tight",sans-serif;font-size:clamp(28px,3vw,40px);letter-spacing:-.04em;line-height:1}
.x-evn span{font-size:14px;color:var(--gray);display:block;margin-top:8px}
/* casos web */
.x-cw{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:20px;width:min(1160px,100%);margin:52px auto 0;text-align:left}
.x-case{border-radius:26px;background:#fff;border:1px solid var(--rule);overflow:hidden;display:flex;flex-direction:column;text-decoration:none;color:inherit}
.x-case .bar{display:flex;gap:7px;align-items:center;padding:10px 14px;background:var(--soft);border-bottom:1px solid var(--rule)}
.x-case .bar i{width:10px;height:10px;border-radius:50%;background:var(--rule)}
.x-case .bar span{margin-left:10px;font-family:"JetBrains Mono",monospace;font-size:11px;color:var(--gray)}
.x-case .im{aspect-ratio:16/9;overflow:hidden;background:var(--soft)}
.x-case .im img{width:100%;height:100%;object-fit:cover;object-position:top;display:block;transition:transform 4s ease}
.x-case:hover .im img{transform:scale(1.04)}
.x-case .tx{padding:22px 24px 26px;display:grid;gap:10px}
.x-case small{font-family:"JetBrains Mono",monospace;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--acc2)}
.x-case h3{font-size:24px;font-weight:600;letter-spacing:-.03em}
.x-case p{color:var(--gray);font-size:16px}
.x-case .ch{display:flex;flex-wrap:wrap;gap:6px}
.x-case .ch span{font-size:12.5px;font-weight:600;padding:5px 10px;border-radius:999px;background:var(--tint);color:var(--acc2)}
.x-case em{font-style:normal;font-weight:600;color:var(--ink);font-size:15px}
@media (max-width:734px){
.x-ev{grid-template-columns:minmax(0,1fr);gap:32px}
.x-ev ul{grid-template-columns:minmax(0,1fr)}
.x-shot{transform:none}
.x-evn{grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 12px;margin-top:36px}
.x-mq{padding:12px 0}
}
@media (prefers-reduced-motion:reduce){.x-mq>div,.ap .hero1 .gt,.ap .btn-a::after,.x-pic img{animation:none}}
'''
VCSS = VCSS + r'''
/* casos de clientes */
.x-cs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:16px;width:min(1160px,100%);margin:52px auto 0;text-align:left}
.x-c1{border-radius:26px;background:#fff;border:1px solid var(--rule);padding:26px;display:flex;flex-direction:column;gap:12px;transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s}
.x-c1:hover{transform:translateY(-4px);box-shadow:0 24px 48px -30px rgba(20,17,15,.35)}
.x-c1 small{font-family:"JetBrains Mono",monospace;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--gray);display:flex;gap:8px;align-items:center}
.x-c1 small svg{width:15px;height:15px;color:var(--acc2)}
.x-c1 b{font-family:"Inter Tight",sans-serif;font-size:clamp(44px,5vw,64px);font-weight:600;letter-spacing:-.05em;line-height:.95;background:linear-gradient(100deg,var(--ink) 20%,var(--acc2) 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.x-c1 h3{font-size:19px;font-weight:600;letter-spacing:-.02em}
.x-c1 ul{list-style:none;margin:0;padding:0;display:grid;gap:6px;font-size:15px;color:var(--gray)}
.x-c1 li::before{content:"+ ";color:var(--acc2);font-weight:700}
.x-c1 a{margin-top:auto;font-weight:600;color:var(--acc2);text-decoration:none;font-size:15px}
.x-c1 a:hover{text-decoration:underline}
'''
EXTRA = EXTRA + VCSS

def S(n, cls='', sw='1.8'):
    return svg(n, cls, sw)

# ---------- piezas comunes ----------
def boton_hero():
    return '<div class="hero-b in d3"><a href="#solicitud" class="btn btn-a">Solicitar diagnóstico</a><a href="#como" class="lnk">Ver cómo trabajo</a></div>'

def texto_hero(p, extra_cls=''):
    a, b = p['h1']
    return f'''<div class="hero-t">
<h1 class="x-h1 in d1">{a}<br><span class="gt">{b}</span></h1>
<p class="sub in d2">{p["sub"]}</p>
{boton_hero()}
</div>'''

def foto(f, w, h, alt):
    return f'<figure class="x-pic in d2{" wide" if w > h else ""}"><img src="img/{f}" alt="{alt}" width="{w}" height="{h}" fetchpriority="high"></figure>'

def hero(p, d):
    v = d['hero']; f = d.get('foto')
    alt = 'Yinet Jiménez, consultora en ventas y marketing'
    if v == 'full':
        toasts = ''.join(f'<div class="x-toast">{S(ic)}<div><b>{t}</b><small>{s}</small></div><em>{m}</em></div>' for ic, t, s, m in d['toasts'])
        return f'''<section class="scr hero1 x-full" style="background-image:url(img/{f[0]})">
{nav}
<div class="x-w">{texto_hero(p)}<div>{toasts}</div></div>
</section>'''
    cls = {'split': '', 'rev': 'x-rev', 'dark': 'x-dark', 'stack': 'x-stack'}[v]
    halo = '' if v == 'dark' else '<div class="halo" aria-hidden="true"></div>'
    if v == 'stack':
        return f'''<section class="scr hero1 {cls}" style="padding-bottom: 80px">
{nav}{halo}
<div style="position:relative;z-index:1;width:100%">{texto_hero(p)}{foto(*f, alt)}</div>
</section>'''
    return f'''<section class="scr hero1 {cls}" style="padding-bottom: 80px">
{nav}{halo}
<div class="hero-g">
{texto_hero(p)}
{d['vis_html'] if d.get('vis_html') else foto(*f, alt)}
</div>
</section>'''

def b_dolor(p, d):
    dolor = ''.join(f'<span{" class=\"ac\"" if i == len(p["dolor"]) - 1 else ""}>{t}</span>' for i, t in enumerate(p['dolor']))
    sm = ' say-sm' if len(p['dolor']) <= 3 else ''
    css = '<style>.say-sm span{font-size:clamp(26px,3.6vw,48px)!important;line-height:1.12}</style>' if sm else ''
    return f'<section class="scr tech" style="align-items: stretch">{css}<div class="say{sm}"><p class="mono-l rv"><i></i>Diagnóstico</p>{dolor}</div></section>'

def b_incluye(p, d):
    estilo = d.get('incluye', 'bento')
    cab = f'<p class="eye rv">Lo que incluye</p><h2 class="rv">{p["eq_t"][0]}<br><span class="gt">{p["eq_t"][1]}</span></h2><p class="sub rv">{p["eq_p"]}</p>'
    if estilo == 'lista':
        items = ''.join(f'<div>{S(ic, "", "1.6")}<h3>{t}</h3><p>{x}</p></div>' for ic, t, x in p['cards'])
        return f'<section class="scr light">{cab}<div class="x-list">{items}</div></section>'
    cards = ''.join(f'<div class="cd{" w2" if i in (0, 5) else ""}" tabindex="0"><div class="ico m-wig">{S(ic, "", "1.6")}</div><div class="ct"><h3>{t}</h3><p>{x}</p></div></div>' for i, (ic, t, x) in enumerate(p['cards']))
    return f'<section class="scr">{cab}<div class="bento">{cards}</div></section>'

def b_pasos(p, d):
    estilo = d.get('pasos', 'mov')
    if estilo == 'mov':
        pasos = ''.join(f'<li tabindex="0"><span class="rn">{ROM[i]}</span><div><h3>{t}</h3></div><p>{x}</p><span class="eq" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span></li>' for i, (t, x) in enumerate(p['pasos']))
        return f'<section id="como" class="scr orq"><p class="eye rv">Cómo trabajo</p><h2 class="rv">Cuatro pasos.<br><span class="gt">Una sola dirección.</span></h2><ol class="mov m4">{pasos}</ol></section>'
    oscuro = ' x-dark2' if estilo == 'linea-oscura' else ' light'
    pasos = ''.join(f'<div class="rv"><h3>{t}</h3><p>{x}</p></div>' for t, x in p['pasos'])
    tit = d.get('pasos_t', ('Así trabajamos.', 'Paso a paso.'))
    return f'<section id="como" class="scr{oscuro}"><p class="eye rv">Cómo trabajo</p><h2 class="rv">{tit[0]}<br><span class="gt">{tit[1]}</span></h2><div class="x-steps">{pasos}</div></section>'

def b_resultados(p, d):
    estilo = d.get('resultados', 'pz')
    nota = f'<p class="src">{p["nota"]}</p>' if p.get('nota') else ('<p class="src">Resultados reales de negocios que acompaño. Cada negocio es distinto.</p>' if d.get('reales', True) else '')
    tit = d.get('res_t', ('Números,', 'no promesas.'))
    if estilo == 'grande':
        (ic, n, t), *rest = p['prueba']
        s = ''.join(f'<div>{S(i2)}<b>{n2}</b><span>{t2}</span></div>' for i2, n2, t2 in rest)
        cuerpo = f'<div class="x-big"><div class="m">{S(ic)}<b>{n}</b><span>{t}</span></div><div class="s">{s}</div></div>'
    else:
        cuerpo = '<div class="pz">' + ''.join(f'<div>{S(ic)}<b>{n}</b><span>{t}</span></div>' for ic, n, t in p['prueba']) + '</div>'
    return f'<section class="scr light tech"><p class="mono-l rv"><i></i>{d.get("res_e", "Resultados")}</p><h2 class="rv">{tit[0]}<br><span class="gt">{tit[1]}</span></h2>{cuerpo}{nota}</section>'

def b_faq(p, d):
    faq = ''.join(f'<details><summary>{q}<i aria-hidden="true">+</i></summary><p>{a}</p></details>' for q, a in p['faq'])
    return f'<section class="scr light" style="min-height: auto; padding-top: 120px; padding-bottom: 120px"><p class="eye rv">Preguntas frecuentes</p><h2 class="rv" style="font-size: clamp(36px,4.6vw,60px)">Lo que todos<br><span class="gt">me preguntan.</span></h2><div class="faq">{faq}</div></section>'

def b_cierre(p, d):
    return '''<section class="scr light tech cierre">
<p class="mono-l"><i></i>Cupos limitados cada mes</p>
<h2>No trabajo con todos.<br><span class="gt">Trabajo con los que van en serio.</span></h2>
<p class="sub">Pocas empresas al mes, dirigidas de verdad. <b class="sb">¿La tuya es la próxima?</b></p>
<a href="#solicitud" class="btn btn-a fin-b" style="margin-top: 40px; min-height: 64px; padding: 0 44px; font-size: 19px; background: var(--dark); color: #fff">Solicitar mi diagnóstico <span aria-hidden="true">→</span></a>
<p class="fin-n">2 minutos · Respuesta en 48 horas · Sin compromiso</p>
</section>'''

# ---------- secciones especiales ----------
def e_comparacion(p, d):
    filas = [('Qué entrega', 'Anuncios y publicaciones', 'Clientes y ventas'), ('Cómo se mide', 'Clics, alcance y likes', 'Costo por cliente y facturación'), ('Consultas que llegan', 'No es su tema', 'Guion, tiempos y seguimiento'), ('Tu equipo de ventas', 'No lo conoce', 'Lo entreno para cerrar'), ('Tus números', 'Un reporte con gráficos', 'Un tablero con cada venta')]
    rows = '<div class="r"><span></span><span class="no">Agencia tradicional</span><span class="yo">Conmigo</span></div>' + ''.join(f'<div class="r"><b>{a}</b><span class="no">{b}</span><span class="yo">{c}</span></div>' for a, b, c in filas)
    return f'<section class="scr light"><p class="eye rv">La diferencia</p><h2 class="rv">Una agencia hace anuncios.<br><span class="gt">Yo dirijo ventas.</span></h2><div class="x-vs rv">{rows}</div></section>'

def e_paises(p, d):
    pais = ''.join(f'<span>{x}</span>' for x in ['Canadá', 'EE. UU.', 'España', 'México', 'Uruguay', 'Cuba'])
    return f'<section class="x-band" style="background-image:url(img/calle-montevideo.jpg)"><div class="x-w"><p class="mono-l"><i></i>Desde Montevideo</p><h2>Empresas de seis países<br><span class="gt">ya venden con mi método.</span></h2><div class="x-pais">{pais}</div></div></section>'

def e_serp(p, d):
    return f'''<section class="scr tech"><p class="mono-l rv"><i></i>Así te encuentran</p><h2 class="rv">Primero en Google.<br><span class="gt">Frente a quien quiere contratar.</span></h2>
<div class="x-serp rv"><div class="x-q">{S("search")}<span>especialista en google ads cerca de mí</span></div>
<div class="x-ad"><small><b>Patrocinado</b> · tuempresa.com</small><h3>Experta en Google Ads | Campañas que venden</h3><p>Pagas por clientes, no por clics. Auditoría y gestión de tu cuenta. Pide tu diagnóstico.</p></div>
<div class="x-org"><i></i><i></i><i></i></div></div>
<div class="x-neg"><div class="fu"><h3>{S("filter")}Bloqueo a quien no compra</h3><div class="x-chips"><span>gratis</span><span>curso</span><span>qué es</span><span>empleo</span><span>tutorial</span><span>pdf</span><span>sueldo</span></div></div>
<div class="en"><h3>{S("target")}Apuesto a quien contrata</h3><div class="x-chips"><span>agencia</span><span>contratar</span><span>precio</span><span>especialista</span><span>cotización</span><span>cerca de mí</span></div></div></div></section>'''

def e_meta(p, d):
    return f'''<section class="scr light"><p class="eye rv">Instagram y Facebook</p><h2 class="rv">Menos costo por clic.<br><span class="gt">Más mensajes que compran.</span></h2>
<div class="x-meta"><div class="x-ph rv"><div class="scrn"><div><div class="bars"><i></i><i></i><i></i></div><div class="who"><i></i><span>tuempresa <small>· Publicidad</small></span></div></div><div><p class="cap">¿Tu publicidad trae likes o clientes?</p><div class="cta">Enviar mensaje</div></div></div></div>
<div class="x-cost"><h3>Clínica estética</h3><p>Costo por clic antes y después de ordenar la cuenta.</p>
<div class="x-bar"><div><span>Antes</span><b>US$ 80</b></div><i style="width:100%"></i></div>
<div class="x-bar ok"><div><span>Después</span><b>US$ 35</b></div><i style="width:44%"></i></div>
<div class="x-bar ok"><div><span>Retorno de la publicidad</span><b>hasta 9,63x</b></div><i style="width:96%"></i></div></div></div></section>'''

def e_formula(p, d):
    return f'''<section class="scr tech"><p class="mono-l rv"><i></i>Mi fórmula de respuesta</p><h2 class="rv">No respondas todo de golpe.<br><span class="gt">Lleva la conversación.</span></h2>
<div class="x-form"><div>{S("msg")}<b>El cliente escribe</b><span>Pregunta precio, horario o disponibilidad.</span></div><div class="ar" aria-hidden="true">→</div>
<div>{S("mic")}<b>Respondes en 2 líneas</b><span>Claro, corto y con calidez.</span></div><div class="ar" aria-hidden="true">→</div>
<div>{S("target")}<b>Haces 1 pregunta</b><span>La que te acerca al cierre.</span></div></div>
<div class="x-res">{S("zap")}<span>2 líneas de respuesta + 1 pregunta = <b>más control de la conversación.</b></span></div></section>'''

def e_resenas(p, d):
    rv = [('Ayer tuve una sesión con Yinet por zoom, que significó un antes y un después para mi proyecto. En menos de una hora me aportó mucha claridad y me marcó un norte hacia el que debo enfocar mi trabajo.', 'Mirtha Noriega Lima', 'M'),
          ('Excelentes clases. Yinet es muy buena en el tema de vender, me ha ayudado mucho a entender las cosas que no estaba haciendo y de esa manera estaba dejando de lado posibles ventas.', 'Gustavo Cisnero', 'G')]
    cards = ''.join(f'<figure class="x-rv rv" style="margin:0"><span class="st" aria-label="5 estrellas">★★★★★</span><p>“{t}”</p><footer><i>{ini}</i><span>{n}<small>Reseña en Google</small></span></footer></figure>' for t, n, ini in rv)
    return f'<section class="scr light"><p class="eye rv">Lo que dicen</p><h2 class="rv">Antes no cerraban.<br><span class="gt">Ahora entienden por qué.</span></h2><div class="x-rev2">{cards}</div></section>'

def e_kanban(p, d):
    col = [('Nuevo', [('Consulta por Instagram', 'hace 1 min'), ('Formulario web', 'hace 4 min')]), ('Respondido', [('Pidió precio', 'seguimiento hoy 17:00'), ('Envió fotos', 'respondido en 1 min')]), ('Cita o propuesta', [('Cita jueves 10:00', 'recordatorio enviado')]), ('Venta', [('Cerrado · US$ 1.200', 'origen: Google Ads'), ('Cerrado · US$ 850', 'origen: Meta Ads')])]
    h = ''.join(f'<div><h4><span>{t}</span><span>{len(c)}</span></h4>' + ''.join(f'<p>{a}<small>{b}</small></p>' for a, b in c) + '</div>' for t, c in col)
    return f'<section class="scr"><p class="eye rv">Tu CRM, ordenado</p><h2 class="rv">Cada cliente en su etapa.<br><span class="gt">Ninguno se pierde.</span></h2><div class="x-kb">{h}</div><p class="src">Ejemplo ilustrativo con datos ficticios.</p></section>'

def e_orden(p, d):
    bef = ''.join(f'<li>{S(ic)}{t}</li>' for ic, t in [('layout', 'Tres planillas que no coinciden'), ('msg', 'Pedidos sueltos en WhatsApp'), ('dollar', 'Cobros que nadie sigue'), ('clock', 'El cierre del mes, a mano')])
    kpi = [('trend', 'Ventas del mes', 'US$&nbsp;48.200', '+12%', ''), ('dollar', 'Gastos', 'US$&nbsp;29.650', '-4%', ''), ('chart', 'Margen', '38%', '+3 pts', ''), ('clock', 'Por cobrar', 'US$&nbsp;6.300', '9 facturas', 'dn')]
    k = ''.join(f'<div><small>{S(ic)}{t}</small><b>{v}</b><em class="{c}">{e}</em></div>' for ic, t, v, e, c in kpi)
    return f'''<section class="scr light tech"><p class="mono-l rv"><i></i>Números en regla</p><h2 class="rv">De cinco lugares<br><span class="gt">a una sola pantalla.</span></h2>
<div class="x-ord"><div class="x-bef rv"><h3>Antes</h3><ul>{bef}</ul></div>
<div class="x-aft rv"><h3>Después · tablero de control</h3><div class="x-kpi">{k}</div>
<div class="x-spark"><small>Ventas por semana</small><svg viewBox="0 0 300 90" preserveAspectRatio="none" aria-hidden="true"><path class="a" d="M0 78 L37 70 L75 72 L112 58 L150 60 L187 44 L225 40 L262 26 L300 18 L300 90 L0 90Z"/><path class="l" d="M0 78 L37 70 L75 72 L112 58 L150 60 L187 44 L225 40 L262 26 L300 18"/></svg></div>
<p class="x-demo">Ejemplo con datos ficticios.</p></div></div></section>'''

def e_tienda(p, d):
    hs = [22, 30, 26, 38, 35, 44, 41, 52, 58, 55, 70, 86]
    bars = ''.join(f'<i class="{"h" if i >= 8 else ""}" style="height:{v}%"></i>' for i, v in enumerate(hs))
    top = ''.join(f'<div><span>{n}</span><b>{u}</b><i style="width:{w}%"></i></div>' for n, u, w in [('Producto estrella', '412 ventas', 100), ('Kit de regalo', '268 ventas', 65), ('Producto de temporada', '190 ventas', 46), ('Accesorio', '121 ventas', 29)])
    return f'''<section class="scr light"><p class="eye rv">Tu tienda, cada semana</p><h2 class="rv">Ventas que suben.<br><span class="gt">Costo que no se&nbsp;dispara.</span></h2>
<div class="x-shop"><div class="rv"><h3>Ventas semanales</h3><p class="sm">Cuando la publicidad, el catálogo y la tienda trabajan juntos.</p><div class="x-chart">{bars}</div><div class="x-lab"><span>Semana 1</span><span>Semana 12</span></div></div>
<div class="rv"><h3>Lo que más se vende</h3><p class="sm">Así decidimos dónde poner el presupuesto.</p><div class="x-top">{top}</div><div class="x-toast" style="margin-top:18px">{S("cart")}<div><b>Nueva compra</b><small>desde Google Shopping</small></div><em>US$ 64</em></div></div></div>
<p class="src">Ejemplo ilustrativo. Cada tienda es distinta.</p></section>'''

def e_web(p, d):
    return f'''<section class="scr light tech"><p class="mono-l rv"><i></i>Rápida y clara</p><h2 class="rv">Se entiende en 3 segundos.<br><span class="gt">Carga en menos de&nbsp;2.</span></h2>
<div class="x-dev rv"><div class="x-br"><div class="bar"><i></i><i></i><i></i><span>tuempresa.com/servicio</span></div>
<div class="pg"><div><b>El título que tu cliente buscó.</b><p>Una idea por pantalla, fotos reales y un solo botón.</p><u>Pedir cotización</u></div><img src="img/web-drp.jpg" alt="" loading="lazy"></div></div>
<div class="x-mob"><div><img src="img/web-drp.jpg" alt="" loading="lazy"><b>El título que tu cliente buscó.</b><u>Pedir cotización</u></div></div>
<div class="x-gauge"><svg viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="18" fill="none" stroke="#E5E5EA" stroke-width="5"/><circle cx="22" cy="22" r="18" fill="none" stroke="#1E8E3E" stroke-width="5" stroke-dasharray="113" stroke-dashoffset="8" stroke-linecap="round" transform="rotate(-90 22 22)"/></svg><div><b>1,4 s</b><small>carga en celular</small></div></div></div></section>'''

def e_agenda(p, d):
    dias = ['Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb']
    horas = ['9:00', '10:00', '11:00', '12:00', '16:00', '17:00', '18:00']
    llenos = {(0,0),(0,1),(0,3),(0,5),(1,0),(1,2),(1,3),(1,4),(1,6),(2,1),(2,2),(2,5),(2,6),(3,0),(3,1),(3,3),(3,4),(3,5),(4,0),(4,2),(4,3),(4,5),(4,6),(5,0),(5,1),(5,2)}
    conf = {(2,0),(0,6),(5,3)}
    g = '<small></small>' + ''.join(f'<small>{x}</small>' for x in dias)
    for h, hr in enumerate(horas):
        g += f'<small class="t">{hr}</small>' + ''.join(f'<i class="{"f" if (dd,h) in llenos else ("c" if (dd,h) in conf else "")}"></i>' for dd in range(6))
    return f'''<section class="scr light"><p class="eye rv">Tu agenda</p><h2 class="rv">De huecos en la semana<br><span class="gt">a agenda llena.</span></h2>
<div class="x-ag rv"><div class="hd"><b>Semana del consultorio</b><span>26 citas · 3 por confirmar</span></div><div class="x-gr">{g}</div>
<div class="x-leg"><span><i style="background:var(--acc2)"></i>Cita confirmada</span><span><i style="background:var(--tint);border:1px dashed var(--acc)"></i>Por confirmar</span></div></div>
<p class="src">Ejemplo ilustrativo con datos ficticios.</p></section>'''


def b_marquee(p, d):
    AC = {'queretaro':'Querétaro','leon':'León','celaya':'Celaya','uruguay':'Uruguay','montevideo':'Montevideo','guanajuato':'Guanajuato','pagina':'página','paginas':'páginas','automatizacion':'automatización','medico':'médico','medicos':'médicos','medica':'médica','clinica':'clínica','clinicas':'clínicas','estetica':'estética','esteticas':'estéticas','gestion':'gestión','electronico':'electrónico','consultoria':'consultoría','capacitacion':'capacitación','implementacion':'implementación','auditoria':'auditoría','asesoria':'asesoría','publicitaria':'publicitaria','diseñador':'diseñador','campañas':'campañas','analisis':'análisis','tecnica':'técnica','mexico':'México','odontologia':'odontología','dentistas':'dentistas','linea':'línea','busqueda':'búsqueda','metodo':'método','administracion':'administración','adwords':'AdWords','google':'Google','sem':'SEM','youtube':'YouTube','ads':'Ads','meta':'Meta','facebook':'Facebook','instagram':'Instagram','shopify':'Shopify','kommo':'Kommo','crm':'CRM','ia':'IA','whatsapp':'WhatsApp','ecommerce':'ecommerce','cuanto':'cuánto','generacion':'generación','prospeccion':'prospección','atencion':'atención','gestion':'gestión'}
    fix = lambda k: ' '.join(AC.get(w, w) for w in k.split()).replace('google ads','Google Ads').replace('meta ads','Meta Ads').replace('facebook ads','Facebook Ads').replace('facebook','Facebook').replace('instagram','Instagram').replace('shopify','Shopify').replace('kommo','Kommo').replace('crm','CRM').replace(' ia',' IA').replace('whatsapp','WhatsApp')
    seen, kws = set(), []
    for k in (mapa.get(p['slug'], []) or p['kw']):
        k = ' '.join(w for w in fix(k).split() if w.lower() not in ('querétaro','queretaro','león','leon','celaya','uruguay','montevideo','guanajuato'))
        k = re.sub(r'\s+(en|de)$', '', k).strip()
        if len(k) < 4: continue
        base = k.replace('s ', ' ')
        if base in seen: continue
        seen.add(base); kws.append(k[0].upper() + k[1:])
        if len(kws) == 10: break
    kws = d.get('mq') or kws
    row = ''.join(f'<span>{k}</span>' for k in kws)
    return f'<div class="x-mq" aria-hidden="true"><div>{row}{row}</div></div>'

def e_eventia(p, d):
    hechos = [('chart', 'Panel de control con eventos, cobros y saldos'), ('dollar', 'Flujo de caja: qué se puede gastar y qué no'), ('cal', 'Calendario con equipo asignado y saldo por evento'), ('users', 'Pagos al equipo por evento, sin olvidos'), ('mega', 'Costo por cliente y retorno de la publicidad'), ('kanban', 'Entregas a clientes con fecha y avance')]
    li = ''.join(f'<li>{S(ic)}<span>{t}</span></li>' for ic, t in hechos)
    nums = [('24', 'pestañas conectadas en un solo archivo'), ('1', 'pantalla para ver todo el negocio'), ('0', 'cuentas a mano al cerrar el mes'), ('Diario', 'avisos de lo que requiere atención')]
    n = ''.join(f'<div class="rv"><b>{a}</b><span>{b}</span></div>' for a, b in nums)
    return f'''<section class="scr light tech" style="padding-top:110px;padding-bottom:110px"><div class="x-ev">
<div><p class="tag rv">{S("spark")}Caso de éxito · Eventia</p>
<h2 class="rv">Un estudio de eventos<br><span class="gt">con todo el negocio en una pantalla.</span></h2>
<p class="lead rv">Estudio de fotografía y video para bodas y XV años. Mucho trabajo y la información repartida en muchos lugares. Diseñé Eventia, su sistema de administración: cobros, gastos, equipo, entregas y publicidad conectados, con la IA ordenando los datos de fondo.</p>
<ul class="rv">{li}</ul>
<a class="go" href="eventia.html">Ver el tablero de muestra <span aria-hidden="true">→</span></a></div>
<a class="x-shot rv" href="eventia.html" aria-label="Abrir el tablero de muestra de Eventia"><div class="bar"><i></i><i></i><i></i><span>eventia · panel de control</span></div><img src="img/eventia-panel.jpg" alt="Panel de control de Eventia con eventos, cobros, saldos y ventas" loading="lazy" width="1920" height="1200"></a>
</div><div class="x-evn">{n}</div><p class="src">El tablero de muestra usa nombres y números ficticios.</p></section>'''

CASOS_WEB = [
 dict(url='https://davidrochephotography.mx', dom='davidrochephotography.mx', img='web-drp.jpg', rubro='Fotografía de bodas y XV años · México', nombre='David Roche Photography',
      txt='Una web que trabaja como vendedor: catálogo por temporada, páginas por ciudad para aparecer en Google y cotización directa.',
      ch=['Catálogos 2027', 'Páginas por ciudad', 'Avisos al celular', 'Conectada a Eventia']),
 dict(url='https://elmiradormotul.mx/', dom='elmiradormotul.mx', img='web-mirador.jpg', rubro='Restaurante de cocina yucateca · Motul, Yucatán', nombre='El Mirador',
      txt='Un restaurante de mercado con web propia: carta en línea, horario al día, cómo llegar y la historia de su cocinero, pensada para quien busca huevos motuleños.',
      ch=['Carta en línea', 'Abierto o cerrado en vivo', 'Cómo llegar', 'Google y mapas']),
]

def e_casosweb(p, d):
    cards = ''.join(f'''<a class="x-case rv" href="{c["url"]}" target="_blank" rel="noopener"><div class="bar"><i></i><i></i><i></i><span>{c["dom"]}</span></div><div class="im"><img src="img/{c["img"]}" alt="Página web de {c["nombre"]}" loading="lazy"></div><div class="tx"><small>{c["rubro"]}</small><h3>{c["nombre"]}</h3><p>{c["txt"]}</p><div class="ch">{"".join(f"<span>{x}</span>" for x in c["ch"])}</div><em>Ver la web →</em></div></a>''' for c in CASOS_WEB)
    return f'<section class="scr light"><p class="eye rv">Casos de éxito</p><h2 class="rv">Webs que ya venden.<br><span class="gt">Míralas en vivo.</span></h2><div class="x-cw">{cards}</div></section>'

BLOG = 'https://yinetjimenez.com/analisis-de-casos/'
CASOS = {
 'viajes': ('trend', 'Agencia de viajes · Miami, EE. UU.', '+50%', 'viajes por carretera en temporada alta', ['Más consultas y ventas en viajes por carretera y a Punta Cana', 'Líder en viajes por carretera en Florida'], None),
 'plantas_g': ('cart', 'Tienda online de plantas · Montevideo, Uruguay', '+40%', 'conversiones con menor costo por clic', ['+60% de conversiones desde Google Ads', '+20% de ventas en temporadas fuertes'], None),
 'plantas_e': ('cart', 'Tienda online de plantas · Montevideo, Uruguay', '+20%', 'ventas en Black Friday y Navidad', ['+10% en temporadas de baja demanda', '+60% de conversiones desde Google Ads'], None),
 'floreria': ('spark', 'Florería de barrio · Montevideo, Uruguay', '51x', 'retorno en 5 días de campaña', ['75 ramos vendidos con US$ 55 de inversión', 'Audiencia ganadora en menos de 48 horas'], BLOG + 'campana-anuncios-meta-floreria/'),
 'estetica_fl': ('users', 'Clínica estética · Miami, EE. UU.', '+85%', 'pacientes en 3 años', ['+200% de consultas en 6 meses', '+40% en la tasa de cierre de tratamientos', 'Agenda al límite de su capacidad'], None),
 'clinica_uy': ('cal', 'Consultorio médico · Montevideo, Uruguay', '+75%', 'pacientes gracias a Meta Ads', ['Atención ampliada a 6 días por semana', 'Apertura de una segunda clínica'], None),
 'clinica_est': ('dollar', 'Clínica estética · Montevideo, Uruguay', 'hasta 9,63x', 'retorno en publicidad', ['Costo por clic de US$ 80 a US$ 35', 'Menos inversión, mismos pacientes'], None),
 'cierre': ('target', 'Clínica estética · Miami, EE. UU.', '+40%', 'en la tasa de cierre de tratamientos', ['Guion de atención y seguimiento', '+200% de consultas en 6 meses'], None),
}

def e_casos(p, d):
    cards = ''
    for k in d['casos']:
        ic, rub, num, t, li, url = CASOS[k]
        lis = ''.join(f'<li>{x}</li>' for x in li)
        a = f'<a href="{url}" target="_blank" rel="noopener">Leer el caso completo →</a>' if url else ''
        cards += f'<article class="x-c1 rv"><small>{S(ic)}{rub}</small><b>{num}</b><h3>{t}</h3><ul>{lis}</ul>{a}</article>'
    tit = d.get('casos_t', ('Casos reales.', 'Resultados medibles.'))
    return f'<section class="scr light tech"><p class="mono-l rv"><i></i>Casos de clientes</p><h2 class="rv">{tit[0]}<br><span class="gt">{tit[1]}</span></h2><div class="x-cs">{cards}</div><p class="src">Resultados reales de negocios que acompaño. Cada negocio es distinto.</p></section>'

ESP = dict(casos=e_casos, eventia=e_eventia, casosweb=e_casosweb, comparacion=e_comparacion, paises=e_paises, serp=e_serp, meta=e_meta, formula=e_formula, resenas=e_resenas, kanban=e_kanban, orden=e_orden, tienda=e_tienda, web=e_web, agenda=e_agenda)
BLQ = dict(dolor=b_dolor, incluye=b_incluye, pasos=b_pasos, resultados=b_resultados, faq=b_faq, cierre=b_cierre)

DISENO = {
 'agencia-de-marketing': dict(casos=['viajes','plantas_e','estetica_fl'], hero='split', foto=('palacio-salvo.jpg', 494, 742), incluye='bento', pasos='mov',
    orden=['comparacion', 'dolor', 'incluye', 'paises', 'pasos', 'casos', 'faq', 'cierre']),
 'experta-google-ads': dict(casos=['plantas_g','clinica_est','viajes'], web=True, hero='split', foto=('plantas-gesto.jpg', 990, 742), incluye='lista', pasos='linea', pasos_t=('De la búsqueda', 'a la venta.'), resultados='grande',
    orden=['serp', 'incluye', 'pasos', 'casos', 'faq', 'cierre']),
 'experta-meta-ads': dict(casos=['clinica_uy','viajes','floreria'], hero='dark', foto=('fondo-negro.jpg', 494, 742), incluye='bento', pasos='linea-oscura', pasos_t=('Rentable primero.', 'Escalar después.'),
    orden=['meta', 'dolor', 'incluye', 'pasos', 'casos', 'faq', 'cierre']),
 'consultoria-de-ventas': dict(casos=['cierre','clinica_uy'], casos_t=('Cuando el equipo cierra,', 'la empresa crece.'), hero='rev', foto=('oficina-pie.jpg', 556, 742), incluye='lista', pasos='linea', pasos_t=('Del primer mensaje', 'al cierre.'),
    orden=['dolor', 'formula', 'kanban', 'resenas', 'incluye', 'pasos', 'casos', 'faq', 'cierre']),
 'consultora-ia-empresas': dict(hero='stack', foto=('fondo-gris.jpg', 495, 742), incluye='lista', pasos='mov', reales=False, res_e='Lo que vas a tener', res_t=('Orden que se ve.', 'Cada semana.'),
    mq=['Administración de empresas', 'Control financiero', 'IA aplicada a negocios', 'Tablero de control', 'Flujo de caja', 'Automatización para empresas', 'Costo por cliente', 'Números en regla'],
    orden=['dolor', 'eventia', 'incluye', 'pasos', 'resultados', 'faq', 'cierre']),
 'gestion-ecommerce': dict(casos=['floreria','plantas_e'], casos_t=('Tiendas que venden', 'todos los días.'), hero='full', foto=('tienda-plantas.jpg',), toasts=[('cart', 'Nueva compra', 'Google Shopping', 'US$ 64'), ('repeat', 'Carrito recuperado', 'correo automático', 'US$ 112'), ('trend', 'Ventas del día', 'vs. ayer +18%', 'US$ 1.940')],
    incluye='bento', pasos='linea', pasos_t=('Primero los números.', 'Después, escalar.'), resultados='grande',
    orden=['tienda', 'incluye', 'pasos', 'casos', 'faq', 'cierre']),
 'paginas-web': dict(hero='rev', foto=('yinet-cafe.jpg', 960, 1280), incluye='lista', pasos='linea', pasos_t=('Primero el mensaje.', 'Después el diseño.'), reales=False, res_e='Lo que exijo', res_t=('Cada página,', 'con estas metas.'),
    orden=['casosweb', 'web', 'dolor', 'incluye', 'pasos', 'resultados', 'faq', 'cierre']),
 'marketing-medico': dict(casos=['estetica_fl','clinica_uy','clinica_est'], casos_t=('Consultorios con', 'agenda llena.'), hero='split', foto=('yinet-retrato.jpg', 959, 1280), incluye='bento', pasos='mov', resultados='grande',
    orden=['dolor', 'agenda', 'incluye', 'pasos', 'casos', 'faq', 'cierre']),
}

def pagina(p):
    d = DISENO[p['slug']]
    partes = [hero(p, d), b_marquee(p, d)]
    for k in d['orden']:
        partes.append((ESP.get(k) or BLQ[k])(p, d))
    form = modal.replace('<form class="apply" id="solicitud-form" data-destino="contacto@scalaconsultorias.com">', f'<form class="apply" id="solicitud-form" data-destino="contacto@scalaconsultorias.com">\n<input type="hidden" name="pagina" value="{p["slug"]}"><input type="hidden" name="origen" id="origen" value="">')
    partes += [form, lo_que_hago(p['slug'])]
    return doc(p['title'], p['desc'], '\n\n'.join(partes))
