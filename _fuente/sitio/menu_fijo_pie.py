#!/usr/bin/env python3
"""Menú siempre fijo + pie de página sencillo en todas las páginas.

Pedido de Yinet (29-nov-2026):
- El menú y el logo nunca se esconden: quedan fijos arriba (PC y celular).
  Arriba del todo se ven como siempre; al bajar, la barra toma un fondo
  blanco translúcido (estilo Apple) para que se lea sobre cualquier sección.
- Pie sencillo: logo con bajada, redes (Instagram, LinkedIn, YouTube) y la
  política de privacidad. Nada de listas de servicios.

Es idempotente: se puede correr las veces que haga falta, también después
de regenerar el sitio.  Uso:  python3 _fuente/sitio/menu_fijo_pie.py [raíz]
"""
import pathlib
import re
import sys

RAIZ = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2])

CSS = """<style id="menu-fijo-pie">
html{scroll-padding-top:84px}
@keyframes sube{from{transform:translateY(18px)}to{transform:none}}
.rv,.cd,.kp>div,.srcs>div{animation-name:sube !important;animation-range:entry 0% cover 18% !important}
.nav.sn{position:fixed;top:0;left:0;right:0;z-index:50;max-width:none;margin:0;padding-left:max(32px,calc((100% - 1200px)/2 + 32px));padding-right:max(32px,calc((100% - 1200px)/2 + 32px));transition:color .3s}
.nav.sn::before{content:"";position:absolute;inset:0;z-index:-1;background:rgba(255,255,255,.84);-webkit-backdrop-filter:saturate(180%) blur(18px);backdrop-filter:saturate(180%) blur(18px);border-bottom:1px solid rgba(0,0,0,.07);opacity:0;transition:opacity .3s;pointer-events:none}
.nav.sn.fx::before{opacity:1}
.nav.sn.fx,.nav.sn.fx .lw2,.nav.sn.fx .logo{color:#1D1D1F !important}
.nav.sn.fx .lt{color:#6E6E73 !important}
@media (max-width:860px){.nav.sn{padding-left:18px;padding-right:18px}.nav.sn.open::before{opacity:0}}
.foot.ft2{padding:56px 24px 28px}
.ft2-in{max-width:1136px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:28px;flex-wrap:wrap}
.ft2 .logo{text-decoration:none}
.ft2-b{max-width:1136px;margin:36px auto 0;padding-top:20px;border-top:1px solid rgba(255,255,255,.12);display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 20px;font-size:13.5px;color:rgba(255,255,255,.5)}
.ft2-b a{color:rgba(255,255,255,.62);text-decoration:none}
.ft2-b a:hover{color:#fff}
.ft2-l{display:flex;flex-wrap:wrap;gap:6px 20px}
@media (max-width:860px){.foot.ft2{padding:48px 18px 26px}.ft2-in{flex-direction:column;align-items:flex-start;gap:24px}.ft2-b{margin-top:28px}}
</style>"""

JS = """<script id="menu-fijo-js">(function(){var n=document.querySelector('.nav.sn');if(!n)return;function f(){n.classList.toggle('fx',(window.scrollY||0)>8)}f();addEventListener('scroll',f,{passive:true})})();</script>"""

IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/></svg>'
LI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/></svg>'
YT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 17a24.12 24.12 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.56 49.56 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.12 24.12 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.55 49.55 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3z"/></svg>'
CR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M14.83 14.83a4 4 0 1 1 0-5.66"/></svg>'

PIE = f"""<footer class="foot ft2">
<div class="ft2-in">
<a href="/" class="logo" aria-label="Yinet Jiménez, consultora en ventas y marketing"><span class="lw2">yinet jiménez<i>.</i></span><small class="lt">Consultora en ventas y marketing</small></a>
<div class="soc"><a href="https://www.instagram.com/yinetjimenezh/" target="_blank" rel="noopener" aria-label="Instagram" title="Instagram">{IG}</a><a href="https://www.linkedin.com/in/yinetjimenezconsultora/" target="_blank" rel="noopener" aria-label="LinkedIn" title="LinkedIn">{LI}</a><a href="https://www.youtube.com/@yinet.jimenez" target="_blank" rel="noopener" aria-label="YouTube" title="YouTube">{YT}</a></div>
</div>
<div class="ft2-b"><span class="copy">{CR}2026 Yinet Jiménez</span><span class="ft2-l"><a href="/politica-de-privacidad">Política de privacidad</a><a href="/terminos-y-condiciones">Términos y condiciones</a></span></div>
</footer>"""

RE_PIE = re.compile(r'<footer class="foot[^"]*">.*?</footer>', re.S)
RE_CSS = re.compile(r'<style id="menu-fijo-pie">.*?</style>\n?', re.S)
RE_JS = re.compile(r'<script id="menu-fijo-js">.*?</script>\n?', re.S)


def procesar(p: pathlib.Path) -> bool:
    t = p.read_text(encoding="utf-8")
    if 'class="nav sn"' not in t and 'class="foot' not in t:
        return False
    o = t
    t = RE_PIE.sub(lambda m: PIE, t)
    t = RE_CSS.sub("", t)
    t = RE_JS.sub("", t)
    t = t.replace("</head>", CSS + "\n</head>", 1)
    if 'class="nav sn"' in t:
        t = t.replace("</body>", JS + "\n</body>", 1)
    if t != o:
        p.write_text(t, encoding="utf-8")
        return True
    return False


if __name__ == "__main__":
    n = sum(procesar(p) for p in sorted(RAIZ.glob("*.html")))
    print(f"menu_fijo_pie: {n} páginas actualizadas en {RAIZ}")
