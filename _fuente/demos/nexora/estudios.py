# Página /estudios/ con ilustración tipo radiografía de cada estudio
S='stroke="#cfe3ff" fill="none" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
F='fill="#e8f1fb"'
def box(inner):
    return f'<svg viewBox="0 0 160 110" role="img" aria-hidden="true"><rect width="160" height="110" rx="12" fill="url(#xr)"/>{inner}</svg>'
def teeth(y0,n,w,h,curve,inv=False):
    out=''
    for i in range(n):
        c=abs(i-(n-1)/2)
        y=y0+(c**2*curve if not inv else -c**2*curve)
        out+=f'<rect x="{18+i*(124/n):.1f}" y="{y:.1f}" width="{124/n-2:.1f}" height="{h-c*1.2:.1f}" rx="3" {F} opacity=".85"/>'
    return out
ILU={
'Ortopantomografía (panorámica)': box(teeth(30,16,7,22,.18)+teeth(56,16,7,20,.14,True)+f'<path d="M12 22 Q80 2 148 22" {S} opacity=".5"/><path d="M12 92 Q80 112 148 92" {S} opacity=".5"/>'),
'Bitewing': box(''.join(f'<path d="M{30+i*26} 54 v-22 q11 -8 22 0 v22 z" {F} opacity=".85"/><path d="M{30+i*26} 58 v22 q11 8 22 0 v-22 z" {F} opacity=".85"/>' for i in range(4))+f'<circle cx="69" cy="44" r="4" fill="#12284A"/><circle cx="69" cy="44" r="8" {S}/>'),
'ATM': box(f'<path d="M30 30 Q60 18 92 30 Q118 40 120 62" {S}/><path d="M50 86 Q78 70 96 74 L118 56" {S}/><circle cx="118" cy="52" r="9" {F} opacity=".85"/><path d="M104 40 q14 -6 26 6" {S} opacity=".6"/>'),
'Senos maxilares': box(f'<ellipse cx="80" cy="55" rx="42" ry="44" {S} opacity=".55"/><path d="M52 40 q10 -8 20 0 q-4 22 -10 24 q-6 -2 -10 -24z" {F} opacity=".8"/><path d="M88 40 q10 -8 20 0 q-4 22 -10 24 q-6 -2 -10 -24z" {F} opacity=".8"/><path d="M80 34 v30" {S}/><path d="M60 82 q20 10 40 0" {S}/>'),
'Telerradiografía': box(f'<path d="M58 92 Q40 80 42 56 Q42 24 76 18 Q112 14 122 40 Q126 56 116 62 L120 72 L112 74 L114 84 Q100 94 84 90 L78 98" {S}/><circle cx="102" cy="44" r="7" {S} opacity=".6"/><path d="M92 76 h16" {S} opacity=".7"/>'),
'Cefalometría oblicua': box(f'<g transform="rotate(-14 80 55)"><path d="M58 92 Q40 80 42 56 Q42 24 76 18 Q112 14 122 40 Q126 56 116 62 L120 72 L112 74 L114 84 Q100 94 84 90 L78 98" {S}/></g><path d="M22 96 L138 16" stroke="#5FE0C8" stroke-width="2" stroke-dasharray="5 5"/>'),
'Mediciones · telemetría': box(f'<path d="M58 92 Q40 80 42 56 Q42 24 76 18 Q112 14 122 40 Q126 56 116 62 L120 72 L112 74 L114 84 Q100 94 84 90 L78 98" {S} opacity=".55"/><g stroke="#5FE0C8" stroke-width="2" fill="none"><path d="M60 40 L104 46 L96 86"/><path d="M50 62 L120 66"/></g><g fill="#5FE0C8"><circle cx="60" cy="40" r="3.5"/><circle cx="104" cy="46" r="3.5"/><circle cx="96" cy="86" r="3.5"/><circle cx="50" cy="62" r="3.5"/><circle cx="120" cy="66" r="3.5"/></g>'),
'Frontal AP / PA': box(f'<path d="M80 12 Q118 12 120 50 Q120 74 106 88 Q94 100 80 100 Q66 100 54 88 Q40 74 40 50 Q42 12 80 12z" {S}/><ellipse cx="64" cy="48" rx="10" ry="9" {F} opacity=".75"/><ellipse cx="96" cy="48" rx="10" ry="9" {F} opacity=".75"/><path d="M80 56 l-5 12 h10z" {F} opacity=".75"/><path d="M62 80 q18 8 36 0" {S}/><path d="M80 12 v88" stroke="#5FE0C8" stroke-width="1.5" stroke-dasharray="4 5"/>'),
'Carpal': box(f'<path d="M58 100 L60 66 Q62 56 72 54 L98 54 Q108 56 108 66 L106 100" {S}/>'+''.join(f'<g {F} opacity=".85"><rect x="{x}" y="{y}" width="7" height="12" rx="3"/><rect x="{x}" y="{y-15}" width="7" height="12" rx="3"/><rect x="{x}" y="{y-28}" width="7" height="10" rx="3"/></g>' for x,y in ((64,40),(75,36),(86,38),(97,44)))+f'<rect x="44" y="62" width="7" height="12" rx="3" {F} opacity=".85" transform="rotate(-35 47 68)"/><g {F} opacity=".7"><circle cx="72" cy="78" r="4"/><circle cx="82" cy="76" r="4"/><circle cx="92" cy="78" r="4"/><circle cx="77" cy="88" r="4"/><circle cx="88" cy="88" r="4"/></g>'),
'Carpeta de estudio para ortodoncia': box(f'<rect x="30" y="30" width="66" height="54" rx="6" {S} opacity=".45" transform="rotate(-9 63 57)"/><rect x="48" y="22" width="80" height="64" rx="7" fill="#0d3466" stroke="#cfe3ff" stroke-width="2.2"/><path d="M60 46 Q88 34 116 46" {S}/><path d="M60 62 Q88 74 116 62" {S}/><path d="M60 76 h30" stroke="#5FE0C8" stroke-width="2.2"/><path d="M48 30 h28 l6 -8 h-34z" {F} opacity=".6"/>'),
'Fotografía clínica': box(f'<rect x="38" y="30" width="84" height="56" rx="10" {S}/><path d="M62 30 l6 -9 h24 l6 9" {S}/><circle cx="80" cy="58" r="17" {S}/><path d="M72 58 q8 7 16 0" stroke="#5FE0C8" stroke-width="2.4" fill="none" stroke-linecap="round"/><circle cx="110" cy="40" r="3" {F}/>'),
}
GRUPOS=[
 ('Diagnóstico general','Para controles, caries, dolor y planificación de tratamientos.',[
  ('Ortopantomografía (panorámica)','Panorámica dental, placa panorámica u OPT','Muestra en una sola imagen todos los dientes, las raíces, los maxilares y las articulaciones.','Controles generales, muelas de juicio y planificación de tratamientos.'),
  ('Bitewing','Aleta de mordida','Muestra las coronas de los dientes de arriba y de abajo, una junto a la otra.','Detectar caries entre los dientes y controlar el nivel del hueso.'),
  ('ATM','Articulación temporomandibular','Muestra las articulaciones que unen la mandíbula con el cráneo.','Dolor, ruidos o dificultad para abrir y cerrar la boca.'),
  ('Senos maxilares','Senos paranasales','Muestra los senos maxilares, por encima de las muelas superiores.','Estudios previos a implantes o molestias en el maxilar superior.'),
 ]),
 ('Estudios de ortodoncia','Los estudios que pide tu ortodoncista para planificar el tratamiento.',[
  ('Carpeta de estudio para ortodoncia','Con o sin mediciones','Reúne en un solo paquete los estudios que pide tu ortodoncista. La versión con mediciones incluye también el análisis de medidas.','Diagnóstico y planificación del tratamiento de ortodoncia.'),
  ('Telerradiografía','Lateral de cráneo','Muestra el perfil del cráneo, los maxilares y los dientes.','Base de la cefalometría y del diagnóstico de ortodoncia.'),
  ('Mediciones · telemetría','Análisis de medidas','Trazados de puntos, ángulos y distancias sobre las radiografías.','Que el ortodoncista planifique el tratamiento con datos precisos.'),
  ('Cefalometría oblicua','Proyección oblicua','Imagen del cráneo tomada en ángulo, que complementa el estudio de perfil.','Completar el diagnóstico cuando el ortodoncista lo indica.'),
  ('Frontal AP / PA','Cráneo de frente','Muestra el cráneo y la cara de frente.','Evaluar la simetría de la cara y de los maxilares.'),
  ('Carpal','Mano y muñeca','Muestra los huesos de la mano y la muñeca.','Conocer la edad ósea y la etapa de crecimiento antes de un tratamiento.'),
  ('Fotografía clínica','Fotos de cara y boca','Fotos de frente, de perfil y del interior de la boca.','Registrar el caso y comparar el antes y el después.'),
 ]),
]
RX={'Ortopantomografía (panorámica)':('panoramica',760,341),'Bitewing':('bitewing',760,461),'ATM':('atm',760,461),'Senos maxilares':('senos',760,702),
 'Telerradiografía':('tele-lateral',760,616),'Cefalometría oblicua':('oblicua',760,602),'Frontal AP / PA':('frontal',760,600),'Carpal':('carpal',760,601),
 'Carpeta de estudio para ortodoncia':('orto',760,462),'Mediciones · telemetría':('mediciones',760,600),'Fotografía clínica':('foto-clinica',760,528)}
CORTO={'Ortopantomografía (panorámica)': 'Todos tus dientes en una sola imagen.', 'Bitewing': 'Para encontrar caries entre los dientes.', 'ATM': 'Si te duele o te suena la mandíbula.', 'Senos maxilares': 'Antes de un implante arriba.', 'Carpeta de estudio para ortodoncia': 'Todo lo que pide tu ortodoncista, junto.', 'Telerradiografía': 'Tu perfil, para planificar la ortodoncia.', 'Mediciones · telemetría': 'Las medidas para planificar tu tratamiento.', 'Cefalometría oblicua': 'Una vista en ángulo que completa el perfil.', 'Frontal AP / PA': 'Tu cara de frente, para ver la simetría.', 'Carpal': 'Para saber cuánto te falta crecer.', 'Fotografía clínica': 'Fotos de tu cara y tu sonrisa.'}
def visual(t):
    if t in RX:
        n,w,h=RX[t]
        return f'<div class="nx-ei rx"><img src="../img/rx-{n}.webp" width="{w}" height="{h}" alt="Ejemplo de {t.lower()}" loading="lazy" decoding="async"></div>'
    return f'<div class="nx-ei">{ILU[t]}</div>'
def pagina(WA_GEN, ICONWA):
    defs='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><radialGradient id="xr" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#1d4f86"/><stop offset="1" stop-color="#06203f"/></radialGradient></defs></svg>'
    out=defs+'''<section class="nx-ph es-h"><div class="nx-w es-hg"><div><span class="nx-k" style="color:var(--ac)">Estudios</span><h1>Estudios dentales a precio accesible</h1><p>Tocá el estudio que te pidieron y te pasamos el precio por WhatsApp. Hasta 6 cuotas.</p>
<div class="nx-ctas" style="margin-top:22px"><a class="nx-btn b" href="'''+WA_GEN+'''" data-wz="pac" target="_blank" rel="noopener">'''+ICONWA+'''Consultar precio</a></div>'''+'</div><img class="es-hi" src="../img/odontologo-explica-rx-1400.webp" srcset="../img/odontologo-explica-rx-700.webp 700w,../img/odontologo-explica-rx-1400.webp 1400w" sizes="(max-width:860px) 92vw,520px" width="1400" height="788" alt="Odontólogo explicando una radiografía panorámica a su paciente" fetchpriority="high"></div></section>'
    out+='<section class="nx-sec nx-an" id="g0"><div class="nx-w"><h2 class="nx-h2">Todos nuestros estudios</h2><p class="nx-sub">Diagnóstico general y ortodoncia, en un mismo lugar. Tocá el que te pidieron.</p><div class="es-g">'
    for i,(g,sub,items) in enumerate(GRUPOS):
        tg='General' if i==0 else 'Ortodoncia'
        for t,alias,que,para in items:
            n,w,h=RX[t]
            out+=f'''<a class="es-c" href="{WA_GEN}" data-wz="pac" data-es="{t}" target="_blank" rel="noopener"><span class="es-i"><img src="../img/rx-{n}.webp" width="{w}" height="{h}" alt="Ejemplo de {t.lower()}" loading="lazy" decoding="async"><small class="es-tg">{tg}</small></span>
<span class="es-b"><b>{t.replace(" (panorámica)","")}</b><span>{CORTO[t]}</span><em>Ver precio →</em></span></a>'''
    out+='</div><p class="nx-nota">Radiografías de ejemplo tomadas con equipos Eagle de Dabi Atlante, la misma línea de equipos que usamos en Nexora.</p></div></section>'
    out+=f'''<section class="nx-sec os"><div class="nx-w nx-bd"><div><span class="nx-k">¿No sabés cuál necesitás?</span><h2>Envianos una foto de la orden de tu odontólogo y te decimos qué radiografía es y cuánto cuesta.</h2></div><a class="nx-btn b" href="{WA_GEN}" data-wz="pac" target="_blank" rel="noopener">{ICONWA}Consultar por WhatsApp</a></div></section>'''
    return out
CSS=r"""
.es-i{position:relative}.es-tg{position:absolute;top:10px;left:10px;background:rgba(255,255,255,.92);color:var(--nv);font-size:11px;font-weight:700;padding:4px 9px;border-radius:999px;letter-spacing:.02em}

.es-hg{display:grid;grid-template-columns:1.1fr 1fr;gap:40px;align-items:center}
.es-hi{width:100%;height:auto;border-radius:24px;display:block;box-shadow:0 24px 50px rgba(0,0,0,.35)}
@media(max-width:860px){.es-hg{grid-template-columns:1fr;gap:28px}.es-hi{margin-top:8px}}

.es-g{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:28px}
.es-c{display:flex;flex-direction:column;background:#05080d;border-radius:22px;overflow:hidden;text-decoration:none;color:#fff;transition:transform .25s,box-shadow .25s}
.es-c:hover{transform:translateY(-5px);box-shadow:0 18px 40px rgba(18,40,74,.25)}
.es-i{display:block;height:200px;overflow:hidden}
.es-i img{width:100%;height:100%;object-fit:cover;object-position:center 35%;display:block;transition:transform .5s}
.es-c:hover .es-i img{transform:scale(1.06)}
.es-b{display:grid;gap:4px;padding:16px 18px 18px}
.es-b b{font-size:18px}.es-b span{font-size:15px;color:#b9c8dc;line-height:1.4}.es-b em{font-style:normal;color:var(--ac);font-weight:700;font-size:14px;margin-top:6px}
@media(max-width:860px){.es-g{grid-template-columns:1fr 1fr;gap:12px}.es-i{height:130px}.es-b{padding:12px 14px 14px}.es-b b{font-size:16px}.es-b span{font-size:13px}}

.nx-jump{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.nx-jump a{background:rgba(255,255,255,.12);color:#fff;text-decoration:none;padding:8px 16px;border-radius:999px;font-weight:600;font-size:15px}
.nx-eg{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:30px}
.nx-ec{background:#fff;border-radius:20px;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 10px 30px rgba(18,40,74,.07)}
.nx-sec:not(.cl) .nx-ec{background:var(--ce);box-shadow:none}
.nx-ei{padding:14px 14px 0}
.nx-ei svg{display:block;width:100%;height:auto;border-radius:12px}
.nx-ei.rx{aspect-ratio:160/110;margin:14px 14px 0;padding:0;background:#05080d;border-radius:12px;display:grid;place-items:center;overflow:hidden}
.nx-ei.rx img{max-width:100%;max-height:100%;width:auto;height:auto;display:block}
.nx-nota{font-size:13px;color:var(--su);margin-top:18px}
.nx-eb{padding:16px 20px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.nx-eb h3{font-size:19px;font-weight:800;color:var(--nv)}
.nx-ea{font-size:13px;font-weight:600;color:var(--az);margin-top:-4px}
.nx-eb p{font-size:15px;color:var(--su)}
.nx-eb p b{color:var(--tx);font-weight:600}
.nx-el{margin-top:auto;align-self:flex-start;display:inline-flex;align-items:center;gap:6px;padding:10px 16px;border-radius:999px;background:var(--az);color:#fff;text-decoration:none;font-weight:600;font-size:14px}
.nx-el svg{width:17px;height:17px}
@media(max-width:1080px){.nx-eg{grid-template-columns:repeat(3,1fr)}}@media(max-width:860px){.nx-eg{grid-template-columns:1fr 1fr}}
@media(max-width:600px){.nx-eg{grid-template-columns:1fr}}
"""
