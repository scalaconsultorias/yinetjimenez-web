# ── Estudio de mercado por ciudad (28-nov-2026). Se ejecuta antes de ciudades.py ──
# Población: INEGI, Censo 2020 (municipio).
# Negocios con internet: INEGI, Censos Económicos 2024 (unidades privadas que usaron internet / total, por estado):
#   Guanajuato 68 476 / 270 040 = 25 %; Querétaro 43 602 / 97 696 = 45 %; Aguascalientes 27 296 / 64 549 = 42 %.
# Uso de redes: GWI Q2 2025 vía We Are Social/Meltwater (usuarios de internet 16+ en México).
# Búsquedas: Planificador de Google Ads, nov 2026 (/mnt/project-files/web-yinet/palabras-clave/).
EDO_NET = {'Guanajuato': (25, 'solo 1 de cada 4'), 'Querétaro': (45, 'menos de la mitad'), 'Aguascalientes': (42, 'menos de la mitad')}
# slug: (habitantes, tamaño, (nivel de búsquedas 0-3, texto))
MERC = {
 'leon': (1721215, 'grande', (3, '“marketing digital”: de 100 a mil al mes')),
 'queretaro': (1049777, 'grande', (3, '“marketing digital”: de 100 a mil al mes')),
 'aguascalientes': (948990, 'grande', (2, 'cinco búsquedas de compra con el nombre de la ciudad')),
 'irapuato': (592953, 'media', (1, '“publicidad Irapuato”: de 10 a 100 al mes')),
 'celaya': (521169, 'media', (2, '“agencia de marketing Celaya” y cinco más con volumen')),
 'san-juan-del-rio': (297804, 'media', (0, 'casi nadie busca con el nombre de la ciudad')),
 'salamanca': (273417, 'media', (0, 'casi nadie busca con el nombre de la ciudad')),
 'san-miguel-de-allende': (174615, 'turistica', (2, '“publicidad San Miguel de Allende”: de 100 a mil al mes')),
 'salvatierra': (94126, 'chica', (0, 'casi nadie busca con el nombre de la ciudad')),
}
NIV = ['Muy pocas', 'Pocas', 'Medias', 'Muchas']
CHIP = {'si': 'Sí, prioridad', 'medio': 'Con medida', 'no': 'No por ahora'}

IC.update({
 'fb': '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
 'ig': '<rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/>',
 'tt': '<path d="M9 12a4 4 0 1 0 4 4V2a5 5 0 0 0 5 5"/>',
})

def canales(c):
    s = c['slug']; t = MERC[s][1]; bq = MERC[s][2][0]
    V = {}
    V['mapa'] = ('si', 'Lo primero que ve quien busca cerca. ' + ('Hay competencia: gana quien tiene más reseñas.' if t == 'grande' else 'Casi nadie lo cuida aquí: es fácil salir primero.'))
    V['wa'] = ('si', '9 de cada 10 lo usan y ahí se cierra la venta. Listas solo con permiso: el envío masivo bloquea tu número.')
    if t == 'grande':
        V['gads'] = ('si', 'Aquí sí te buscan con el nombre de la ciudad. El clic cuesta más: hay que medir cada peso.')
        V['fb'] = ('si', 'La red más usada del país. Público adulto que decide compras.')
        V['ig'] = ('si', 'Ciudad de moda, calzado y piel: el producto se vende con la vista.' if s == 'leon' else 'Ciudad grande: marcas, inmobiliarias y servicios premium.')
        V['tt'] = ('medio', 'Funciona para consumo si alguien graba cada semana. Para venderle a empresas, no.')
    elif t == 'turistica':
        V['gads'] = ('si', 'Muchas búsquedas y clic barato. Campañas también en inglés.')
        V['fb'] = ('medio', 'Para el público local. El turista te encuentra en Instagram y en Google.')
        V['ig'] = ('si', 'Bodas, hoteles y restaurantes se eligen por la foto.')
        V['tt'] = ('medio', 'Sirve para turismo y eventos, no para servicios a empresas.')
    else:
        V['gads'] = ('medio', 'Pocas búsquedas, pero de compra y con clic barato.') if bq >= 1 else ('no', 'Casi nadie busca con el nombre de la ciudad. Mejor el mapa y tu página.')
        V['fb'] = ('si', 'Aquí manda Facebook: público adulto, familiar y local.')
        V['ig'] = ('medio', 'Para el turismo de Pueblo Mágico y la comida.' if s == 'salvatierra' else 'Para marcas de consumo y público joven.')
        V['tt'] = ('medio', 'Solo si vendes al consumidor y alguien graba cada semana.')
    return [('pin', 'Perfil de Google', None) + V['mapa'], ('msg', 'WhatsApp', 91.4) + V['wa'], ('fb', 'Facebook', 92.4) + V['fb'],
            ('search', 'Google Ads', None) + V['gads'], ('ig', 'Instagram', 79.9) + V['ig'], ('tt', 'TikTok', 79.6) + V['tt']]

def fmt(n): return f'{n:,}'.replace(',', ' ')
def niveles(bq, cls='mklv'): return f'<span class="{cls}" aria-label="{NIV[bq]}">' + ''.join(f'<i class="{"on" if k <= bq else ""}"></i>' for k in range(4)) + '</span>'

def b_numeros(c):
    n = c['nom']; pob, t, (bq, bqt) = MERC[c['slug']]; pct, frase = EDO_NET[c['edo']]
    return (f'<section class="blk"><div class="blk-w"><p class="tag">Estudio de mercado · {n}</p><h2>{n}<br><span class="gt">en números.</span></h2><div class="kn">'
            f'<div class="kn-i">{svg("users","","1.6")}<b class="cntp" data-to="{pob}">{fmt(pob)}</b><span>habitantes en el municipio.</span></div>'
            f'<div class="kn-i" style="--i:1"><svg class="mkring" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="18"/><circle class="rg" cx="22" cy="22" r="18" pathLength="100" style="--p:{pct}"/></svg><b>{pct}%</b><span>de los negocios de {c["edo"]} usa internet: {frase}.</span></div>'
            f'<div class="kn-i" style="--i:2">{svg("search","","1.6")}<b>{NIV[bq]}</b>{niveles(bq)}<span>búsquedas de marketing en Google: {bqt}.</span></div>'
            '</div><p class="fnt">Fuentes: INEGI, Censo 2020 y Censos Económicos 2024. Planificador de Google Ads, noviembre de 2026.</p></div></section>')

def b_canales(c):
    n = c['nom']; filas = ''
    for k, (ic, nom, pct, v, txt) in enumerate(canales(c)):
        if pct: bar = f'<div class="cb"><i style="--w:{pct}%"></i></div><small>{str(pct).replace(".", ",")}% lo usa en México</small>'
        else: bar = '<div class="cb cb0"></div><small>{}</small>'.format('se busca todos los días' if ic == 'pin' else 'solo quien quiere comprar')
        filas += f'<li><div class="ch-n">{svg(ic,"","1.7")}<b>{nom}</b><em class="cp cp-{v}">{CHIP[v]}</em></div><div class="ch-b">{bar}</div><p>{txt}</p></li>'
    return (f'<section class="blk alt tech"><div class="blk-w"><p class="tag">Canales · {n}</p><h2>Qué sí vende<br><span class="gt">en {n}.</span></h2><ul class="chn">{filas}</ul>'
            '<p class="fnt">Uso de cada red: GWI, segundo trimestre de 2025, usuarios de internet de 16 años o más en México. La recomendación es mía, con estos datos y las búsquedas de la ciudad.</p></div></section>')

def comparativa(actual=None):
    mx = max(v[0] for v in MERC.values()); filas = ''
    for k, c in enumerate(sorted(CIUDADES_BAJIO, key=lambda c: -MERC[c['slug']][0])):
        pob, t, (bq, _) = MERC[c['slug']]
        cls = ' class="yo"' if actual is c else ''
        filas += f'<li{cls}><a href="{_url_c(c)}">{c["nom"]}</a><div class="cpb"><i style="--w:{pob/mx*100:.1f}%;--i:{k}"></i><span>{fmt(pob)}</span></div>{niveles(bq, "mklv mklv-s")}</li>'
    return f'<ul class="cmp"><li class="cmp-h"><span>Ciudad</span><span>Habitantes</span><span>Búsquedas</span></li>{filas}</ul>'

def b_comparativa(c):
    n = c['nom']
    return (f'<section class="blk"><div class="blk-w"><p class="tag">{n} frente al Bajío</p><h2>Cada ciudad<br><span class="gt">compra distinto.</span></h2>{comparativa(c)}'
            '<p class="fnt">Habitantes: INEGI, Censo 2020. Búsquedas de servicios de marketing con el nombre de la ciudad: Planificador de Google Ads, noviembre de 2026.</p></div></section>')

MERC_CSS = r'''
.fnt{font-size:12.5px;color:var(--muted);margin:22px 0 0;max-width:70ch;text-wrap:pretty}
.kn{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:34px}
.kn-i{background:#fff;border:1px solid var(--line);border-radius:24px;padding:26px 24px;display:flex;flex-direction:column;gap:10px;align-items:flex-start}
.kn-i>svg{width:30px;height:30px;color:var(--acc2)}
.kn-i>b{font:600 clamp(34px,4.2vw,48px)/1 "Inter Tight",sans-serif;letter-spacing:-.04em;color:var(--dark)}
.kn-i>span{font-size:15px;color:var(--muted);text-wrap:pretty}
.mkring{width:44px!important;height:44px!important;transform:rotate(-90deg)}
.mkring circle{fill:none;stroke:var(--line);stroke-width:6}
.mkring .rg{stroke:var(--acc2);stroke-linecap:round;stroke-dasharray:var(--p) 100;animation:rgd 1.6s ease-out both;animation-timeline:view();animation-range:entry 10% cover 35%}
@keyframes rgd{from{stroke-dasharray:0 100}}
.mklv{display:inline-flex;gap:5px;align-items:flex-end;height:22px}
.mklv i{width:9px;border-radius:3px;background:var(--line)}.mklv i:nth-child(1){height:30%}.mklv i:nth-child(2){height:55%}.mklv i:nth-child(3){height:80%}.mklv i:nth-child(4){height:100%}
.mklv i.on{background:linear-gradient(180deg,var(--acc),var(--acc2))}
.chn{list-style:none;margin:34px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.chn li{background:#fff;border:1px solid var(--line);border-radius:24px;padding:22px 22px 20px;display:flex;flex-direction:column;gap:12px}
.ch-n{display:flex;align-items:center;gap:12px;flex-wrap:wrap}.ch-n svg{width:24px;height:24px;color:var(--acc2);flex:none}
.ch-n b{font:600 19px "Inter Tight",sans-serif;letter-spacing:-.02em;flex:1;min-width:0}
.cp{font:500 12px "JetBrains Mono",monospace;font-style:normal;letter-spacing:.02em;padding:6px 10px;border-radius:999px;white-space:nowrap}
.cp.cp-si{background:var(--dark);color:#fff}.cp.cp-medio{background:var(--tint);color:var(--acc2);border:1px solid var(--line)}.cp.cp-no{background:#fff;color:var(--muted);border:1px dashed var(--line)}
.ch-b{display:flex;align-items:center;gap:12px}.ch-b small{font-size:12.5px;color:var(--muted);white-space:nowrap}
.cb{flex:1;height:8px;border-radius:99px;background:var(--tint);overflow:hidden}
.cb i{display:block;height:100%;width:var(--w);border-radius:99px;background:linear-gradient(90deg,var(--acc),var(--acc2));transform-origin:left;animation:cbg linear both;animation-timeline:view();animation-range:entry 5% cover 35%}
.cb0{background:repeating-linear-gradient(90deg,var(--line) 0 6px,transparent 6px 12px)}
@keyframes cbg{from{transform:scaleX(0)}}
.chn p{margin:0;font-size:15px;color:var(--muted);text-wrap:pretty}
.cmp{list-style:none;margin:34px 0 0;padding:0;display:flex;flex-direction:column;gap:6px}
.cmp li{display:grid;grid-template-columns:minmax(0,190px) minmax(0,1fr) 64px;gap:16px;align-items:center;padding:10px 14px;border-radius:14px}
.cmp li.yo{background:var(--tint);outline:1px solid var(--acc)}
.cmp a{color:var(--dark);text-decoration:none;font:600 16px "Inter Tight",sans-serif}.cmp li.yo a{color:var(--acc2)}.cmp a:hover{color:var(--acc2)}
.cmp-h span{font:500 11.5px "JetBrains Mono",monospace;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.cpb{display:flex;align-items:center;gap:10px;min-width:0}
.cpb i{display:block;height:12px;width:var(--w);border-radius:99px;background:var(--line);transform-origin:left;animation:cbg .9s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(var(--i)*.06s);animation-timeline:view();animation-range:entry 0% cover 30%}
.cmp li.yo .cpb i{background:linear-gradient(90deg,var(--acc),var(--acc2))}
.cpb span{font-size:13px;color:var(--muted);white-space:nowrap}
.mklv-s{height:18px}.mklv-s i{width:7px}
@media (max-width:860px){.kn{grid-template-columns:minmax(0,1fr)}.chn{grid-template-columns:minmax(0,1fr)}.cmp li{grid-template-columns:minmax(0,120px) minmax(0,1fr) 48px;gap:10px;padding:10px}.cmp a{font-size:14.5px}}
@media (max-width:480px){.cpb span{display:none}.ch-b small{white-space:normal}}
@media (prefers-reduced-motion:reduce){.cb i,.cpb i,.mkring .rg{animation:none}}
'''

# Fotos de cada ciudad (img/ciudad-<slug>.jpg, 1200x800). Wikimedia Commons (CC BY-SA, se acredita) y Unsplash (Querétaro).
FOTO_C = {
 'celaya': ('Templo del Carmen, Celaya', 'Juan Carlos Fonseca Mata', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/'),
 'queretaro': ('Acueducto de Querétaro', 'Unsplash', 'Licencia Unsplash', 'https://unsplash.com/license'),
 'leon': ('Arco de la Calzada, León', 'ProtoplasmaKid', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/'),
 'irapuato': ('Templos de San Francisco y la Tercera Orden, Irapuato', 'Juan Carlos Fonseca Mata', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/'),
 'salamanca': ('Jardín y templo en el centro de Salamanca', 'Juan Carlos Fonseca Mata', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/'),
 'salvatierra': ('Puente de Batanes, Salvatierra', 'Djraffa84', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0/'),
 'san-juan-del-rio': ('Puente de piedra, San Juan del Río', 'Neftsaenz', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/'),
 'san-miguel-de-allende': ('Parroquia de San Miguel Arcángel', 'Carlos Valenzuela', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/'),
 'aguascalientes': ('Catedral y Plaza de la Patria, Aguascalientes', 'Isacdaavid', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/'),
}
