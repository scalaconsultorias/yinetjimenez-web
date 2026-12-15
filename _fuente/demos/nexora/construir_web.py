#!/usr/bin/env python3
# Genera la web de Nexora Imagen (4 páginas + aviso de privacidad)
import re, os, shutil, json, urllib.parse
import estudios as EST
OUT = os.environ.get('NX_OUT', '/home/claude/yinetjimenez-web/demos/laboratorio-radiologico/web')
WA_NUM = '59894056919'
def wa(msg): return f'https://wa.me/{WA_NUM}?text=' + urllib.parse.quote(msg)
WA_GEN = wa('Hola Nexora, quiero consultar por un estudio.')
WA_OD = wa('Hola Nexora, soy odontólogo y quiero enviarles un paciente.')
DIR = 'Av. Rivera 3784, Montevideo · dentro de CIEL Clínicas'
MAPS = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote('Avenida Rivera 3784, Montevideo, Uruguay')
BASE = os.environ.get('NX_BASE', 'https://yinetjimenez.com/demos/laboratorio-radiologico/web/')  # producción: https://nexoraimagen.com/
INDEXAR = os.environ.get('NX_INDEXAR') == '1'  # solo en nexoraimagen.com
GTM_ID = os.environ.get('NX_GTM', '')  # producción: GTM-5K4HHWGW (cuenta nexoraimagen@gmail.com)
NOMBRES = {'':'Inicio','estudios/':'Estudios','odontologos/':'Odontólogos','contacto/':'Contacto','privacidad/':'Aviso de privacidad','gracias/':'Gracias'}
REDES = {'instagram': os.environ.get('NX_IG','https://www.instagram.com/nexoraimagen/'), 'facebook': os.environ.get('NX_FB','https://www.facebook.com/profile.php?id=61596788625020')}  # URLs de las redes de Nexora
MAPF = None
MAP_EMBED = 'https://maps.google.com/maps?q=' + urllib.parse.quote('Avenida Rivera 3784, Montevideo, Uruguay') + '&z=16&output=embed'

MAPF = f'<div class="nx-map" data-src="{MAP_EMBED}"><button type="button" class="nx-mapb"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg><b>Av. Rivera 3784</b><span>Ver mapa</span></button></div>'

def wzform(fid, inline=False, cal_on=None):
    cal_on = (not inline) if cal_on is None else cal_on
    est = ''.join(f'<option>{t}</option>' for t, _ in ESTUDIOS)
    cerrar = '' if inline else '<button type="button" class="nx-x" aria-label="Cerrar">×</button>'
    cal = '' if not cal_on else '''<div class="wz-cal" data-pac><span class="wz-l">Elegí día y hora</span><div class="wz-days" role="radiogroup" aria-label="Día"></div><div class="wz-slots" role="radiogroup" aria-label="Hora"></div></div>'''
    tit = 'Agendá tu estudio' if cal_on else 'Te pasamos el precio'
    sub = 'Te confirmamos por WhatsApp' if cal_on else 'Respondemos por WhatsApp'
    btn = 'Solicitar turno' if cal_on else 'Quiero mi precio'
    return f'''<form class="nx-wz" id="{fid}" data-modo="pac"{' data-cal="1"' if cal_on else ''}>{cerrar}
<div class="wz-hd"><span class="wz-av"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg></span><span><b data-pac>{tit}</b><b data-od hidden>Envianos a tu paciente</b><small><i></i>{sub}</small></span></div>
<label class="wz-f"><span>¿Qué estudio necesitás?</span><select name="es"><option data-pac>No estoy seguro</option><option data-od hidden value="" disabled>Elegí el estudio</option>{est}</select></label>
{cal}<input type="hidden" name="dia"><input type="hidden" name="hora">
<label data-od hidden>Nombre del paciente<input name="pa" autocomplete="off"></label>
<label class="wz-f"><span data-pac>¿Cómo te llamás?</span><span data-od hidden>Tu nombre y consultorio</span><input name="no" autocomplete="name" placeholder="Tu nombre"></label>
<button class="nx-btn wz-go" type="submit"><span data-pac>{btn}</span><span data-od hidden>Enviar paciente</span></button><small class="wz-ok">🔒 Solo usamos tus datos para responderte.</small>
</form>'''

CSS = r"""
@font-face{font-family:Jakarta;font-weight:400;font-display:optional;src:url(%(r)sfuentes/j400.woff2) format('woff2')}
@font-face{font-family:Jakarta;font-weight:600;font-display:optional;src:url(%(r)sfuentes/j600.woff2) format('woff2')}
@font-face{font-family:Jakarta;font-weight:800;font-display:optional;src:url(%(r)sfuentes/j800.woff2) format('woff2')}
:root{--nv:#12284A;--az:#2457D6;--ce:#EBF3FC;--tx:#16263d;--su:#4a5b72;--bl:#fff;--ac:#5FE0C8}
*{box-sizing:border-box}
html,body{margin:0;overflow-x:clip}
body{font-family:Jakarta,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--tx);background:var(--bl);font-size:17px;line-height:1.6}
a{color:inherit}
h1,h2,h3{line-height:1.15;margin:0;text-wrap:balance}
p{margin:0;text-wrap:pretty}
.nx-w{max-width:1120px;margin:0 auto;padding:0 20px}
.nx-sec{padding:64px 0;content-visibility:auto;contain-intrinsic-size:auto 800px}
.nx-sec.cl{background:var(--ce)}
.nx-sec.os{background:var(--nv);color:#fff}
.nx-k{font-size:13px;font-weight:600;color:var(--az);margin-bottom:10px;display:block}
.os .nx-k,.nx-hero .nx-k{color:var(--ac)}
.nx-h2{font-size:clamp(26px,5vw,38px);font-weight:800;letter-spacing:-.02em;margin-bottom:14px}
.nx-sub{color:var(--su);max-width:640px}
.os .nx-sub{color:#cfe0f5}
.nx-btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:14px 22px;border-radius:999px;font-weight:600;font-size:16px;text-decoration:none;line-height:1.2;border:0;cursor:pointer}
.nx-btn.p{background:var(--az);color:#fff}
.nx-btn.b{background:#fff;color:var(--nv)}
.nx-btn.g{background:transparent;color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.55)}
.nx-btn svg{width:20px;height:20px;flex:none}
/* cabecera */
.nx-hd{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.96);backdrop-filter:blur(8px);box-shadow:0 2px 14px rgba(11,46,89,.07)}
.nx-hd .nx-w{display:flex;align-items:center;gap:14px;height:66px}
.nx-logo{display:flex;align-items:center;gap:8px;text-decoration:none;color:#1E2B47;white-space:nowrap}
.nx-logo img{width:44px;height:44px;display:block}
.nx-logo span{font-weight:600;font-size:21px;letter-spacing:.14em;line-height:1;display:grid}
.nx-logo small{font-size:11px;letter-spacing:.32em;color:var(--az);font-weight:600;margin-top:3px}
.nx-mn{display:flex;gap:4px;margin-left:auto}
.nx-mn a{text-decoration:none;padding:8px 12px;border-radius:999px;font-size:15px;color:var(--su)}
.nx-mn a.on{background:var(--ce);color:var(--nv);font-weight:600}
.nx-hd .nx-btn{padding:10px 16px;font-size:15px}
.nx-tg{display:none;margin-left:auto;background:var(--ce);border:0;border-radius:10px;width:42px;height:42px;cursor:pointer}
@media(max-width:860px){
 .nx-mn{display:none;position:absolute;top:66px;left:0;right:0;background:#fff;flex-direction:column;padding:10px 20px 18px;box-shadow:0 12px 20px rgba(11,46,89,.08)}
 .nx-mn.ab{display:flex}
 .nx-tg{display:grid;place-items:center}
 .nx-hd .nx-btn .tx{display:none}
 .nx-hd .nx-btn{padding:10px 12px}
}
/* portada */
.nx-hero{background:var(--nv);color:#fff;padding:48px 0 60px}
.nx-hero .nx-w{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}
.nx-hero h1{font-size:clamp(34px,7vw,56px);font-weight:800;letter-spacing:-.03em;margin:4px 0 16px}
.nx-hero h1 em{font-style:normal;color:var(--ac)}
.nx-hero p.ld{font-size:19px;color:#d6e4f5;max-width:540px}
.nx-ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.nx-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}
.nx-chips span{background:rgba(255,255,255,.1);border-radius:999px;padding:6px 13px;font-size:14px;color:#e6eef9}
.nx-hf{width:100%;height:auto;display:block;border-radius:22px;box-shadow:0 30px 60px rgba(0,0,0,.25)}
.nx-tl{color:#fff;font-weight:600;text-decoration:none;align-self:center;padding:10px 6px}
.nx-eq{margin:0;background:#fff;border-radius:22px;padding:18px 18px 12px;box-shadow:0 30px 60px rgba(0,0,0,.25)}
.nx-eq img{width:100%;height:auto;display:block}
.nx-eq figcaption{font-size:13px;color:var(--su);text-align:center;margin-top:6px}
.nx-pano{background:#06203f;border-radius:22px;padding:22px;box-shadow:0 30px 60px rgba(0,0,0,.25)}
.nx-pano svg{width:100%;height:auto;display:block}
.nx-pano .lb{display:flex;justify-content:space-between;font-size:13px;color:#9fc1e6;margin-top:12px}
@media(max-width:860px){.nx-hero .nx-w{grid-template-columns:1fr}.nx-hero{padding:34px 0 48px}}
/* tarjetas */
.nx-g3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:30px}
.nx-g2{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin-top:30px}
.nx-cd{background:#fff;border-radius:18px;padding:24px}
.cl .nx-cd{background:#fff}
.nx-sec:not(.cl):not(.os) .nx-cd{background:var(--ce)}
.os .nx-cd{background:rgba(255,255,255,.07)}
.nx-cd h3{font-size:19px;font-weight:800;margin:12px 0 6px}
.nx-cd p{color:var(--su);font-size:16px}
.os .nx-cd p{color:#cfe0f5}
.nx-ic{width:46px;height:46px;border-radius:14px;background:var(--az);display:grid;place-items:center}
.nx-ic svg{width:24px;height:24px;stroke:#fff;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
@media(max-width:860px){.nx-g3,.nx-g2{grid-template-columns:1fr}}
/* estudios */
.nx-es{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:30px}
.nx-es div{background:#fff;border-radius:16px;padding:18px 20px}
.nx-es b{display:block;font-size:17px;color:var(--nv)}
.nx-es span{font-size:15px;color:var(--su);display:block;margin-top:4px}
@media(max-width:860px){.nx-es{grid-template-columns:1fr 1fr}}
@media(max-width:520px){.nx-es{grid-template-columns:1fr}}
/* pasos */
.nx-ps{counter-reset:p;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:30px;padding:0;list-style:none}
.nx-ps li{background:var(--ce);border-radius:18px;padding:24px;counter-increment:p}
.os .nx-ps li{background:rgba(255,255,255,.07)}
.nx-ps li:before{content:counter(p);display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--az);color:#fff;font-weight:800;margin-bottom:12px}
.nx-ps b{display:block;font-size:18px;margin-bottom:4px}
.nx-ps span{color:var(--su);font-size:16px}
.os .nx-ps span{color:#cfe0f5}
@media(max-width:860px){.nx-ps{grid-template-columns:1fr}}
/* banda */
.nx-bd{display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}
.nx-bd h2{font-size:clamp(24px,4.5vw,34px);font-weight:800;max-width:620px}
/* ubicación */
.nx-ub{display:grid;grid-template-columns:1fr 1.2fr;gap:24px;margin-top:30px;align-items:start}
.nx-dt{display:grid;gap:14px}
.nx-dt div{background:#fff;border-radius:16px;padding:16px 20px}
.nx-dt small{display:block;font-size:13px;color:var(--su);font-weight:600}
.nx-dt b{font-size:17px}
.nx-map{border-radius:18px;overflow:hidden;background:#dfe8f3;min-height:340px}
.nx-map iframe{border:0;width:100%;height:100%;min-height:340px;display:block}
@media(max-width:860px){.nx-ub{grid-template-columns:1fr}}
/* listas e indicaciones */
.nx-li{list-style:none;padding:0;margin:26px 0 0;display:grid;gap:12px}
.nx-li li{background:#fff;border-radius:16px;padding:16px 20px 16px 56px;position:relative}
.nx-sec:not(.cl) .nx-li li{background:var(--ce)}
.nx-li li:before{content:"";position:absolute;left:20px;top:19px;width:22px;height:22px;border-radius:50%;background:var(--az) url("data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%%3E%%3Cpath d='M5 12l5 5L20 7'/%%3E%%3C/svg%%3E") center/14px no-repeat}
/* preguntas */
.nx-fq{margin-top:26px;display:grid;gap:10px}
.nx-fq details{background:#fff;border-radius:16px;padding:0 20px}
.nx-sec:not(.cl) .nx-fq details{background:var(--ce)}
.nx-fq summary{cursor:pointer;font-weight:600;padding:18px 28px 18px 0;list-style:none;position:relative;font-size:17px}
.nx-fq summary::-webkit-details-marker{display:none}
.nx-fq summary:after{content:"+";position:absolute;right:0;top:14px;font-size:24px;color:var(--az);font-weight:400}
.nx-fq details[open] summary:after{content:"–"}
.nx-fq details p{padding:0 0 18px;color:var(--su)}
/* portada de página interna */
.nx-ph{background:var(--nv);color:#fff;padding:46px 0 52px}
.nx-ph h1{font-size:clamp(32px,6vw,48px);font-weight:800;letter-spacing:-.02em;margin:4px 0 14px}
.nx-ph p{font-size:19px;color:#d6e4f5;max-width:640px}
/* formulario */
.nx-fm{display:grid;gap:14px;background:#fff;border-radius:18px;padding:24px}
.nx-fm label{display:grid;gap:6px;font-weight:600;font-size:15px}
.nx-fm input,.nx-fm select,.nx-fm textarea{font:inherit;font-weight:400;padding:12px 14px;border-radius:12px;border:1.5px solid #c9d7e8;background:#f7faff}
/* pie */
.nx-ft{background:#06203f;color:#b9cde6;padding:38px 0 30px;font-size:15px}
.nx-ft .nx-w{display:grid;gap:10px}
.nx-ft b{color:#fff;font-size:18px}
.nx-ft .lg{font-size:13px;color:#8fa9c9;display:flex;flex-wrap:wrap;gap:4px 16px;margin-top:8px}
.nx-ft .lg a{color:#b9cde6}
.nx-ft .nw{white-space:nowrap}
.nx-an{scroll-margin-top:90px}


/* contacto con mapa */
.cm-s{content-visibility:auto;contain-intrinsic-size:auto 640px}
.cm-g{display:grid;grid-template-columns:1.7fr 1fr;min-height:560px}
.cm-m{position:relative;background:#dfe8f3}
.cm-m .nx-map{position:absolute;inset:0;border-radius:0;min-height:0}
.cm-m .nx-map iframe,.cm-m .nx-mapb{min-height:100%;height:100%;filter:grayscale(.35)}
.cm-c{position:absolute;left:5%;top:50%;transform:translateY(-50%);display:grid;grid-template-columns:1.15fr 1fr;max-width:720px;box-shadow:0 30px 60px rgba(18,40,74,.28);border-radius:24px;overflow:hidden;z-index:2}
.cm-t{background:#fff;padding:34px 30px;display:grid;gap:14px;align-content:center}
.cm-t h2{font-size:30px;font-weight:800;letter-spacing:-.02em;color:var(--nv);line-height:1.1}
.cm-t>p{color:var(--su);font-size:16px}
.cm-ab{justify-self:start;display:inline-flex;align-items:center;gap:8px;background:#e9f9ef;color:#15803d;border-radius:999px;padding:7px 14px;font-size:14px}
.cm-ab .dot{width:9px;height:9px;border-radius:50%;background:#22c55e;box-shadow:0 0 0 0 rgba(34,197,94,.6);animation:cmp 1.8s infinite}
.cm-ab.ce{background:#fff3e6;color:#b45309}.cm-ab.ce .dot{background:#f59e0b;animation:none}
@keyframes cmp{70%{box-shadow:0 0 0 9px rgba(34,197,94,0)}100%{box-shadow:0 0 0 0 rgba(34,197,94,0)}}
.cm-bt{display:flex;gap:10px;flex-wrap:wrap}.cm-bt .nx-btn{padding:12px 20px}
.cm-ll{background:var(--ce);color:var(--nv)}
.cm-d{list-style:none;margin:0;background:linear-gradient(160deg,var(--az),var(--nv));padding:28px 24px;display:grid;gap:16px;align-content:center;color:#fff}
.cm-d li{display:flex;gap:12px;align-items:center}
.cm-d i{width:42px;height:42px;flex:none;border-radius:12px;background:rgba(255,255,255,.14);display:grid;place-items:center}
.cm-d svg{width:22px;height:22px;fill:none;stroke:var(--ac);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.cm-d span{display:grid;font-size:13px;color:#cfe0f5;line-height:1.35}.cm-d b{font-size:16px;color:#fff}.cm-d a{color:#fff;text-decoration:none}
.cm-f{background:radial-gradient(circle at 20% 0%,#2457d6 0,var(--nv) 60%);padding:48px 36px;display:grid;align-content:center;gap:18px}
.cm-f h2{color:#fff;font-size:30px;font-weight:800;text-align:center;letter-spacing:-.02em}.cm-fs{color:#cfe0f5;text-align:center;margin-top:-8px}
.cm-f .nx-wz{padding:22px}
@media(max-width:860px){
 .cm-g{grid-template-columns:1fr;min-height:0}
 .cm-m{min-height:0;display:grid}
 .cm-m .nx-map{position:relative;inset:auto;height:260px;order:2}
 .cm-c{position:static;transform:none;grid-template-columns:1fr;max-width:none;border-radius:0;box-shadow:none;order:1}
 .cm-t{padding:40px 20px 18px}.cm-t h2{font-size:26px}
 .cm-d{padding:26px 20px}
 .cm-f{padding:40px 20px}.cm-f h2{font-size:26px}
}

/* odontologos portada */
.od-h{position:relative;min-height:min(88vh,760px);display:flex;align-items:flex-end;background:#0b1424;overflow:hidden}
.od-i{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 25%}
.od-h:after{content:"";position:absolute;left:0;right:0;bottom:0;height:58%;background:linear-gradient(180deg,rgba(8,16,30,0),rgba(8,16,30,.55) 45%,rgba(8,16,30,.9))}
.od-t{position:relative;z-index:2;width:100%;padding-bottom:54px}
.od-k{color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.5);font-size:clamp(20px,2.6vw,30px);font-weight:400;line-height:1.3;margin-bottom:6px}
.od-t h1{color:#fff;font-size:clamp(32px,4.6vw,54px);font-weight:800;letter-spacing:-.02em;margin-bottom:24px;max-width:640px}
.od-b1{background:var(--ac);color:var(--nv)}.od-b2{background:#fff;color:var(--nv)}
@media(max-width:860px){
 .od-h{display:block;min-height:0}
 .od-i{position:static;height:auto;aspect-ratio:1100/734}
 .od-h:after{display:none}
 .od-t{padding:28px 20px 40px}
}

/* gracias */
.gr-s{background:var(--ce);padding:56px 0 70px}
.gr-g{display:grid;grid-template-columns:420px 1fr;gap:48px;align-items:center}
.gr-i{width:100%;height:auto;border-radius:26px;display:block;box-shadow:0 26px 50px rgba(18,40,74,.16)}
.gr-b{display:grid;gap:14px;justify-items:start}
.gr-k{font-size:14px;font-weight:600;color:var(--az)}
.gr-st{display:flex;align-items:center;gap:10px;font-weight:700;color:#15803d}
.gr-st span{width:30px;height:30px;border-radius:50%;background:#22c55e;color:#fff;display:grid;place-items:center}
.gr-b h1{font-size:clamp(40px,6vw,64px);font-weight:800;color:var(--nv);letter-spacing:-.03em}
.gr-b>p{color:var(--su)}
.gr-p{list-style:none;padding:0;margin:6px 0;display:grid;gap:10px}
.gr-p li{display:flex;align-items:center;gap:12px;background:#fff;border-radius:14px;padding:12px 16px;font-weight:600;color:var(--nv)}
.gr-p i{font-style:normal;width:30px;height:30px;flex:none;border-radius:50%;background:var(--az);color:#fff;display:grid;place-items:center;font-size:15px}
.gr-m{background:#fff;color:var(--nv)}
.gr-v{color:var(--nv);font-weight:600;text-decoration:none;margin-top:4px}
@media(max-width:860px){.gr-s{padding:28px 0 50px}.gr-g{grid-template-columns:1fr;gap:26px}.gr-i{max-width:300px;justify-self:center}}
/* preparacion */
.pr-w{display:grid;grid-template-columns:1fr 1.4fr;gap:40px;align-items:center}.pr-i{width:100%;height:auto;border-radius:24px;display:block}
.pr-g{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin-top:22px}
.pr-g>div{background:var(--ce);border-radius:18px;padding:20px;display:grid;gap:4px}
.pr-g i{font-style:normal;font-size:28px}.pr-g b{font-size:17px;color:var(--nv)}.pr-g span{font-size:15px;color:var(--su)}
@media(max-width:860px){.pr-w{grid-template-columns:1fr;gap:22px}.pr-g{grid-template-columns:1fr 1fr;gap:10px}.pr-g>div{padding:16px}}

/* formulario lindo */
.nx-wz:not(.nx-ped){gap:16px;padding:26px;border-radius:24px;box-shadow:0 24px 50px rgba(8,20,45,.25)}
.wz-hd{display:flex;align-items:center;gap:12px;padding-bottom:16px;margin-bottom:2px;background:linear-gradient(90deg,transparent,transparent)}
.wz-av{width:48px;height:48px;border-radius:50%;background:var(--ce);color:var(--az);display:grid;place-items:center;flex:none}
.wz-av svg{width:26px;height:26px}
.wz-hd>span:last-child{display:grid}.wz-hd b{font-size:20px;color:var(--nv);line-height:1.2}
.wz-hd small{display:flex;align-items:center;gap:6px;color:#15803d;font-size:13px;font-weight:600}
.wz-hd small i{width:8px;height:8px;border-radius:50%;background:#22c55e;animation:cmp 1.8s infinite}
.wz-f{display:grid;gap:8px}.wz-f>span{font-size:14px;font-weight:700;color:var(--nv)}
.nx-wz:not(.nx-ped) select,.nx-wz:not(.nx-ped) input:not([type=radio]){border:2px solid #e3ebf6;background:#f5f8fd;border-radius:14px;padding:14px 16px;font-size:16px;transition:border-color .2s,background .2s,box-shadow .2s;appearance:none;-webkit-appearance:none}
.nx-wz:not(.nx-ped) select{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='%232457D6' stroke-width='3' stroke-linecap='round'%3E%3Cpath d='M6 9l6 6 6-6'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 16px center;padding-right:44px}
.nx-wz:not(.nx-ped) select:focus,.nx-wz:not(.nx-ped) input:focus{outline:0;border-color:var(--az);background-color:#fff;box-shadow:0 0 0 4px rgba(36,87,214,.12)}
.wz-go{background:linear-gradient(135deg,var(--az),var(--nv));color:#fff;font-size:17px;padding:16px 22px;box-shadow:0 12px 26px rgba(36,87,214,.3);transition:transform .15s,box-shadow .15s}
.wz-go:hover{transform:translateY(-2px);box-shadow:0 16px 32px rgba(36,87,214,.4)}
.wz-ok{text-align:center;color:var(--su);font-size:13px}

/* odontologos animado */
.od-i{animation:odkb 18s ease-out both}
@keyframes odkb{from{transform:scale(1.14)}to{transform:scale(1)}}
.od-t>*{opacity:0;transform:translateY(24px);animation:odup .8s cubic-bezier(.2,.7,.2,1) forwards}
.od-t>*:nth-child(1){animation-delay:.2s}.od-t>*:nth-child(2){animation-delay:.4s}.od-t>*:nth-child(3){animation-delay:.65s}
@keyframes odup{to{opacity:1;transform:none}}
.od-b1{position:relative;overflow:hidden}.od-b1:after{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.35),transparent);transform:skewX(-20deg);animation:odsh 3.2s 1.6s infinite}
@keyframes odsh{0%{left:-60%}35%,100%{left:130%}}
.rv{opacity:0;transform:translateY(34px);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1)}
.rv.vi{opacity:1;transform:none}
.nx-g2>.rv:nth-child(2),.od-ps>.rv:nth-child(2){transition-delay:.12s}.nx-g2>.rv:nth-child(3),.od-ps>.rv:nth-child(3){transition-delay:.24s}.nx-g2>.rv:nth-child(4){transition-delay:.36s}
.nx-cd.rv.vi:hover{transform:translateY(-6px);box-shadow:0 20px 40px rgba(18,40,74,.14)}
.od-scan{position:relative;overflow:hidden}
.od-scan:after{content:"";position:absolute;left:0;right:0;top:-30%;height:30%;background:linear-gradient(180deg,transparent,rgba(95,224,200,.35),transparent);animation:odsc 3.5s linear infinite;pointer-events:none}
@keyframes odsc{to{top:110%}}
@media(prefers-reduced-motion:reduce){.od-i,.od-t>*,.od-b1:after,.od-scan:after{animation:none!important;opacity:1;transform:none}.rv{opacity:1;transform:none;transition:none}}
/* hazte socio */
.so-s{background:linear-gradient(135deg,#eef5fd,#fff)}
.so-g{display:grid;grid-template-columns:1.1fr 1fr;gap:44px;align-items:center}
.so-l{list-style:none;padding:0;margin:18px 0 0;display:grid;gap:10px}
.so-l li{display:flex;gap:10px;align-items:center;font-weight:600;color:var(--nv)}
.so-l li:before{content:"✓";width:26px;height:26px;border-radius:50%;background:var(--ac);color:var(--nv);display:grid;place-items:center;font-size:14px;flex:none}
.so-f.nx-wz{gap:16px;padding:26px;border-radius:24px;box-shadow:0 24px 50px rgba(8,20,45,.18)}
.so-f input{border:2px solid #e3ebf6!important;background:#f5f8fd!important;border-radius:14px!important;padding:14px 16px!important;font-size:16px}
@media(max-width:860px){.so-g{grid-template-columns:1fr;gap:24px}}
.pr-n{margin-top:14px;font-size:15px;color:var(--su)}
/* inicio simple v2 */
.h2-hero{background:linear-gradient(180deg,#eef5fd 0%,#fff 100%);padding:48px 0 30px}
.h2-g{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}
.h2-ab{margin-bottom:14px}
.h2-k{display:block;font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--az)}
.h2-hero h1{font-size:clamp(40px,6.4vw,72px);font-weight:800;line-height:1;letter-spacing:-.035em;color:var(--nv);margin:14px 0 16px}
.h2-hero h1 em{font-style:normal;color:var(--az)}
.h2-t>p{font-size:20px;color:var(--su)}
.h2-cta{font-size:17px;padding:16px 26px;box-shadow:0 14px 30px rgba(36,87,214,.3)}
.h2-od{display:inline-block;margin-top:18px;color:var(--nv);font-weight:600;text-decoration:none;border-bottom:2px solid var(--ac)}
.h2-f{margin:0;position:relative}
.h2-f img{width:100%;height:auto;display:block;border-radius:28px;box-shadow:0 30px 60px rgba(18,40,74,.18)}
.h2-chip{position:absolute;left:-18px;bottom:36px;background:#fff;border-radius:999px;padding:12px 18px;font-weight:700;color:var(--nv);box-shadow:0 14px 30px rgba(18,40,74,.18);display:flex;align-items:center;gap:10px}
.h2-chip .dot{width:10px;height:10px;border-radius:50%;background:#22c55e;box-shadow:0 0 0 4px rgba(34,197,94,.2)}
.h2-bar{background:#fff;padding:4px 0 18px}
.h2-bar .nx-w{display:flex;flex-wrap:wrap;gap:8px 22px;align-items:center}
.h2-bar .nx-w>*{display:flex;align-items:center;gap:7px;text-decoration:none;color:var(--tx)}
.h2-bar svg{width:17px;height:17px;flex:none;fill:none;stroke:var(--az);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.h2-bar span{display:flex;gap:5px;font-size:13px;color:var(--su);white-space:nowrap}.h2-bar b{font-size:13px;color:var(--nv)}
.h2-hd{display:flex;align-items:baseline;justify-content:space-between;gap:16px}
.h2-more{color:var(--az);font-weight:700;text-decoration:none;white-space:nowrap}
.h2-mq{overflow:hidden;margin-top:22px;-webkit-mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.h2-rail{display:flex;gap:14px;width:max-content;animation:h2mq 40s linear infinite}
.h2-mq:hover .h2-rail{animation-play-state:paused}
.h2-card{flex:0 0 200px}
@keyframes h2mq{to{transform:translateX(calc(-50% - 7px))}}
@media(prefers-reduced-motion:reduce){.h2-rail{animation:none}}
.h2-card{display:block;background:#05080d;border-radius:18px;overflow:hidden;text-decoration:none;color:#fff;transition:transform .25s}
.h2-card:hover{transform:translateY(-4px)}
.h2-card img{width:100%!important;height:190px!important;max-height:none!important;object-fit:cover;object-position:center 30%;display:block;opacity:.92}
.h2-card b{display:block;padding:12px 14px;font-size:15px}
.sp-w{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}.sp-i{width:100%;height:auto;border-radius:24px;display:block;box-shadow:0 24px 50px rgba(18,40,74,.15)}
.h2-steps{list-style:none;padding:0;margin:24px 0 26px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;max-width:860px}
.h2-steps li{text-align:center;display:grid;justify-items:center;gap:4px}
.h2-steps i{font-style:normal;width:64px;height:64px;border-radius:50%;background:var(--az);color:#fff;font-weight:800;font-size:26px;display:grid;place-items:center;margin-bottom:8px;box-shadow:0 12px 26px rgba(36,87,214,.3)}
.h2-steps b{font-size:20px;color:var(--nv)}.h2-steps span{color:var(--su)}
@media(max-width:860px){
 .h2-hero{padding:26px 0 18px}.h2-g{grid-template-columns:1fr;gap:26px}
 .h2-chip{left:12px;bottom:14px}
 .h2-bar .nx-w{gap:8px 16px}
 .h2-rail{gap:10px;animation-duration:30s}.h2-card{flex-basis:150px}
 .h2-card img{height:130px!important}

 .sp-w{grid-template-columns:1fr;gap:24px}
 .h2-steps{grid-template-columns:repeat(3,1fr);gap:8px}.h2-steps i{width:52px;height:52px;font-size:22px}.h2-steps b{font-size:17px}.h2-steps span{font-size:14px}
}

/* portada de foto a todo lo ancho */
.nx-hv{position:relative;min-height:640px;display:flex;align-items:center;background:#0d2342;color:#fff;overflow:hidden;isolation:isolate}
.nx-hvbg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:62% 35%;z-index:-2}
.nx-hv:before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(9,27,54,.96) 0%,rgba(9,27,54,.88) 30%,rgba(9,27,54,.35) 50%,rgba(9,27,54,0) 62%)}
.nx-hvc{width:100%;padding-top:60px;padding-bottom:70px}
.nx-hvc>*{max-width:560px}
.nx-hvk{display:inline-block;font-size:13px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--ac)}
.nx-hv h1{font-size:clamp(34px,5.2vw,58px);font-weight:800;line-height:1.04;letter-spacing:.01em;text-transform:uppercase;margin:14px 0 16px}
.nx-hv p.ld{font-size:18px;color:#d3e2f4}
.nx-hvx{position:absolute;right:max(20px,calc((100vw - 1120px)/2));bottom:28px;display:flex;align-items:center;gap:12px;background:rgba(9,27,54,.82);backdrop-filter:blur(8px);border:1px solid rgba(124,196,255,.25);border-radius:18px;padding:10px 16px 10px 10px}
.nx-hvx img{width:150px;height:auto;border-radius:10px;display:block}
.nx-hvx span{display:grid;font-size:13px;color:#b9cde6}.nx-hvx b{color:#fff;font-size:15px}
.nx-hvb{background:#0d2342;color:#fff;padding:22px 0}
.nx-hvb .nx-w{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.nx-hvb div div{display:grid}
.nx-hvb b{font-size:22px;font-weight:800}.nx-hvb span{font-size:13px;color:#9fb8d6}
@media(max-width:860px){
 .nx-hv{display:block;min-height:0;padding-top:min(54vw,400px)}
 .nx-hvbg{height:min(54vw,400px);object-position:60% 30%}
 .nx-hv:before{background:linear-gradient(180deg,rgba(9,27,54,0) 0,rgba(9,27,54,0) min(40vw,300px),#0d2342 min(54vw,400px))}
 .nx-hvc{padding-top:22px;padding-bottom:30px}
 .nx-hvx{position:static;margin:0 20px 26px}
 .nx-hvb .nx-w{grid-template-columns:1fr 1fr}
}

/* portada impactante */
.nx-hx{position:relative;background:#071a33;color:#fff;overflow:hidden;padding:70px 0 84px;isolation:isolate}
.nx-hxbg{position:absolute;inset:0;z-index:-1}
.nx-hxbg img{position:absolute;right:-6%;top:50%;transform:translateY(-50%);width:86%;max-width:1500px;height:auto;opacity:.5;mix-blend-mode:screen;filter:sepia(1) hue-rotate(160deg) saturate(2.2) brightness(.95);-webkit-mask-image:radial-gradient(ellipse 70% 75% at 60% 50%,#000 35%,transparent 75%);mask-image:radial-gradient(ellipse 70% 75% at 60% 50%,#000 35%,transparent 75%)}
.nx-hxbg:after{content:"";position:absolute;inset:0;background:radial-gradient(circle at 12% 20%,rgba(95,224,200,.18),transparent 40%),linear-gradient(90deg,#071a33 0%,rgba(7,26,51,.85) 38%,rgba(7,26,51,.2) 70%,rgba(7,26,51,.6) 100%)}
.nx-scan{position:absolute;top:8%;bottom:8%;width:3px;left:30%;background:linear-gradient(#5FE0C8,#7CC4FF);box-shadow:0 0 18px 6px rgba(95,224,200,.55),0 0 60px 20px rgba(95,224,200,.18);border-radius:3px;animation:nxscan 6s cubic-bezier(.45,0,.55,1) infinite alternate}
@keyframes nxscan{from{left:34%}to{left:96%}}
@media(prefers-reduced-motion:reduce){.nx-scan{animation:none;left:70%}}
@media(max-width:860px){.nx-scan{display:none}}
.nx-hxg{display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:center}
.nx-pill{display:inline-flex;align-items:center;gap:8px;background:rgba(255,255,255,.08);border:1px solid rgba(124,196,255,.25);padding:7px 14px;border-radius:999px;font-size:13px;font-weight:600;color:#cfe8ff}
.nx-pill i{width:8px;height:8px;border-radius:50%;background:#5FE0C8;box-shadow:0 0 10px #5FE0C8}
.nx-hx h1{font-size:clamp(38px,6.6vw,66px);font-weight:800;letter-spacing:-.035em;line-height:1.02;margin:18px 0 18px}
.nx-hx h1 em{font-style:normal;background:linear-gradient(90deg,#5FE0C8,#7CC4FF 60%,#a9d4ff);-webkit-background-clip:text;background-clip:text;color:transparent}
.nx-hx p.ld{font-size:18px;color:#c9daf0;max-width:520px}
.nx-hxs{list-style:none;padding:0;margin:30px 0 0;display:flex;gap:28px;flex-wrap:wrap}
.nx-hxs li{display:grid}
.nx-hxs b{font-size:22px;font-weight:800;color:#fff}
.nx-hxs span{font-size:13px;color:#9fb8d6}
.nx-loc{display:inline-flex;align-items:center;gap:12px;margin-top:26px;padding:12px 18px 12px 14px;border-radius:16px;background:rgba(255,255,255,.08);border:1px solid rgba(124,196,255,.25);color:#fff;text-decoration:none}
.nx-loc svg{color:#5FE0C8;flex:none}
.nx-loc span{display:grid;font-size:13px;color:#9fb8d6}
.nx-loc b{font-size:16px;color:#fff}
.nx-hxf{position:relative;padding:10px 20px 40px 0}
.nx-hxp{width:100%;height:auto;display:block;border-radius:26px;box-shadow:0 40px 80px rgba(0,0,0,.45),0 0 0 1px rgba(124,196,255,.18);transform:perspective(1200px) rotateY(-6deg);transform-origin:left center}
.nx-hxc{position:absolute;display:flex;align-items:center;gap:10px;background:rgba(255,255,255,.96);color:var(--nv);font-weight:700;font-size:14px;border-radius:16px;padding:10px 14px;box-shadow:0 18px 40px rgba(0,0,0,.3)}
.nx-hxc.c1{top:-6px;left:-26px}
.nx-hxc .dot{width:10px;height:10px;border-radius:50%;background:#22c55e;box-shadow:0 0 0 4px rgba(34,197,94,.2)}
.nx-hxc.c2{bottom:0;right:-10px;flex-direction:column;align-items:flex-start;gap:6px;padding:8px 8px 10px;font-size:12px;background:#0b1c33;color:#cfe8ff}
.nx-hxc.c2 img{width:170px;height:auto;border-radius:10px;display:block}
@media(max-width:860px){.nx-hx{padding:40px 0 56px}.nx-hxg{grid-template-columns:1fr;gap:34px}.nx-hxbg img{width:160%;right:-60%;top:24%;opacity:.35}.nx-hxp{transform:none}.nx-hxc.c1{left:8px;top:-14px}.nx-hxc.c2{right:6px;bottom:4px}.nx-hxc.c2 img{width:120px}.nx-hxf{padding:0 0 30px}.nx-hxs{gap:20px}}
"""+EST.CSS+r"""

/* formulario que lleva a WhatsApp */
.nx-dlg{border:0;padding:0;border-radius:22px;max-width:460px;width:calc(100% - 24px);box-shadow:0 30px 80px rgba(0,0,0,.3)}
.nx-dlg::backdrop{background:rgba(10,25,50,.55)}
@media(max-width:600px){.nx-dlg{margin:auto auto 0;border-radius:22px 22px 0 0;width:100%;max-width:100%}}
.nx-wz{display:grid;gap:14px;padding:24px;position:relative;background:#fff;border-radius:18px}
.nx-wt{font-weight:800;font-size:20px;line-height:1.25;padding-right:30px;color:var(--nv)}
.nx-wz label{display:grid;gap:6px;font-weight:600;font-size:15px}
.nx-wz select,.nx-wz input:not([type=radio]){font:inherit;font-weight:400;padding:12px 14px;border-radius:12px;border:1.5px solid #c9d7e8;background:#f7faff;width:100%}
.nx-wz fieldset{border:0;padding:0;margin:0}
.nx-wz legend{font-weight:600;font-size:15px;margin-bottom:8px;padding:0}
.nx-chs{display:flex;flex-wrap:wrap;gap:8px}
.nx-ch{display:inline-flex!important;cursor:pointer}
.nx-ch input{position:absolute;opacity:0;pointer-events:none}
.nx-ch span{padding:9px 14px;border-radius:999px;background:var(--ce);font-weight:600;font-size:14px;color:var(--nv)}
.nx-ch input:checked+span{background:var(--az);color:#fff}
.nx-ch input:focus-visible+span{outline:2px solid var(--az);outline-offset:2px}
.nx-wn{font-size:13px;color:var(--su);text-align:center}
.nx-x{position:absolute;top:12px;right:12px;width:36px;height:36px;border-radius:50%;border:0;background:var(--ce);font-size:22px;line-height:1;cursor:pointer;color:var(--nv)}
.nx-ped textarea{font:inherit;font-weight:400;padding:12px 14px;border-radius:12px;border:1.5px solid #c9d7e8;background:#f7faff;width:100%}
.nx-ped .nx-ch span{font-weight:500}
.nx-ped{box-shadow:0 10px 30px rgba(18,40,74,.08)}
.nx-mapb{width:100%;height:100%;min-height:340px;border:0;cursor:pointer;display:grid;place-content:center;justify-items:center;gap:6px;background:linear-gradient(135deg,#dbe9f8,#c7ddf3);color:var(--nv);font:inherit}
.nx-mapb b{font-size:18px}.nx-mapb span{font-size:15px;color:var(--az);font-weight:600}
[hidden]{display:none!important}
"""

SUAVE = r'''
/* portada inicio con fotos que pasan */
.hx-h{position:relative;min-height:min(86vh,740px);display:flex;align-items:flex-end;background:#1F3356;overflow:hidden}
.hx-sl{position:absolute;inset:0}
.hx-i{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 30%;opacity:0;animation:hxf 18s infinite}
.hx-i:nth-child(1){opacity:1;animation-name:hxf1;animation-delay:0s}.hx-sl:not(.ok) .hx-i{animation:none}.hx-sl:not(.ok) .hx-i:not(:first-child){opacity:0}.hx-i:nth-child(2){animation-delay:6s}.hx-i:nth-child(3){animation-delay:12s}
@keyframes hxf{0%{opacity:0}5%{opacity:1}33%{opacity:1}38%{opacity:0}100%{opacity:0}}@keyframes hxf1{0%{opacity:1}33%{opacity:1}38%{opacity:0}95%{opacity:0}100%{opacity:1}}
.hx-h:after{content:"";position:absolute;left:0;right:0;bottom:0;height:58%;background:linear-gradient(180deg,rgba(31,51,86,0),rgba(31,51,86,.55) 45%,rgba(31,51,86,.85));z-index:1}.hx-t h1,.hx-p,.hx-k{text-shadow:0 2px 14px rgba(20,35,60,.35)}
.hx-t{position:relative;z-index:2;width:100%;padding-bottom:56px;color:#fff;display:grid;gap:10px;justify-items:start}
.hx-k{font-size:clamp(18px,2.2vw,26px);font-weight:400;text-shadow:0 2px 12px rgba(0,0,0,.35)}
.hx-t h1{font-size:clamp(34px,5vw,60px);font-weight:800;letter-spacing:-.03em;line-height:1.02;max-width:760px}
.hx-t h1 em{font-style:normal;color:#BFD3FF}
.hx-p{font-size:18px;color:#e3ebf7;max-width:560px}
.hx-b{background:#fff;color:var(--nv)}
.hx-t .cm-ab{background:rgba(255,255,255,.92)}
@media(max-width:860px){
 .hx-h{display:block;min-height:0}
 .hx-sl{position:relative;aspect-ratio:4/3}
 .hx-h:after{display:none}
 .hx-t{background:#2B4C82;padding:26px 20px 36px}
}
@media(prefers-reduced-motion:reduce){.hx-i{animation:none}.hx-i:not(:first-child){display:none}}

.od-st{background:#fff;border-bottom:1px solid #EEF2F8}
.od-st .nx-w{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding-top:26px;padding-bottom:26px}
.od-st .nx-w>div{display:flex;align-items:center;gap:14px}.od-st p{display:grid;gap:2px;margin:0}.od-st svg{width:26px;height:26px;flex:none;fill:none;stroke:var(--az);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}.od-st b{font-size:20px;color:var(--nv)}.od-st span{font-size:14px;color:var(--su)}
.oq-s{background:#0f1726}.oq-s .nx-h2{color:#fff}.oq-s .nx-sub{color:#aab6c8}.oq-s .nx-k{color:var(--ac)}
.oq-g{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:16px;margin-top:34px}
.oq-f{margin:0;background:#05080d;border-radius:18px;overflow:hidden}
.oq-f img{width:100%;height:260px;object-fit:cover;display:block;transition:transform .5s}.oq-f:hover img{transform:scale(1.05)}
.oq-f figcaption{color:#dce5f2;font-size:14px;font-weight:600;padding:12px 14px}
@media(max-width:860px){.od-st .nx-w{grid-template-columns:1fr 1fr}.oq-g{grid-template-columns:1fr 1fr;gap:10px}.oq-f img{height:150px}}

.ft-rs{display:flex;gap:12px;margin-top:4px}.ft-rs a{width:40px;height:40px;border-radius:50%;background:#fff;color:var(--az);display:grid;place-items:center;border:1px solid #E3EBF6}

/* calendario */
.wz-l{font-size:14px;font-weight:700;color:var(--nv);display:block;margin-bottom:8px}
.wz-days{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;scrollbar-width:none}
.wz-dy,.wz-sl{font:inherit;border:1.5px solid #E3EBF6;background:#fff;border-radius:12px;cursor:pointer;color:var(--nv)}
.wz-dy{flex:0 0 58px;display:grid;justify-items:center;padding:8px 4px;line-height:1.15}
.wz-dy small{font-size:11px;color:var(--su);text-transform:uppercase;letter-spacing:.04em}.wz-dy b{font-size:19px}
.wz-slots{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:10px;max-height:132px;overflow-y:auto}
.wz-sl{padding:8px 0;font-size:14px;font-weight:600}
.wz-dy.on,.wz-sl.on{background:var(--az);border-color:var(--az);color:#fff}.wz-dy.on small{color:#dfe8fb}
.nx-dlg{max-width:440px;width:calc(100% - 24px);border:0;border-radius:24px;padding:0}
.nx-dlg .nx-wz{max-height:92vh;overflow-y:auto;width:100%;box-sizing:border-box}.nx-wz>*{min-width:0}.wz-cal{min-width:0;max-width:100%}

/* contacto aireado + más aire general */
.cm-s{padding:110px 0;background:#fff}
.cm-g{display:grid;grid-template-columns:1.15fr 1fr;gap:64px;align-items:start;min-height:0}
.cm-l{display:grid;gap:28px}
.cm-c{position:static;transform:none;display:grid;grid-template-columns:1fr;max-width:none;box-shadow:none;border-radius:0;overflow:visible}
.cm-t{padding:0;background:none;gap:16px}
.cm-t h2{font-size:clamp(28px,3.4vw,38px)}
.cm-d{background:none;padding:0;grid-template-columns:1fr 1fr;gap:18px 24px}
.cm-m{position:relative;background:var(--ce);border-radius:20px;overflow:hidden;height:240px;min-height:0;display:block}
.cm-m .nx-map{position:absolute;inset:0;border-radius:0;min-height:0;height:100%}
.cm-m .nx-map iframe,.cm-m .nx-mapb{min-height:0;height:100%}
.cm-f{background:none;padding:0;gap:16px}
.cm-f h2{text-align:left;font-size:clamp(26px,3vw,32px)}.cm-fs{text-align:left;margin-top:0}
.nx-sec{padding:96px 0}
.h2-hero{padding:72px 0 40px}
.h2-g{gap:64px}
.h2-bar{padding:30px 0 34px;border-bottom:1px solid #EEF2F8}.h2-bar .nx-w{display:grid;grid-template-columns:repeat(4,auto);justify-content:space-between}@media(max-width:860px){.h2-bar .nx-w{grid-template-columns:1fr}}
.h2-steps{gap:28px;margin:32px 0 34px}
.sp-w{gap:72px}
.pr-g{gap:18px}.pr-g>div{padding:24px}
.es-g{gap:22px;margin-top:36px}
@media(max-width:860px){
 .cm-s{padding:72px 0}.cm-g{grid-template-columns:1fr;gap:48px}.cm-d{grid-template-columns:1fr}.cm-m{height:200px}
 .nx-sec{padding:68px 0}.h2-hero{padding:36px 0 24px}.h2-g{gap:32px}.sp-w{gap:32px}.cm-f{padding:0}
}

/* ===== suave y minimalista (8 dic) ===== */
:root{--nv:#1F3356;--az:#3F6FD1;--ce:#F3F7FC;--su:#5B6B80;--ac:#7FD8C6}
.nx-ph{background:var(--ce);color:var(--nv)}.nx-ph p{color:var(--su)}.nx-ph .nx-k{color:var(--az)!important}
.es-hi{box-shadow:0 10px 30px rgba(31,51,86,.10)}
.nx-sec.os{background:#EEF3FA url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='520' height='320' viewBox='0 0 520 320' fill='none' stroke='%233F6FD1' stroke-width='1.2' opacity='.18'%3E%3Cpath d='M20 300C60 120 160 40 260 40s200 80 240 260'/%3E%3Cpath d='M60 300C95 160 175 90 260 90s165 70 200 210'/%3E%3Cpath d='M100 300C130 200 190 140 260 140s130 60 160 160'/%3E%3Cpath d='M140 300C165 235 205 190 260 190s95 45 120 110'/%3E%3Ccircle cx='260' cy='300' r='36'/%3E%3C/svg%3E") no-repeat right -40px bottom -60px/560px auto;color:var(--nv)}.os .nx-k{color:var(--az)}.os .nx-sub,.os .nx-ps span,.os .nx-cd p{color:var(--su)}
.os .nx-ps li,.os .nx-cd{background:#fff}
.nx-btn.b{background:var(--az);color:#fff}
.nx-ft{background:#0f1115;color:#9aa3ae;padding:16px 0;font-size:12px}.nx-ft .nx-w{display:flex;flex-wrap:wrap;align-items:center;gap:6px 18px}.nx-ft b{color:#fff;font-size:13px}.nx-ft .nx-w>span{font-size:12px}.nx-ft .lg{margin:0 0 0 auto;font-size:12px;gap:4px 14px}.nx-ft .lg,.nx-ft .lg a{color:#9aa3ae}.ft-rs{margin:0}.ft-rs a{width:28px;height:28px;background:transparent;color:#fff;border-color:#333}.ft-rs svg{width:15px;height:15px}@media(max-width:860px){.nx-ft .lg{margin:0}}
.cm-d{background:#fff;color:var(--nv)}.cm-d i{background:var(--ce)}.cm-d svg{stroke:var(--az)}.cm-d span{color:var(--su)}.cm-d b,.cm-d a{color:var(--nv)}
.cm-f{background:#EEF3FA}.cm-f h2{color:var(--nv)}.cm-fs{color:var(--su)}
.cm-c{box-shadow:0 12px 30px rgba(31,51,86,.12)}
.nx-wz:not(.nx-ped),.so-f.nx-wz{box-shadow:0 8px 24px rgba(31,51,86,.08)}
.wz-go{background:var(--az);box-shadow:none}.wz-go:hover{box-shadow:0 8px 18px rgba(63,111,209,.25)}
.h2-cta,.nx-btn.p{box-shadow:none}
.h2-hero{background:#fff}
.h2-hero h1{font-size:clamp(36px,5.4vw,60px)}
.h2-f img,.sp-i{box-shadow:0 10px 30px rgba(31,51,86,.10)}
.h2-steps i{background:var(--ce);color:var(--az);box-shadow:none;width:54px;height:54px;font-size:22px}
.nx-sec.cl{background:#F7F9FC}
.h2-card,.es-c{background:#fff;color:var(--nv);box-shadow:0 1px 0 rgba(31,51,86,.06),0 6px 18px rgba(31,51,86,.06);border:1px solid #E6ECF5}.h2-card img,.es-i img{opacity:1}.es-b span{color:var(--su)}.es-b em{color:var(--az)}.h2-card b{color:var(--nv)}
.od-h:after{background:linear-gradient(180deg,rgba(31,51,86,0),rgba(31,51,86,.55) 45%,rgba(31,51,86,.85))}
.od-b1{background:#fff;color:var(--nv)}.od-b1:after{display:none}
.nx-hd .nx-btn.p{box-shadow:none}
.cm-c{box-shadow:none;background:none;gap:28px}.cm-f{background:none}.cm-d{background:none}.cm-bt{margin-top:6px}
/* contacto */
.ct-h{background:var(--ce);padding:64px 0 48px}.ct-h .nx-w{display:grid;gap:12px;justify-items:start}
.ct-h h1{font-size:clamp(32px,5vw,52px);font-weight:800;letter-spacing:-.03em;color:var(--nv)}.ct-h p{color:var(--su);font-size:18px;max-width:560px}
.ct-s{padding:64px 0 96px;background:#fff}
.ct-g{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}
.ct-fm .nx-wz{box-shadow:0 10px 30px rgba(31,51,86,.08);border:1px solid #E6ECF5}
.ct-in{display:grid;gap:22px;justify-items:start}
.ct-l{list-style:none;margin:0;padding:0;display:grid;gap:18px;width:100%}
.ct-l li{display:flex;gap:14px;align-items:center}
.ct-l i{width:44px;height:44px;flex:none;border-radius:14px;background:var(--ce);display:grid;place-items:center}
.ct-l svg{width:21px;height:21px;fill:none;stroke:var(--az);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.ct-l span{display:grid;line-height:1.35}.ct-l small{font-size:13px;color:var(--su)}.ct-l b,.ct-l a{font-size:16px;color:var(--nv);font-weight:700;text-decoration:none}
.ct-m{width:100%;height:240px;border-radius:20px;overflow:hidden;position:relative;background:var(--ce)}
.ct-m .nx-map{position:absolute;inset:0;min-height:0;border-radius:0;height:100%}.ct-m .nx-map iframe,.ct-m .nx-mapb{min-height:0;height:100%}
@media(max-width:860px){.ct-h{padding:40px 0 32px}.ct-s{padding:40px 0 64px}.ct-g{grid-template-columns:1fr;gap:40px}}
/* botones azules en portadas, H2 más azul, bloque oscuro en azul de marca */
.hx-b,.od-b1,.od-b2{background:var(--az)!important;color:#fff!important}
.od-b2{background:rgba(255,255,255,.16)!important;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.7)}
.nx-h2,h2{color:#25467A}
.oq-s{background:#1F3356}.oq-s .nx-h2{color:#fff}
.nx-btn.b{background:var(--az);color:#fff}
@media(max-width:860px){.hx-t{gap:8px;padding:24px 20px 32px;background:#2B4C82}}

.cm-l{grid-template-columns:1fr 1fr;gap:56px;align-items:center}.cm-g{grid-template-columns:1fr}.cm-m{height:340px}
@media(max-width:860px){.cm-l{grid-template-columns:1fr;gap:32px}.cm-m{height:220px}}
.h2-steps{grid-template-columns:1fr!important;gap:12px!important;margin:26px 0 28px!important;max-width:none}
.h2-steps li{display:flex!important;text-align:left;align-items:center;gap:16px;background:#fff;border:1px solid #E6ECF5;border-radius:18px;padding:16px 20px;justify-items:start}
.h2-steps li div{display:grid;gap:2px}.h2-steps i{width:42px!important;height:42px!important;font-size:18px!important;margin:0!important;flex:none}
.h2-steps b{font-size:18px!important}.h2-steps span{font-size:15px!important}
.hx-t{gap:0;padding-bottom:54px}.hx-k{color:#fff;font-size:clamp(20px,2.6vw,30px);font-weight:400;line-height:1.3;margin-bottom:6px;text-shadow:0 2px 12px rgba(0,0,0,.5)}.hx-t h1{font-size:clamp(32px,4.6vw,54px);font-weight:800;letter-spacing:-.02em;line-height:1.15;margin-bottom:24px;max-width:640px;color:#fff;text-shadow:none}
.hx-t .nx-ctas{margin-top:0}@media(max-width:860px){.hx-t h1{margin-bottom:18px}.hx-t .nx-ctas{gap:10px}}
.ft-lg{display:flex;align-items:center;gap:8px;text-decoration:none;color:#fff}.ft-lg img{width:32px;height:32px}.ft-lg span{display:grid;font-weight:600;font-size:15px;letter-spacing:.14em;line-height:1}.ft-lg small{font-size:8px;letter-spacing:.32em;color:#8fb0ff;margin-top:2px}
'''
ICON = {
 'wa':'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.4-.7-2.9-1.1-4.7-4.1-4.9-4.3-.1-.2-1.2-1.6-1.2-3s.7-2.2 1-2.5c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.4.6-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.4 1.8 2.2 1.2 1.1 2.2 1.4 2.5 1.6.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.6-.1 1.2z"/></svg>',
 'tec':'<path d="M4 7h16v10H4z"/><path d="M8 21h8M12 17v4"/><path d="M7 12h3l1.5-3 2 6 1.5-3H17"/>',
 'reloj':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'pago':'<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
 'chat':'<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8M8 13h5"/>',
 'archivo':'<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>',
 'cal':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'diente':'<path d="M7 3c-2.5 0-4 2-4 4.5 0 3 1.5 4.5 2 7 .5 3 1 6.5 2.5 6.5S9.5 16 12 16s3 5 4.5 5S18.5 17.5 19 14.5c.5-2.5 2-4 2-7C21 5 19.5 3 17 3c-2 0-3 1-5 1S9 3 7 3z"/>',
}
def ic(n): return f'<div class="nx-ic"><svg viewBox="0 0 24 24">{ICON[n]}</svg></div>'

PANO = '''<svg viewBox="0 0 400 210" aria-hidden="true"><defs><radialGradient id="g" cx="50%" cy="50%" r="60%"><stop offset="0" stop-color="#1d4f86"/><stop offset="1" stop-color="#06203f"/></radialGradient></defs>
<rect width="400" height="210" rx="14" fill="url(#g)"/>
<g fill="#e8f1fb" opacity=".88">''' + ''.join(
  f'<rect x="{38+i*20.5}" y="{52+abs(i-7.5)**2*0.55:.1f}" width="16" height="{46-abs(i-7.5)*1.6:.1f}" rx="6"/>' for i in range(16)) + ''.join(
  f'<rect x="{42+i*19.8}" y="{112-abs(i-7.5)**2*0.45:.1f}" width="15" height="{42-abs(i-7.5)*1.4:.1f}" rx="6"/>' for i in range(16)) + '''</g>
<g fill="none" stroke="#7CC4FF" stroke-width="2" opacity=".55"><path d="M30 40 Q200 -10 370 40"/><path d="M30 172 Q200 222 370 172"/></g></svg>'''

def page(slug, title, desc, body, on, rel, ld=None):
    menu = [('', 'inicio'), ('estudios/', 'estudios'), ('odontologos/', 'odontólogos'), ('contacto/', 'contacto')]
    mn = ''.join(f'<a href="{rel}{h}"' + (' class="on" aria-current="page"' if h == on else '') + f'>{t}</a>' for h, t in menu)
    lds = [ld] if ld else []
    if slug and slug != 'gracias/':
        lds.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Inicio","item":BASE},{"@type":"ListItem","position":2,"name":NOMBRES[slug],"item":BASE+slug}]})
    qs = re.findall(r'<details><summary>(.*?)</summary>(.*?)</details>', body, re.S)
    if qs:
        lds.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":re.sub('<[^>]+>','',q).strip(),"acceptedAnswer":{"@type":"Answer","text":re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',a)).strip()}} for q,a in qs]})
    ldj = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    redes_html = ('<div class="ft-rs">' + ''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n.capitalize()} de Nexora Imagen">{s}</a>' for n,u,s in (('instagram',REDES['instagram'],'''<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'''),('facebook',REDES['facebook'],'''<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H8v4h2v8h4v-8h3l1-4h-4V8z"/></svg>''')) if u) + '</div>') if any(REDES.values()) else ''
    rob = 'index, follow, max-image-preview:large' if INDEXAR and slug != 'gracias/' else 'noindex, nofollow'
    tags = '' if not GTM_ID else ("<script>(function(){var c=0;function g(){if(c)return;c=1;var s=document.createElement('script');s.async=1;s.src='https://www.googletagmanager.com/gtm.js?id=" + GTM_ID + "';document.head.appendChild(s);dataLayer.push({'gtm.start':Date.now(),event:'gtm.js'})}" + ("g()" if slug == 'gracias/' else "['scroll','pointerdown','touchstart','keydown','mousemove'].forEach(function(e){addEventListener(e,g,{once:true,passive:true})})") + "})()</script>")
    return f'''<!DOCTYPE html><html lang="es-UY"><head><meta charset="utf-8"><script>(function(){{try{{var q=new URLSearchParams(location.search),g=function(k){{return q.get(k)||''}},c=g('gclid')||g('gbraid')||g('wbraid'),u=g('utm_source')||g('utm_medium')||g('utm_campaign');if(!c&&!u)return;['ag_source','ag_medium','ag_campaign','ag_content','ag_term','ag_gclid'].forEach(function(n){{document.cookie=n+'=; path=/; max-age=0'}});var p=function(n,v){{if(v)document.cookie=n+'='+encodeURIComponent(v)+'; path=/; max-age=7776000; SameSite=Lax'}};p('ag_source',g('utm_source')||(c?'google':''));p('ag_medium',g('utm_medium')||(c?'cpc':''));p('ag_campaign',g('utm_campaign'));p('ag_content',g('utm_content'));p('ag_term',g('utm_term'));p('ag_gclid',c)}}catch(e){{}}}})()</script><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="{rob}"><link rel="canonical" href="{BASE}{slug}"><meta property="og:url" content="{BASE}{slug}">
<link rel="preload" href="{rel}fuentes/j800.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{rel}fuentes/j400.woff2" as="font" type="font/woff2" crossorigin>
<meta name="theme-color" content="#12284A"><link rel="icon" type="image/png" sizes="32x32" href="{rel}img/favicon-32.png"><link rel="apple-touch-icon" href="{rel}img/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="Nexora Imagen"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{BASE}img/compartir.jpg"><meta property="og:locale" content="es_UY"><meta name="twitter:card" content="summary_large_image"><style>{CSS.replace('%(r)s', rel).replace('%%', '%')}{SUAVE}</style>{ldj}</head><body>
<header class="nx-hd"><div class="nx-w"><a class="nx-logo" href="{rel}" aria-label="Nexora Imagen, inicio"><img src="{rel}img/icono-96.webp" srcset="{rel}img/icono-48.webp 48w,{rel}img/icono-96.webp 96w,{rel}img/icono-144.webp 144w" sizes="44px" width="44" height="44" alt="" fetchpriority="high"><span>NEXORA<small>imagen</small></span></a>
<nav class="nx-mn" id="mn" aria-label="Menú">{mn}</nav>
<button class="nx-tg" aria-label="Abrir menú" aria-expanded="false" aria-controls="mn"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#0B2E59" stroke-width="2.4" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<a class="nx-btn p" href="{WA_GEN}" data-wz="pac" target="_blank" rel="noopener" aria-label="Agendar por WhatsApp">{ICON['wa']}<span class="tx">Agendar</span></a></div></header>
<main>{body.replace(f'href="{WA_GEN}"', f'href="{WA_GEN}" data-wz="pac"').replace(f'href="{WA_OD}"', f'href="{WA_OD}" data-wz="od"')}</main>
<footer class="nx-ft"><div class="nx-w"><a class="ft-lg" href="{rel}" aria-label="Nexora Imagen, inicio"><img src="{rel}img/icono-ft-64.webp" width="32" height="32" alt="" loading="lazy"><span>NEXORA<small>imagen</small></span></a><span>Radiología odontológica en Montevideo.</span>
{redes_html}<div class="lg"><span>© 2026 Nexora Imagen, todos los derechos reservados</span><a href="{rel}privacidad/">Aviso de privacidad</a><a class="nw" href="https://yinetjimenez.com/" target="_blank" rel="noopener">Sitio por Yinet Jiménez</a></div></div></footer>
<dialog class="nx-dlg" id="dlg">{wzform('wzd')}</dialog>
<script>(()=>{{const b=document.querySelector('.nx-tg'),m=document.getElementById('mn');b.addEventListener('click',()=>{{const a=m.classList.toggle('ab');b.setAttribute('aria-expanded',a)}});
window.dataLayer=window.dataLayer||[];const N='{WA_NUM}',d=document.getElementById('dlg');
const modo=(f,k)=>{{f.dataset.modo=k;f.querySelectorAll('[data-od]').forEach(e=>e.hidden=k!=='od');f.querySelectorAll('[data-pac]').forEach(e=>e.hidden=k==='od');const s=f.elements.es;if(s){{s.required=k==='od';s.value=k==='od'?'':'No estoy seguro'}}}};
document.querySelectorAll('[data-wz]').forEach(a=>a.addEventListener('click',e=>{{if(!d.showModal)return;e.preventDefault();const fo=d.querySelector('form');modo(fo,a.dataset.wz);if(a.dataset.es)fo.elements.es.value=a.dataset.es;d.showModal();dataLayer.push({{event:'abrir_formulario',tipo:a.dataset.wz}})}}));
d.addEventListener('click',e=>{{if(e.target===d||e.target.closest('.nx-x'))d.close()}});
document.addEventListener('click',e=>{{const l=e.target.closest&&e.target.closest('a[href]');if(!l||e.defaultPrevented)return;const h=l.href;const ev=/wa\\.me|whatsapp/.test(h)?'contacto_whatsapp':/^tel:/.test(h)?'llamada':/google\\.[a-z.]+\\/maps|maps\\.app/.test(h)?'como_llegar':/instagram|facebook|tiktok|youtube/.test(h)?'clic_redes':'';if(ev)dataLayer.push({{event:ev,tipo:ev==='clic_redes'?l.hostname.replace('www.',''):location.pathname}})}});
(()=>{{const hs=[25,50,75,90],v={{}};const sc=()=>{{const t=document.documentElement,p=(scrollY+innerHeight)/t.scrollHeight*100;hs.forEach(x=>{{if(p>=x&&!v[x]){{v[x]=1;dataLayer.push({{event:'scroll_profundidad',porcentaje:x}})}}}})}};addEventListener('scroll',sc,{{passive:true}})}})();
const ck=n=>{{const m=document.cookie.match('(^|; )'+n+'=([^;]*)');return m?decodeURIComponent(m[2]):''}};const ref=()=>{{const s=ck('ag_source'),m=ck('ag_medium');if(!s)return '';return '\\n\\n(Ref: '+s+(m?'/'+m:'')+(ck('ag_term')?' · '+ck('ag_term'):'')+')'}};const D=['dom','lun','mar','mié','jue','vie','sáb'],M=['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'];
document.querySelectorAll('form[data-cal]').forEach(f=>{{const dw=f.querySelector('.wz-days'),sw=f.querySelector('.wz-slots');if(!dw)return;const now=new Date(Date.now()-3*3600e3);let n=0,k=0;
const pintar=(d)=>{{sw.innerHTML='';const fin=d.getUTCDay()==6?14:18,hoy=d.getUTCDate()==now.getUTCDate()&&d.getUTCMonth()==now.getUTCMonth();for(let h=10;h<fin;h+=.5){{if(hoy&&h<=now.getUTCHours()+now.getUTCMinutes()/60+.5)continue;const t=Math.floor(h)+':'+(h%1?'30':'00');const x=document.createElement('button');x.type='button';x.className='wz-sl';x.textContent=t;x.onclick=()=>{{sw.querySelectorAll('.on').forEach(y=>y.classList.remove('on'));x.classList.add('on');f.elements.hora.value=t}};sw.appendChild(x)}}if(!sw.children.length)sw.innerHTML='<small>Sin horarios hoy, elegí otro día.</small>'}};
while(n<8&&k<14){{const d=new Date(now.getTime()+k*864e5);k++;if(d.getUTCDay()==0)continue;const fin=d.getUTCDay()==6?14:18;if(k==1&&now.getUTCHours()+now.getUTCMinutes()/60>=fin-1)continue;n++;const x=document.createElement('button');x.type='button';x.className='wz-dy';x.innerHTML='<small>'+(k==1?'hoy':D[d.getUTCDay()])+'</small><b>'+d.getUTCDate()+'</b><small>'+M[d.getUTCMonth()]+'</small>';x.onclick=()=>{{dw.querySelectorAll('.on').forEach(y=>y.classList.remove('on'));x.classList.add('on');f.elements.dia.value=(k==1?'hoy ':'')+D[d.getUTCDay()]+' '+d.getUTCDate()+' de '+M[d.getUTCMonth()];f.elements.hora.value='';pintar(d)}};const kk=k;x.onclick=((xx,dd,kq)=>()=>{{dw.querySelectorAll('.on').forEach(y=>y.classList.remove('on'));xx.classList.add('on');f.elements.dia.value=(kq==1?'hoy, ':'')+D[dd.getUTCDay()]+' '+dd.getUTCDate()+' de '+M[dd.getUTCMonth()];f.elements.hora.value='';pintar(dd)}})(x,d,kk);dw.appendChild(x)}}
dw.firstChild&&dw.firstChild.click()}});
(function(){{var n=new Date(Date.now()-3*3600e3),d=n.getUTCDay(),h=n.getUTCHours()+n.getUTCMinutes()/60,c=d>=1&&d<=5?18:d==6?14:0,ab=c&&h>=10&&h<c,t=ab?'Abierto ahora · hasta las '+c+' h':'Cerrado ahora · abrimos '+(d==6&&h>=14||d==0?'el lunes':h<10&&c?'hoy':'mañana')+' a las 10';document.querySelectorAll('.cm-ab').forEach(function(e){{e.querySelector('b').textContent=t;if(!ab)e.classList.add('ce')}})}})();addEventListener('load',()=>setTimeout(()=>{{const s=document.querySelector('.hx-sl');if(!s)return;s.querySelectorAll('img[data-src]').forEach(i=>{{i.srcset=i.dataset.srcset;i.src=i.dataset.src}});s.classList.add('ok')}},1200));const ir=(t,k)=>{{dataLayer.push({{event:'gracias_formulario',tipo:k}});const u='https://wa.me/'+N+'?text='+encodeURIComponent(t+ref());const w=window.open(u,'_blank');if(!w)location.href=u;if(d.open)d.close()}};const R='{rel}';document.querySelectorAll('.nx-wz:not(#ped)').forEach(f=>f.addEventListener('submit',e=>{{e.preventDefault();const g=n=>(f.elements[n]&&f.elements[n].value||'').trim(),cu=(f.querySelector('[name=cu]:checked')||{{}}).value||'';
const t=f.dataset.modo==='od'?'Hola Nexora, soy '+(g('no')||'odontólogo')+'. Les envío a mi paciente'+(g('pa')?' '+g('pa'):'')+' para: '+(g('es')==='No estoy seguro'?'un estudio a definir':g('es'))+'.':(g('dia')?'Hola Nexora'+(g('no')?', soy '+g('no'):'')+'. Quiero agendar '+(g('es')==='No estoy seguro'?'un estudio':g('es'))+' para el '+g('dia')+(g('hora')?' a las '+g('hora'):'')+'. ¿Me confirman el turno y el precio?':'Hola Nexora'+(g('no')?', soy '+g('no'):'')+'. Quiero consultar por: '+g('es')+'.');
dataLayer.push({{event:'whatsapp_formulario',tipo:f.dataset.modo,estudio:g('es')}});try{{sessionStorage.setItem('nxwa',t)}}catch(_){{}};ir(t,f.dataset.modo);f.reset&&0}}));
const pe=document.getElementById('ped');if(pe)pe.addEventListener('submit',e=>{{e.preventDefault();const g=n=>(pe.elements[n]&&pe.elements[n].value||'').trim();
const t='Hola Nexora, soy '+g('od')+(g('co')?' de '+g('co'):'')+'. Quiero ser odontólogo socio de Nexora.';
dataLayer.push({{event:'pedido_odontologo',tipo:'socio'}});ir(t,'socio')}});
const rvs=document.querySelectorAll('.rv');if('IntersectionObserver' in window){{const ro=new IntersectionObserver(es=>es.forEach(en=>{{if(en.isIntersecting){{en.target.classList.add('vi');ro.unobserve(en.target)}}}}),{{rootMargin:'0px 0px -8% 0px'}});rvs.forEach(x=>ro.observe(x))}}else rvs.forEach(x=>x.classList.add('vi'));
const cargarMapa=x=>{{if(!x.dataset.ok){{x.dataset.ok=1;x.innerHTML='<iframe src="'+x.dataset.src+'" title="Mapa de Nexora Imagen en Av. Rivera 3784, dentro de CIEL Clínicas" referrerpolicy="no-referrer-when-downgrade"></iframe>'}}}};
const mapas=document.querySelectorAll('.nx-map');if('IntersectionObserver' in window){{const io=new IntersectionObserver(es=>es.forEach(en=>{{if(en.isIntersecting){{cargarMapa(en.target);io.unobserve(en.target)}}}}),{{rootMargin:'400px'}});mapas.forEach(m=>io.observe(m))}}else mapas.forEach(cargarMapa);
mapas.forEach(x=>x.querySelector('button').addEventListener('click',()=>cargarMapa(x)))}})()</script>
{tags}</body></html>'''

ESTUDIOS = [
 ('Ortopantomografía (panorámica)', 'Una sola imagen con todos los dientes, los maxilares y las articulaciones.'),
 ('Telerradiografía', 'Radiografía lateral de cráneo, base del estudio de ortodoncia.'),
 ('Carpeta de estudio para ortodoncia', 'Los estudios que pide tu ortodoncista, juntos, con o sin mediciones.'),
 ('Cefalometría oblicua', 'Estudio de cráneo para el diagnóstico y la planificación de ortodoncia.'),
 ('Mediciones · telemetría', 'Medidas sobre las radiografías para planificar el tratamiento.'),
 ('Frontal AP / PA', 'Radiografía frontal de cráneo para evaluar la simetría.'),
 ('Bitewing', 'Muestra las caras entre los dientes para detectar caries.'),
 ('ATM', 'Estudio de la articulación temporomandibular.'),
 ('Carpal', 'Radiografía de mano y muñeca para conocer la edad ósea.'),
 ('Senos maxilares', 'Imagen de los senos maxilares.'),
 ('Fotografía clínica', 'Fotos de la cara y la boca para el registro del caso.'),
]
def estudios(rel=''): return '<div class="nx-es">' + ''.join(f'<div><b>{t}</b><span>{d}</span></div>' for t, d in ESTUDIOS) + f'</div><div class="nx-ctas"><a class="nx-btn p" href="{rel}estudios/">Ver todos los estudios con ejemplos</a></div>'

HORARIO = 'Lunes a viernes de 10 a 18 h · sábados de 10 a 14 h'
LD = {"@context": "https://schema.org", "@type": "MedicalBusiness", "name": "Nexora Imagen",
      "description": "Centro de radiología dental en Montevideo, dentro de CIEL Clínicas: ortopantomografía, telerradiografía y estudios de ortodoncia con resultados en el día.",
      "telephone": "+598 94 056 919", "email": "nexoraimagen@gmail.com",
      "address": {"@type": "PostalAddress", "streetAddress": "Avenida Rivera 3784 (dentro de CIEL Clínicas)", "addressLocality": "Montevideo", "addressCountry": "UY"},
      "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "10:00", "closes": "18:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "14:00"}],
      "paymentAccepted": "Efectivo, transferencia, tarjeta de débito, tarjeta de crédito"}
LD['sameAs'] = [u for u in REDES.values() if u]

def ubicacion(cls='cl'):
    return f'''<section class="nx-sec {cls}"><div class="nx-w"><span class="nx-k">Dónde estamos</span><h2 class="nx-h2">Centro de radiología dental en Montevideo</h2><p class="nx-sub">Estamos dentro de CIEL Clínicas, en Av. Rivera 3784.</p>
<div class="nx-ub"><div class="nx-dt">
<div><small>Dirección</small><b>{DIR}</b></div>
<div><small>Horario</small><b>{HORARIO}</b></div>
<div><small>WhatsApp y teléfono</small><b>094 056 919</b></div>
<div><small>Medios de pago</small><b>Efectivo, transferencia, débito y crédito (hasta 6 cuotas)</b></div>
<a class="nx-btn p" href="{MAPS}" target="_blank" rel="noopener">Cómo llegar</a></div>
{MAPF}</div></div></section>'''

def contacto_mapa():
    return f'''<section class="cm-s"><div class="nx-w cm-g"><div class="cm-l"><div class="cm-c"><div class="cm-t"><span class="cm-ab"><span class="dot"></span><b>Lun a sáb</b></span><h2>Vení hoy, sin turno, y volvé a casa con tu radiografía</h2><p>Te esperamos dentro de CIEL Clínicas, sobre Av. Rivera. Pagás como te quede cómodo.</p>
<div class="cm-bt"><a class="nx-btn p" href="{WA_GEN}" target="_blank" rel="noopener">Agendar mi estudio</a><a class="nx-btn cm-ll" href="{MAPS}" target="_blank" rel="noopener">Cómo llegar</a></div></div>
<ul class="cm-d"><li><i><svg viewBox="0 0 24 24"><path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg></i><span><b>Av. Rivera 3784</b>dentro de CIEL Clínicas</span></li>
<li><i><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></i><span><b>Lun a vie 10 a 18</b>Sábados 10 a 14</span></li>
<li><i><svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></i><span><b><a href="tel:+59894056919">094 056 919</a></b>llamada o WhatsApp</span></li>
<li><i><svg viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/></svg></i><span><b>Hasta 6 cuotas</b>efectivo, débito o crédito</span></li></ul></div><div class="cm-m">{MAPF}</div></div></div></section>'''

INICIO = f'''<section class="hx-h"><div class="hx-sl"><img class="hx-i" src="img/paciente-panoramica-sonrie-1400.webp" srcset="img/paciente-panoramica-sonrie-700.webp 700w,img/paciente-panoramica-sonrie-1000.webp 1000w,img/paciente-panoramica-sonrie-1400.webp 1400w" sizes="100vw" width="1400" height="933" alt="Paciente sonriendo mientras se hace una radiografía panorámica" fetchpriority="high"><img class="hx-i" data-src="img/tecnica-paciente-mayor-1400.webp" data-srcset="img/tecnica-paciente-mayor-700.webp 700w,img/tecnica-paciente-mayor-1000.webp 1000w,img/tecnica-paciente-mayor-1400.webp 1400w" sizes="100vw" width="1400" height="1050" alt="Técnica acompañando a un paciente en el equipo panorámico" fetchpriority="low"><img class="hx-i" data-src="img/odonto-1400.webp" data-srcset="img/odonto-800.webp 800w,img/odonto-1400.webp 1400w,img/odonto-2000.webp 2000w" sizes="100vw" width="2000" height="1334" alt="Odontóloga mostrando un modelo dental a su paciente" fetchpriority="low"></div>
<div class="hx-t nx-w"><p class="hx-k">Radiología dental · Montevideo</p>
<h1>Radiografía dental de calidad, a precio accesible</h1>
<div class="nx-ctas"><a class="nx-btn hx-b" href="{WA_GEN}" target="_blank" rel="noopener">{ICON['wa']}Agendar mi estudio</a><a class="nx-btn od-b2" href="tel:+59894056919">Llamar 094 056 919</a></div></div></section>
<section class="h2-bar"><div class="nx-w">
<a href="{MAPS}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24"><path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg><span><b>Av. Rivera 3784</b>dentro de CIEL Clínicas</span></a>
<div><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg><span><b>Con o sin hora</b>lunes a sábado</span></div>
<div><svg viewBox="0 0 24 24"><path d="M4 7h16v10H4z"/><path d="M8 21h8M12 17v4"/></svg><span><b>Equipo Eagle</b>última tecnología</span></div>
<div><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/></svg><span><b>Sin ayuno</b>ni preparación especial</span></div></div></section>
<section class="nx-sec"><div class="nx-w"><div class="h2-hd"><div><h2 class="nx-h2">Nuestros estudios</h2><p class="nx-sub" style="margin-top:-6px">Con equipo de última tecnología y resultados en el día.</p></div><a class="h2-more" href="estudios/">Ver todos →</a></div>
<div class="h2-mq"><div class="h2-rail">{''.join(f'<a class="h2-card" href="estudios/"><img src="img/rx-{n}.webp" width="760" height="{h}" alt="Ejemplo de {t.lower()}" loading="lazy" decoding="async"><b>{t}</b></a>' for t,n,h in [('Panorámica','panoramica',341),('Telerradiografía','tele-lateral',616),('Carpeta de ortodoncia','orto',462),('Bitewing','bitewing',461),('ATM','atm',461),('Carpal','carpal',601)])}{''.join(f'<a class="h2-card" href="estudios/" aria-hidden="true" tabindex="-1"><img src="img/rx-{n}.webp" width="760" height="{h}" alt="Ejemplo de {t.lower()}" loading="lazy" decoding="async"><b>{t}</b></a>' for t,n,h in [('Panorámica','panoramica',341),('Telerradiografía','tele-lateral',616),('Carpeta de ortodoncia','orto',462),('Bitewing','bitewing',461),('ATM','atm',461),('Carpal','carpal',601)])}</div></div></div></section>
<section class="nx-sec cl"><div class="nx-w sp-w"><img class="sp-i" src="img/sala-nexora-768.webp" srcset="img/sala-nexora-480.webp 480w,img/sala-nexora-768.webp 768w" sizes="(max-width:860px) 92vw,520px" width="768" height="576" alt="Sala de rayos X de Nexora con el equipo panorámico Dabi Atlante" loading="lazy" decoding="async"><div><h2 class="nx-h2">Así de simple</h2><p class="nx-sub">En Nexora sabés qué estudio te vas a hacer, cuánto te va a costar y cuándo podés venir, todo por WhatsApp.</p>
<ol class="h2-steps"><li><i>1</i><div><b>Elegí día y hora</b><span>o preguntá el precio por WhatsApp</span></div></li><li><i>2</i><div><b>Vení a Nexora</b><span>con o sin turno, dentro de CIEL Clínicas</span></div></li><li><i>3</i><div><b>Llevate tu estudio</b><span>el mismo día, en formato digital</span></div></li></ol>
<div class="nx-ctas"><a class="nx-btn p" href="{WA_GEN}" target="_blank" rel="noopener">Agendar mi estudio</a></div></div></div></section>
{contacto_mapa()}'''

PREP = f'''<section class="nx-sec nx-an" id="preparacion"><div class="nx-w pr-w"><img class="pr-i" src="../img/sala-nexora-768.webp" srcset="../img/sala-nexora-480.webp 480w,../img/sala-nexora-768.webp 768w" sizes="(max-width:860px) 92vw,460px" width="768" height="576" alt="Sala de rayos X de Nexora con el equipo panorámico Dabi Atlante" loading="lazy" decoding="async"><div><h2 class="nx-h2">Antes de venir</h2>
<div class="pr-g"><div><i>📄</i><b>Traé la orden</b><span>Si no la tenés, aquí te la indican.</span></div>
<div><i>🍽️</i><b>No hace falta ayuno</b><span>Comé y tomá agua normal.</span></div>
<div><i>💍</i><b>Sin metales</b><span>Lentes, aretes y cadenas fuera. Los brackets no.</span></div>
<div><i>🤰</i><b>¿Embarazada?</b><span>Avisanos antes del estudio.</span></div></div><p class="pr-n">Durante la toma te guiamos para que te ubiqués bien y te quedés quieto unos segundos. Si te cuesta estar de pie o quedarte quieto, avisanos al agendar.</p></div></div></section>'''
FAQ = f'''<section class="nx-sec cl nx-an" id="preguntas"><div class="nx-w"><span class="nx-k">Preguntas frecuentes</span><h2 class="nx-h2">Lo que más nos preguntan</h2><div class="nx-fq">
<details><summary>¿Cuánto cuesta una ortopantomografía o una radiografía dental?</summary><p>Depende del estudio. Escribinos por WhatsApp al 094 056 919 con el estudio que te indicaron y te decimos el precio final antes de venir.</p></details>
<details><summary>¿Dónde hacerme una radiografía dental en Montevideo?</summary><p>En Nexora Imagen, en Av. Rivera 3784, dentro de CIEL Clínicas. Atendemos de lunes a sábado, con hora o por orden de llegada.</p></details>
<details><summary>¿Hacen el estudio que me pidió mi odontólogo?</summary><p>Realizamos panorámica (ortopantomografía u OPT), lateral de cráneo (telerradiografía), carpeta de estudio para ortodoncia y el resto de los estudios de la lista. La carpeta con mediciones incluye, además de las imágenes, las medidas que tu ortodoncista usa para planificar el tratamiento; la carpeta sin mediciones incluye solo las imágenes.</p></details>
<details><summary>¿Necesito orden del odontólogo?</summary><p>Sí, traé la indicación escrita de tu odontólogo. Si no la tenés, en Nexora hay odontólogos que pueden indicar el estudio.</p></details>
<details><summary>¿Cómo agendo? ¿Atienden los sábados?</summary><p>Por WhatsApp al 094 056 919. Atendemos con hora o por orden de llegada, de lunes a viernes de 10 a 18 h y los sábados de 10 a 14 h, en Av. Rivera 3784, dentro de CIEL Clínicas.</p></details>
<details><summary>¿Cuándo me entregan el estudio y cómo lo recibo?</summary><p>Te lo entregamos en el día, en formato digital. Si querés que también le llegue a tu odontólogo, avisanos por WhatsApp.</p></details>
<details><summary>¿Qué medios de pago aceptan?</summary><p>Efectivo, transferencia, tarjeta de débito y tarjeta de crédito hasta en 6 cuotas.</p></details>
<details><summary>¿Cuánto tiempo lleva el estudio?</summary><p>Pocos minutos. La toma en sí dura unos segundos; el resto es acomodarte bien en el equipo.</p></details>
<details><summary>¿Tengo que ir en ayunas o quitarme los brackets?</summary><p>No hace falta ayuno ni sacarte aparatos fijos. El equipo te indica qué accesorios removibles debés sacarte.</p></details>
</div></div></section>'''


ODONTO = f'''<section class="od-h"><img class="od-i" src="../img/odonto-1400.webp" srcset="../img/odonto-800.webp 800w,../img/odonto-1400.webp 1400w,../img/odonto-2000.webp 2000w" sizes="100vw" width="2000" height="1334" alt="Odontóloga mostrando un modelo dental a su paciente" fetchpriority="high">
<div class="od-t nx-w"><p class="od-k">Radiología para odontólogos · Montevideo</p><h1>Estudios de calidad para garantizar un buen diagnóstico</h1>
<div class="nx-ctas"><a class="nx-btn od-b1" href="{WA_OD}" target="_blank" rel="noopener">{ICON['wa']}Enviar un paciente</a><a class="nx-btn od-b2" href="tel:+59894056919">Llamar 094 056 919</a></div></div></section>
<section class="od-st"><div class="nx-w"><div><svg viewBox="0 0 24 24"><path d="M14 3H6v18h12V7zM14 3v4h4M9 13h6M9 17h4"/></svg><p><b>En el día</b><span>estudio digital</span></p></div><div><svg viewBox="0 0 24 24"><path d="M3 5h18v16H3zM3 10h18M8 3v4M16 3v4"/></svg><p><b>Lun a sáb</b><span>con o sin hora</span></p></div><div><svg viewBox="0 0 24 24"><path d="M2 5h20v14H2zM2 10h20M6 15h4"/></svg><p><b>Hasta 6 cuotas</b><span>para tu paciente</span></p></div><div><svg viewBox="0 0 24 24"><path d="M4 7h16v10H4zM8 21h8M12 17v4"/></svg><p><b>Eagle</b><span>de Dabi Atlante</span></p></div></div></section>
<section class="nx-sec oq-s"><div class="nx-w"><span class="nx-k">Calidad de imagen</span><h2 class="nx-h2 rv">La nitidez que necesitás para diagnosticar</h2><p class="nx-sub rv">Ejemplos reales tomados con equipos Eagle de Dabi Atlante, la misma línea que usamos en Nexora.</p>
<div class="oq-g"><figure class="oq-f rv"><img src="../img/rx-panoramica.webp" width="760" height="341" alt="Ejemplo de panorámica tomada con equipo Eagle" loading="lazy" decoding="async"><figcaption>Panorámica</figcaption></figure><figure class="oq-f rv"><img src="../img/rx-tele-lateral.webp" width="760" height="616" alt="Ejemplo de telerradiografía lateral tomada con equipo Eagle" loading="lazy" decoding="async"><figcaption>Telerradiografía lateral</figcaption></figure><figure class="oq-f rv"><img src="../img/rx-orto.webp" width="760" height="462" alt="Ejemplo de carpeta de ortodoncia tomada con equipo Eagle" loading="lazy" decoding="async"><figcaption>Carpeta de ortodoncia</figcaption></figure><figure class="oq-f rv"><img src="../img/rx-carpal.webp" width="760" height="601" alt="Ejemplo de carpal tomada con equipo Eagle" loading="lazy" decoding="async"><figcaption>Carpal</figcaption></figure></div></div></section>
<section class="nx-sec"><div class="nx-w"><span class="nx-k">Por qué trabajar con Nexora</span><h2 class="nx-h2 rv">Un laboratorio pensado para tu consultorio</h2>
<div class="nx-g2"><div class="nx-cd rv">{ic('archivo')}<h3>Estudio digital en el día</h3><p>Tu paciente se hace el estudio y lo recibe el mismo día en formato digital.</p></div>
<div class="nx-cd rv">{ic('diente')}<h3>Carpeta de ortodoncia</h3><p>Telerradiografía, cefalometría, mediciones y fotografía clínica, con o sin mediciones.</p></div>
<div class="nx-cd rv">{ic('cal')}<h3>Abrimos los sábados</h3><p>{HORARIO}, con hora o por orden de llegada.</p></div>
<div class="nx-cd rv">{ic('pago')}<h3>Facilidades para tu paciente</h3><p>Precios competitivos y pago en efectivo, transferencia, débito o crédito hasta en 6 cuotas.</p></div></div></div></section>
<section class="nx-sec cl"><div class="nx-w nx-g2" style="margin-top:0;align-items:center"><figure class="nx-eq od-scan rv" style="box-shadow:none"><img src="../img/equipo-nexora-768.webp" srcset="../img/equipo-nexora-480.webp 480w,../img/equipo-nexora-768.webp 768w" sizes="(max-width:860px) 92vw,540px" width="768" height="529" alt="Equipo Dabi Atlante con brazo cefalométrico en la sala de Nexora" loading="lazy"><figcaption>Nuestro equipo con brazo cefalométrico</figcaption></figure>
<div><span class="nx-k">Nuestro equipo</span><h2 class="nx-h2 rv">Eagle de Dabi Atlante</h2><p class="nx-sub">Un solo equipo para la panorámica y las telerradiografías que pide el ortodoncista.</p>
<ul class="nx-li"><li>Panorámica, bitewing, ATM y senos maxilares.</li><li>Telerradiografía lateral, frontal AP/PA, oblicua y carpal.</li><li>Programa Eagle Eye: elegí el mejor foco de la panorámica para ver con más detalle incisivos, caninos, ATM y conductos.</li></ul>
<div class="nx-ctas"><a class="nx-btn p" href="../estudios/">Ver ejemplos de cada estudio</a></div></div></div></section>
<section class="nx-sec os"><div class="nx-w"><span class="nx-k">Cómo derivar</span><h2 class="nx-h2 rv">Tres pasos, todo por WhatsApp</h2>
<ol class="nx-ps od-ps"><li class="rv"><b>Hacé el pedido</b><span>Escribinos por WhatsApp con el paciente y el estudio.</span></li>
<li class="rv"><b>Coordinamos con tu paciente</b><span>Le confirmamos precio y horario.</span></li>
<li class="rv"><b>Recibe el estudio</b><span>Entregamos el estudio en formato digital el mismo día.</span></li></ol></div></section>
<section class="nx-sec nx-an so-s" id="pedido"><div class="nx-w so-g"><div class="so-t rv"><span class="nx-k">Programa de odontólogos aliados</span><h2 class="nx-h2">Hazte socio de Nexora</h2>
<p class="nx-sub">Dejanos tus datos y te escribimos para coordinar cómo derivar a tus pacientes. Sin costo ni compromiso.</p>
</div>
<form class="nx-wz so-f rv" id="ped"><div class="wz-hd"><span class="wz-av">{ICON["wa"]}</span><span><b>Quiero ser socio</b><small><i></i>Te escribimos por WhatsApp</small></span></div>
<label class="wz-f"><span>Tu nombre</span><input name="od" required autocomplete="name" placeholder="Dr. / Dra."></label>
<label class="wz-f"><span>Consultorio o clínica</span><input name="co" autocomplete="organization" placeholder="Nombre del consultorio"></label>
<button class="nx-btn wz-go" type="submit">{ICON["wa"]}Hacerme socio</button><small class="wz-ok">🔒 Solo usamos tus datos para contactarte.</small></form></div></section>
'''

CONTACTO = f'''<section class="ct-h"><div class="nx-w"><span class="cm-ab"><span class="dot"></span><b>Lun a sáb</b></span><h1>Agendá tu radiografía</h1><p>Elegí el día y la hora, y te confirmamos el turno y el precio por WhatsApp.</p></div></section>
<section class="ct-s"><div class="nx-w ct-g"><div class="ct-fm">{wzform('wzc', True, True)}</div>
<div class="ct-in"><ul class="ct-l">
<li><i><svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg></i><span><small>WhatsApp y teléfono</small><a href="tel:+59894056919">094 056 919</a></span></li>
<li><i><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg></i><span><small>Correo</small><a href="mailto:nexoraimagen@gmail.com">nexoraimagen@gmail.com</a></span></li>
<li><i><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></i><span><small>Horario</small><b>Lun a vie 10 a 18 · Sáb 10 a 14</b></span></li>
<li><i><svg viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/></svg></i><span><small>Medios de pago</small><b>Efectivo, transferencia, débito y crédito hasta 6 cuotas</b></span></li>
<li><i><svg viewBox="0 0 24 24"><path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg></i><span><small>Dirección</small><b>Av. Rivera 3784, dentro de CIEL Clínicas</b></span></li></ul>
<div class="ct-m">{MAPF}</div><a class="nx-btn p" href="{MAPS}" target="_blank" rel="noopener">Cómo llegar</a></div></div></section>
'''

PRIV = '''<section class="nx-ph"><div class="nx-w"><h1>Aviso de privacidad</h1></div></section>
<section class="nx-sec"><div class="nx-w" style="max-width:760px;display:grid;gap:14px">
<p>Nexora Imagen (Av. Rivera 3784, dentro de CIEL Clínicas, Montevideo) trata los datos personales que nos compartís por WhatsApp, teléfono o correo solo para coordinar tus estudios, entregarte los resultados y responder tus consultas.</p>
<p>Los estudios y datos de salud se guardan con confidencialidad y solo se comparten con vos o con el profesional que nos indiqués.</p>
<p>Podés pedir el acceso, la corrección o la eliminación de tus datos escribiendo a nexoraimagen@gmail.com o al 094 056 919, de acuerdo con la Ley N.º 18.331 de Protección de Datos Personales.</p></div></section>'''

GRACIAS = f'''<section class="gr-s"><div class="nx-w gr-g">
<img class="gr-i" src="../img/hero-sonrisa-600.webp" width="600" height="686" alt="Paciente sonriendo junto a su odontólogo">
<div class="gr-b"><p class="gr-k">Nexora Imagen · Gracias por elegirnos</p>
<p class="gr-st"><span>✓</span>Mensaje listo</p>
<h1>¡Listo!</h1>
<p>Te abrimos WhatsApp con tu consulta escrita. Solo tocá <b>Enviar</b>.</p>
<ol class="gr-p"><li><i>1</i>Enviás el mensaje por WhatsApp.</li><li><i>2</i>Te respondemos con el precio y el horario.</li><li><i>3</i>Venís y te llevás tu estudio el mismo día.</li></ol>
<div class="nx-ctas"><a class="nx-btn p" id="grwa" href="{WA_GEN}">{ICON['wa']}¿No se abrió? Escribinos aquí</a><a class="nx-btn gr-m" href="{MAPS}" target="_blank" rel="noopener">Cómo llegar</a></div>
<a class="gr-v" href="../">← Volver al inicio</a></div></div></section>
<script>(function(){{var t=new URLSearchParams(location.search).get('t');var Q=new URLSearchParams(location.search);(window.dataLayer=window.dataLayer||[]).push({{event:'gracias_formulario',tipo:Q.get('k')||'pac'}});if(!t)return;var u='https://wa.me/{WA_NUM}?text='+encodeURIComponent(t);document.getElementById('grwa').href=u;setTimeout(function(){{location.href=u}},1500)}})()</script>'''

PAGES = [
 ('', '', 'Radiografía dental a precio accesible en Montevideo · Hasta 6 cuotas | Nexora Imagen', 'Radiografía dental de calidad, a precio accesible: ortopantomografía, telerradiografía y estudios de ortodoncia a precio accesible, hasta 6 cuotas y resultado en el día. Dentro de CIEL Clínicas, Montevideo.', INICIO, LD),
 ('estudios/', '../', 'Precio de ortopantomografía y estudios de ortodoncia en Montevideo | Nexora Imagen', 'Radiografías dentales en Montevideo: ortopantomografía, bitewing, ATM, senos maxilares, telerradiografía, carpal y carpeta de ortodoncia. Ejemplos, cómo prepararte y cuánto cuesta.', EST.pagina(WA_GEN, ICON['wa']).replace('<section class="nx-sec os">', PREP + FAQ + '<section class="nx-sec os">'), None),
 ('odontologos/', '../', 'Radiología odontológica para odontólogos en Montevideo | Nexora Imagen', 'Envía a tus pacientes por WhatsApp y recibe el estudio digital en el día. Carpeta de ortodoncia, panorámica y más.', ODONTO, None),
 ('contacto/', '../', 'Dónde hacer una radiografía dental en Montevideo | Nexora Imagen', 'Agendá tu radiografía dental por WhatsApp al 094 056 919. Av. Rivera 3784, dentro de CIEL Clínicas, Montevideo. Lunes a viernes de 10 a 18 h y sábados de 10 a 14 h.', CONTACTO, LD),
 ('gracias/', '../', 'Gracias · Nexora Imagen', 'Gracias por escribir a Nexora Imagen.', GRACIAS, None),
 ('privacidad/', '../', 'Aviso de privacidad · Nexora Imagen', 'Aviso de privacidad de Nexora Imagen.', PRIV, None),
]

if __name__ == '__main__':
    if os.path.isdir(OUT):
        for n in os.listdir(OUT):
            if n in ('.git', 'README.md', '_headers', '404.html', '_redirects'): continue
            p = os.path.join(OUT, n); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(OUT + '/fuentes', exist_ok=True)
    for w in (400, 600, 800):
        shutil.copy(f'package/files/plus-jakarta-sans-latin-{w}-normal.woff2', f'{OUT}/fuentes/j{w}.woff2')
    shutil.copytree('img', OUT + '/img')
    for slug, rel, title, desc, body, ld in PAGES:
        os.makedirs(OUT + '/' + slug, exist_ok=True)
        open(f'{OUT}/{slug}index.html', 'w', encoding='utf-8').write(page(slug, title, desc, body, slug, rel, ld))
    hoy = __import__('datetime').date.today().isoformat()
    urls = ''.join(f'<url><loc>{BASE}{s}</loc><lastmod>{hoy}</lastmod></url>' for s, *_ in PAGES if s not in ('gracias/',))
    open(f'{OUT}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    if INDEXAR:  # verificación de Search Console (no borrar)
        open(f'{OUT}/google48066b9d897b981b.html','w').write('google-site-verification: google48066b9d897b981b.html')
    open(f'{OUT}/robots.txt','w').write(('User-agent: *\nDisallow: /gracias/\nDisallow: /material-cliente/\n' if INDEXAR else 'User-agent: *\nDisallow: /\n') + f'Sitemap: {BASE}sitemap.xml\n')
    os.makedirs(f'{OUT}/.well-known', exist_ok=True)
    cat = {'entries':[{'identifier':'urn:air:nexora:'+(s.strip('/') or 'inicio'),'displayName':NOMBRES[s]+' · Nexora Imagen','type':'text/html','url':BASE+s,'description':d,'representativeQueries':q} for s,_,_,d,_,_ in PAGES if s not in ('gracias/','privacidad/') for q in [{'':['radiografía dental Montevideo','ortopantomografía Montevideo','centro de radiología dental'],'estudios/':['precio ortopantomografía Montevideo','telerradiografía','estudios de ortodoncia'],'odontologos/':['laboratorio radiológico para odontólogos Montevideo'],'contacto/':['dónde hacer una radiografía dental en Montevideo']}[s]]]}
    open(f'{OUT}/.well-known/ai-catalog.json','w').write(json.dumps(cat, ensure_ascii=False, indent=1))
    print('ok')
