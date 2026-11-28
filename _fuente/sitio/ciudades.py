# Páginas locales: una por ciudad del Bajío + página del Bajío (nov 2026).
# Las páginas de servicios siguen sin ciudades; la búsqueda local entra por aquí.
# Se ejecuta después de sitio.py (usa top, pagina2, ic, faq_html, b_cierre, card, arts).

CIUDADES_BAJIO = [
 dict(slug='celaya', nom='Celaya', edo='Guanajuato',
  intro='Celaya es el cruce de caminos del Bajío: industria, campo y comercio en la misma ciudad. Aquí casi nadie busca una agencia más. Buscan a alguien que convierta la publicidad en ventas.',
  rubros=[('flow', 'Industria y proveedores', 'Empresas que venden a otras empresas del corredor industrial y necesitan prospectos calificados, no likes.'),
          ('bag', 'Comercio local', 'Tiendas, distribuidoras y negocios de la ciudad que compiten por el mismo cliente cada día.'),
          ('trend', 'Agroindustria', 'Marcas del campo y de la cajeta que quieren vender fuera de Celaya y dentro de internet.')],
  kws=['agencia de marketing Celaya', 'marketing digital Celaya', 'publicidad Celaya', 'agencia de publicidad Celaya', 'páginas web Celaya', 'CRM Celaya', 'automatización Celaya'],
  faq=[('¿Trabajas con empresas de Celaya?', 'Sí. Dirijo el marketing y las ventas de empresas de Celaya y del resto del Bajío. Las reuniones son en línea y el trabajo se mide con tus números, no con la distancia.'),
       ('¿Cuánto cuesta anunciarse en Google en Celaya?', 'Menos que en Querétaro o León: hay menos anunciantes peleando por las mismas búsquedas. En el diagnóstico te digo cuánto necesitas al mes para que la campaña aprenda y sea rentable.'),
       ('¿Qué conviene más en Celaya: Google o Meta?', 'Depende de si tu cliente te busca o hay que encontrarlo. Si te buscan, Google. Si no saben que existes, Meta. Casi siempre, los dos bien conectados.'),
       ('¿Haces páginas web para negocios de Celaya?', 'Sí. Páginas que cargan rápido, se ven bien en el celular y están hechas para que te escriban, no para decorar.')]),
 dict(slug='queretaro', nom='Querétaro', edo='Querétaro',
  intro='Querétaro crece rápido y la competencia digital también: es la ciudad del Bajío donde más cuesta cada clic. Aquí gana quien sabe cuánto puede pagar por un cliente y lo controla cada semana.',
  rubros=[('zap', 'Industria y aeroespacial', 'Proveedores y empresas de parques industriales que venden contratos grandes con ciclos largos.'),
          ('users', 'Servicios profesionales', 'Despachos, clínicas, inmobiliarias y consultorías que necesitan citas, no seguidores.'),
          ('cart', 'Comercio y tiendas online', 'Marcas que ya venden en la ciudad y quieren escalar en internet sin perder margen.')],
  kws=['marketing digital Querétaro', 'agencia de marketing Querétaro', 'agencia de publicidad Querétaro', 'páginas web Querétaro', 'desarrollo web Querétaro', 'inteligencia artificial Querétaro', 'CRM Querétaro'],
  faq=[('¿Trabajas con empresas de Querétaro?', 'Sí. Querétaro es uno de los mercados donde más trabajo en México. Reuniones en línea, tablero de números compartido y seguimiento cada semana.'),
       ('¿Por qué el clic es tan caro en Querétaro?', 'Porque hay muchas empresas y agencias pujando por las mismas palabras. Por eso no compro búsquedas genéricas: busco las que contratan y bloqueo a curiosos y a quien busca trabajo.'),
       ('¿Haces CRM y automatización para empresas de Querétaro?', 'Sí. Ordeno el seguimiento de cada consulta en un CRM, con avisos y tareas, para que ningún cliente se enfríe.'),
       ('¿Usas inteligencia artificial en los negocios que diriges?', 'Sí, aplicada a la administración: tableros, reportes, respuestas y tareas que antes se hacían a mano.')]),
 dict(slug='leon', nom='León', edo='Guanajuato',
  intro='León es la ciudad más grande de Guanajuato y la capital del calzado y la piel. Fabricantes, mayoristas y comercios que venden todos los días y que ya no pueden depender solo de las ferias.',
  rubros=[('bag', 'Calzado, piel y moda', 'Fábricas y marcas que quieren vender directo al cliente final y a mayoristas de todo el país.'),
          ('cart', 'Tiendas online', 'Catálogos que pasan del WhatsApp a una tienda en Shopify con Google y Meta trabajando.'),
          ('users', 'Servicios y salud', 'Consultorios, clínicas y despachos que necesitan la agenda llena.')],
  kws=['marketing digital en León', 'agencia de marketing León', 'agencia de publicidad León', 'páginas web León Guanajuato', 'diseño web León', 'ecommerce León', 'CRM León'],
  faq=[('¿Trabajas con fabricantes de calzado de León?', 'Sí. Armo la venta en línea completa: tienda, anuncios, atención por WhatsApp y números de cada canal, para vender directo y a mayoristas.'),
       ('¿Me conviene una tienda online o vender por WhatsApp?', 'Las dos, conectadas. La tienda da confianza y cobra sola; WhatsApp cierra a quien tiene dudas. Te digo cuál priorizar según tu ticket.'),
       ('¿Cuánto tarda en verse resultados?', 'Las primeras consultas llegan en días si el negocio está listo para atenderlas. La optimización real se ve entre el primer y el tercer mes.'),
       ('¿Trabajas en línea o presencial?', 'En línea, con reuniones por videollamada y un tablero que ves cuando quieras.')]),
 dict(slug='irapuato', nom='Irapuato', edo='Guanajuato', title='Publicidad en Irapuato y marketing digital que vende | Yinet Jiménez',
  intro='Irapuato es tierra de fresa, agroindustria y parques industriales. Empresas que producen bien, pero que todavía venden como hace diez años: por recomendación y con suerte.',
  rubros=[('trend', 'Agroindustria y exportación', 'Productores y empacadoras que buscan compradores nuevos en México y fuera.'),
          ('flow', 'Proveedores industriales', 'Empresas que venden a plantas del corredor y necesitan prospección con criterio.'),
          ('bag', 'Comercio y servicios', 'Negocios de la ciudad que quieren aparecer primero cuando alguien los busca en Google.')],
  kws=['marketing digital Irapuato', 'agencia de marketing Irapuato', 'publicidad Irapuato', 'páginas web Irapuato'],
  faq=[('¿Trabajas con empresas de Irapuato?', 'Sí. Dirijo publicidad, ventas y números para empresas de todo el Bajío, Irapuato incluido. Todo en línea y medido.'),
       ('¿El marketing digital sirve para vender a otras empresas?', 'Sí, si se hace con método: LinkedIn, Google y una página que filtre. El objetivo son reuniones con quien decide, no visitas.'),
       ('¿Qué necesito para empezar?', 'Un diagnóstico de 30 minutos. Reviso tus números y tus canales y te digo dónde se pierde la venta.'),
       ('¿Haces páginas web para negocios de Irapuato?', 'Sí. Rápidas, pensadas para el celular y hechas para que te escriban.')]),
 dict(slug='salamanca', nom='Salamanca', edo='Guanajuato',
  intro='Salamanca vive de la industria: energía, petroquímica y automotriz. Alrededor hay cientos de proveedores y servicios que compiten por contratos y por clientes locales.',
  rubros=[('shield', 'Proveedores industriales', 'Mantenimiento, seguridad, logística y servicios técnicos que venden a plantas grandes.'),
          ('users', 'Servicios para familias', 'Escuelas, clínicas y comercios que atienden a quien trabaja en la industria.'),
          ('search', 'Negocios que quieren aparecer', 'Empresas que todavía no salen en Google cuando alguien de Salamanca las busca.')],
  kws=['marketing digital Salamanca', 'agencia de marketing Salamanca', 'publicidad Salamanca Guanajuato', 'páginas web Salamanca'],
  faq=[('¿Trabajas con empresas de Salamanca?', 'Sí. Trabajo en línea con empresas de todo el Bajío. Lo que importa es que tus números mejoren, no dónde estemos.'),
       ('¿Cómo consigue clientes un proveedor industrial?', 'Con una página que explique qué resuelves, campañas que lleguen a quien compra y un seguimiento ordenado en un CRM. Cada contacto, medido.'),
       ('¿Cuánto debería invertir en publicidad?', 'Depende de cuánto vale un cliente para ti. En el diagnóstico calculamos cuánto puedes pagar por cada uno sin perder dinero.'),
       ('¿También haces el perfil de Google de mi negocio?', 'Sí. Es lo primero que ve quien te busca en el mapa, y bien hecho trae llamadas sin pagar clics.')]),
 dict(slug='salvatierra', nom='Salvatierra', edo='Guanajuato',
  intro='Salvatierra es Pueblo Mágico y una de las ciudades con más historia de Guanajuato, con título de ciudad desde 1644. Campo, comercio y turismo que pueden vender a todo el Bajío desde aquí.',
  rubros=[('bag', 'Comercio regional', 'Negocios que atienden a Salvatierra y a los municipios vecinos y quieren que los encuentren primero.'),
          ('spark', 'Turismo y Pueblo Mágico', 'Hoteles, restaurantes y experiencias que necesitan reservas, no solo fotos bonitas.'),
          ('trend', 'Campo y productores', 'Productores que quieren vender directo, sin depender de intermediarios.')],
  kws=['marketing digital Salvatierra', 'publicidad Salvatierra Guanajuato', 'páginas web Salvatierra'],
  faq=[('¿Trabajas con negocios de Salvatierra?', 'Sí. Un negocio de Salvatierra puede vender a todo el Bajío y al país si su publicidad y su atención están bien hechas. Eso es lo que dirijo.'),
       ('¿Vale la pena el marketing digital en una ciudad pequeña?', 'Sí, porque hay menos competencia: con poca inversión puedes ser el primero en Google y en el mapa. Lo importante es medir cada cliente.'),
       ('¿Cómo atraigo turistas a mi negocio?', 'Con tu perfil de Google bien hecho, reseñas, una página rápida y anuncios frente a quien planea su viaje al Bajío.'),
       ('¿Qué necesito para empezar?', 'Un diagnóstico sin compromiso. Te digo qué haría yo con tu negocio, tu presupuesto y tu ciudad.')]),
 dict(slug='san-juan-del-rio', nom='San Juan del Río', edo='Querétaro',
  intro='San Juan del Río está en el corredor entre Querétaro y la Ciudad de México: manufactura, logística y comercio que atienden a dos mercados enormes a la vez.',
  rubros=[('flow', 'Manufactura y logística', 'Empresas que venden a otras empresas y necesitan prospectos con presupuesto.'),
          ('bag', 'Comercio y servicios', 'Negocios locales que compiten con las cadenas y necesitan que los elijan a ellos.'),
          ('spark', 'Turismo de fin de semana', 'Restaurantes, hoteles y experiencias para quien viene de Querétaro y de la capital.')],
  kws=['marketing digital San Juan del Río', 'agencia de marketing San Juan del Río', 'publicidad San Juan del Río', 'páginas web San Juan del Río'],
  faq=[('¿Trabajas con empresas de San Juan del Río?', 'Sí. Trabajo en línea con empresas del corredor Querétaro–Ciudad de México y de todo el Bajío.'),
       ('¿Puedo anunciarme en Querétaro y en la Ciudad de México a la vez?', 'Sí. Se separa una campaña por ciudad para controlar cuánto cuesta cada cliente en cada mercado.'),
       ('¿Qué incluye tu servicio?', 'Publicidad, atención y seguimiento de cada consulta, entrenamiento del equipo de ventas y un tablero con tus números.'),
       ('¿Cuánto tarda en verse resultados?', 'Las primeras consultas llegan en días. La optimización real se ve entre el primer y el tercer mes.')]),
 dict(slug='san-miguel-de-allende', nom='San Miguel de Allende', edo='Guanajuato', title='Publicidad en San Miguel de Allende y marketing digital | Yinet Jiménez',
  intro='San Miguel de Allende recibe visitantes de todo el mundo: hoteles, restaurantes, bodas y bienes raíces que venden a clientes mexicanos y extranjeros, muchas veces en dos idiomas.',
  rubros=[('cal', 'Hoteles y bodas', 'Venues, planners y hoteles que necesitan reservas y cotizaciones, no solo seguidores.'),
          ('msg', 'Clientes en dos idiomas', 'Páginas y anuncios en español e inglés para quien llega de Estados Unidos y Canadá.'),
          ('dollar', 'Bienes raíces', 'Inmobiliarias que necesitan compradores calificados, con seguimiento ordenado en un CRM.')],
  kws=['marketing digital San Miguel de Allende', 'agencia de marketing San Miguel de Allende', 'páginas web San Miguel de Allende', 'publicidad San Miguel de Allende'],
  faq=[('¿Trabajas con negocios de San Miguel de Allende?', 'Sí. Dirijo publicidad y ventas para negocios que venden a clientes nacionales y extranjeros, con campañas separadas por país e idioma.'),
       ('¿Haces páginas bilingües?', 'Sí. Páginas en español e inglés, rápidas y pensadas para que el visitante reserve o cotice desde el celular.'),
       ('¿Cómo vendo a turistas antes de que lleguen?', 'Con anuncios frente a quien ya planea su viaje, tu perfil de Google con reseñas y una página que cierre la reserva.'),
       ('¿Qué necesito para empezar?', 'Un diagnóstico sin compromiso. Reviso tus canales y te digo dónde se pierde la venta.')]),
 dict(slug='aguascalientes', nom='Aguascalientes', edo='Aguascalientes', title='Agencia de marketing y publicidad en Aguascalientes | Yinet Jiménez',
  intro='Aguascalientes combina industria automotriz, comercio fuerte y una de las ferias más grandes del país. Empresas ordenadas que quieren crecer con números claros.',
  rubros=[('zap', 'Industria y automotriz', 'Proveedores y empresas de servicios que venden a plantas y parques industriales.'),
          ('bag', 'Comercio y franquicias', 'Negocios con varias sucursales que necesitan medir qué vende cada una.'),
          ('users', 'Servicios profesionales', 'Clínicas, despachos y escuelas que necesitan citas e inscripciones cada mes.')],
  kws=['marketing digital Aguascalientes', 'agencia de marketing Aguascalientes', 'publicidad Aguascalientes', 'páginas web Aguascalientes'],
  faq=[('¿Trabajas con empresas de Aguascalientes?', 'Sí. Trabajo en línea con empresas de todo el Bajío. Lo que se mide son tus ventas.'),
       ('¿Puedo medir qué sucursal vende más con la publicidad?', 'Sí. Se separan campañas, se marca el origen de cada cliente y lo ves en un tablero por sucursal.'),
       ('¿Haces administración y control financiero?', 'Sí. Ordeno flujo de caja, gastos y metas en un sistema con IA aplicada a la administración.'),
       ('¿Qué necesito para empezar?', 'Un diagnóstico sin compromiso. Te digo qué haría yo con tus números y tu presupuesto.')]),
]

SRV_LOCAL = [('search', 'Google Ads', 'Apareces cuando te buscan, solo frente a quien quiere contratar.', 'experta-google-ads'),
             ('mega', 'Meta Ads', 'Te ven en Instagram y Facebook antes de buscarte.', 'experta-meta-ads'),
             ('users', 'Ventas y CRM', 'Cada consulta con respuesta, seguimiento y cierre.', 'consultoria-de-ventas'),
             ('monitor', 'Páginas web', 'Rápidas, en el celular y hechas para que te escriban.', 'paginas-web'),
             ('chart', 'IA y administración', 'Tus números en un tablero: ventas, gastos y flujo de caja.', 'consultora-ia-empresas'),
             ('target', 'Posicionamiento en Google', 'Que te encuentren sin pagar cada clic.', 'posicionamiento-seo')]
METODO = [('Atraer', 'Publicidad y otras estrategias frente a quien ya quiere comprar.'), ('Nutrir', 'Contenido y respuestas que generan confianza.'),
          ('Cerrar', 'Un equipo que da seguimiento y cierra.'), ('Remarketing', 'Volver a vender a quien ya te conoce.'), ('Medir', 'Cada venta, de dónde vino y cuánto costó.')]
POST_CIUDAD = {'celaya': 'marketing-digital-en-celaya'}

def _url_c(c): return f'marketing-digital-{c["slug"]}.html'

def pag_ciudad(c):
    n = c['nom']
    btn = '<div class="hero-b in d3" style="margin-top:30px"><a href="#solicitud" class="btn btn-a">Solicitar diagnóstico</a></div>'
    x = top(f'Bajío · {c["edo"]}', f'Marketing digital en {n}', 'que termina en ventas.', c['intro'], extra=btn)
    x += f'<section class="blk"><div class="blk-w"><p class="tag">{n}</p><h2>Así se vende<br><span class="gt">en {n}.</span></h2><div class="g3">' + ''.join(
        f'<div class="it rv">{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in c['rubros']) + '</div></div></section>'
    x += f'<section class="blk alt tech"><div class="blk-w"><p class="tag">Lo que dirijo</p><h2>Una consultora,<br><span class="gt">no cinco proveedores.</span></h2><p class="sub">Para empresas de {n} que quieren que la publicidad, la atención y los números trabajen juntos. <b class="sb">Yo dirijo. Mi equipo ejecuta. Tu empresa vende.</b></p><div class="g3">' + ''.join(
        f'<a class="card rv" href="{s}.html"><small>Servicio</small><h3>{k}</h3><p>{d}</p><em>Ver servicio →</em></a>' for i, k, d, s in SRV_LOCAL) + '</div></div></section>'
    x += '<section class="blk"><div class="blk-w"><p class="tag">Mi método</p><h2>Cinco pasos.<br><span class="gt">Siempre en este orden.</span></h2><div class="g3">' + ''.join(
        f'<div class="it rv"><span class="tag">{k + 1}</span><h3 style="margin-top:0">{t}</h3><p>{d}</p></div>' for k, (t, d) in enumerate(METODO)) + '</div>'
    x += '<div class="a-num" style="margin-top:40px"><div><b>hasta 9,63x</b><span>retorno en publicidad en cuentas que dirijo</span></div><div><b>6</b><span>países con empresas que dirijo</span></div><div><b>+10</b><span>años en publicidad y ventas</span></div></div></div></section>'
    x += f'<section class="blk alt"><div class="blk-w"><p class="tag">Preguntas frecuentes</p><h2>Lo que me preguntan<br><span class="gt">en {n}.</span></h2>' + faq_html(c['faq']) + '</div></section>'
    post = POST_CIUDAD.get(c['slug'])
    otras = ''.join(f'<a href="{_url_c(o)}">{o["nom"]}</a>' for o in CIUDADES_BAJIO if o is not c)
    x += '<section class="blk"><div class="blk-w">'
    if post:
        a = next((b for b in arts if b['slug'] == post), None)
        if a: x += f'<p class="tag">Del blog</p><div class="cards" style="margin-bottom:56px">{card(a)}</div>'
    x += f'<p class="tag">También trabajo en</p><div class="ciu">{otras}<a href="marketing-digital-bajio.html">Todo el Bajío →</a></div></div></section>'
    x += b_cierre(None, None)
    title = c.get('title') or f'Marketing digital en {n}: publicidad y ventas | Yinet Jiménez'
    desc = f'Marketing digital en {n}, {c["edo"]}: Google Ads, Meta Ads, ventas, páginas web e IA aplicada a negocios, dirigidos para que tu empresa venda más. Solicita tu diagnóstico.'
    return pagina2('marketing-digital-' + c['slug'], title, desc, x).replace('</style>', CIU_CSS + '</style>', 1)

CIU_CSS = '.ciu{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}.ciu a{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border:1px solid var(--rule);border-radius:999px;text-decoration:none;color:var(--ink);font-weight:600;font-size:15.5px;background:#fff}.ciu a:hover{border-color:var(--acc2);color:var(--acc2)}'

for c in CIUDADES_BAJIO:
    open(OUT + 'marketing-digital-' + c['slug'] + '.html', 'w').write(pag_ciudad(c))

# página del Bajío
bj = top('Bajío', 'Marketing digital en el Bajío', 'ciudad por ciudad.', 'El Bajío es uno de los polos comerciales e industriales más fuertes de México. Cada ciudad compra distinto, así que cada una tiene su estrategia. <b class="sb">Sin ventas no hay negocio.</b>', centro=True,
         extra='<a href="#solicitud" class="btn btn-a big-a in d3">Solicitar diagnóstico</a>')
bj += '<section class="blk"><div class="blk-w"><div class="g3">' + ''.join(
    f'<a class="card rv" href="{_url_c(c)}"><small>{c["edo"]}</small><h3>{c["nom"]}</h3><p>{c["intro"].split(". ")[0]}.</p><em>Ver {c["nom"]} →</em></a>' for c in CIUDADES_BAJIO) + '</div></div></section>'
bj += b_cierre(None, None)
open(OUT + 'marketing-digital-bajio.html', 'w').write(pagina2('marketing-digital-bajio', 'Marketing digital en el Bajío: Querétaro, León, Celaya y más | Yinet Jiménez',
    'Marketing digital y ventas para empresas del Bajío: Querétaro, León, Celaya, Irapuato, Salamanca, Salvatierra, San Juan del Río, San Miguel de Allende y Aguascalientes.', bj))
print('ciudades ok', len(CIUDADES_BAJIO))
