for p in PAGINAS:
    open(OUT + p['slug'] + '.html', 'w').write(pagina(p))

# índice: mapa de páginas para Yinet
cards = ''
for p in PAGINAS:
    kws = mapa.get(p['slug'], [])[:8]
    chips = ''.join(f'<span>{k}</span>' for k in kws)
    cards += f'''<a class="pg" href="{p["slug"]}.html"><small>/{p["slug"]}</small><h3>{p["h1"][0]} <span class="gt">{p["h1"][1]}</span></h3><p>{p["intent"]}</p><div class="kw">{chips}</div><em>Ver página →</em></a>\n'''
IDX_CSS = '''
.hub{background:#fff;color:var(--ink);padding:56px 18px 96px}
.hub-w{max-width:1160px;margin:0 auto}
.hub h1{font-size:clamp(40px,6vw,80px);margin-top:28px}
.hub .sub{margin:18px 0 0;max-width:46ch;text-align:left}
.hub-g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:48px}
.pg{display:flex;flex-direction:column;gap:12px;text-decoration:none;color:inherit;background:var(--soft);border-radius:26px;padding:26px;transition:translate .4s,box-shadow .4s}
.pg:hover{translate:0 -4px;box-shadow:0 24px 48px -28px rgba(20,17,15,.35)}
.pg small{font-family:"JetBrains Mono",monospace;font-size:12px;color:var(--acc2);letter-spacing:.04em}
.ap .pg h3{font-family:"Inter Tight",sans-serif;font-size:clamp(24px,2.4vw,30px);font-weight:600;letter-spacing:-0.03em;line-height:1.1}
.pg p{font-size:16px;color:var(--muted)}
.kw{display:flex;flex-wrap:wrap;gap:6px}
.kw span{font-family:"JetBrains Mono",monospace;font-size:11.5px;background:#fff;border:1px solid var(--rule);border-radius:999px;padding:5px 10px;color:var(--ink)}
.pg em{font-style:normal;font-weight:600;color:var(--acc2);font-size:15px;margin-top:auto}
@media (max-width:734px){.hub-g{grid-template-columns:minmax(0,1fr)}.pg{padding:20px;border-radius:20px}}
'''
body = f'''
<section class="hub">
<div class="hub-w">
{nav.replace('href="index.html"', 'href="#"')}
<h1>Una página<br><span class="gt">por cada búsqueda.</span></h1>
<p class="sub">Ocho páginas para tus anuncios de Google, una por intención. Cada una repite lo que la persona escribió y la lleva al diagnóstico.</p>
<div class="hub-g">
{cards}</div>
<p class="src" style="text-align:left">Palabras con más volumen por página, de tus planes del Planificador de nov 2026 (Querétaro, León, Celaya y Uruguay). Agrega ?ciudad=queretaro, leon, celaya o uruguay al enlace del anuncio y la página muestra esa ciudad.</p>
</div>
</section>
'''
open(OUT + 'index.html', 'w').write(doc('Páginas para Google Ads | Yinet Jiménez', 'Mapa de las páginas de destino por palabra clave para las campañas de Google Ads de Yinet Jiménez.', body).replace('</style>', IDX_CSS + '</style>', 1))
print('ok', os.listdir(OUT))
