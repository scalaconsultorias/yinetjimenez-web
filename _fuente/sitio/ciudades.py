# Páginas locales: una por ciudad del Bajío + página del Bajío (nov 2026).
# Las páginas de servicios siguen sin ciudades; la búsqueda local entra por aquí.
# Se ejecuta después de sitio.py (usa top, pagina2, ic, faq_html, b_cierre, card, arts).

CIUDADES_BAJIO = [
 dict(slug='celaya', nom='Celaya', edo='Guanajuato',
  intro='Celaya es el cruce de caminos del Bajío: clínicas, escuelas, inmobiliarias y comercios que crecen junto con la ciudad. Aquí casi nadie busca una agencia más. Buscan a alguien que convierta la publicidad en ventas.',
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
  intro='León es la ciudad más grande de Guanajuato y la capital de la moda y el calzado. Tiendas, marcas, clínicas y despachos que venden todos los días y quieren vender más en línea.',
  rubros=[('bag', 'Calzado, piel y moda', 'Fábricas y marcas que quieren vender directo al cliente final y a mayoristas de todo el país.'),
          ('cart', 'Tiendas online', 'Catálogos que pasan del WhatsApp a una tienda en Shopify con Google y Meta trabajando.'),
          ('users', 'Servicios y salud', 'Consultorios, clínicas y despachos que necesitan la agenda llena.')],
  kws=['marketing digital en León', 'agencia de marketing León', 'agencia de publicidad León', 'páginas web León Guanajuato', 'diseño web León', 'ecommerce León', 'CRM León'],
  faq=[('¿Trabajas con tiendas de moda y calzado de León?', 'Sí. Armo la venta en línea completa: tienda, anuncios, atención por WhatsApp y números de cada canal, para vender directo al cliente final.'),
       ('¿Me conviene una tienda online o vender por WhatsApp?', 'Las dos, conectadas. La tienda da confianza y cobra sola; WhatsApp cierra a quien tiene dudas. Te digo cuál priorizar según tu ticket.'),
       ('¿Cuánto tarda en verse resultados?', 'Las primeras consultas llegan en días si el negocio está listo para atenderlas. La optimización real se ve entre el primer y el tercer mes.'),
       ('¿Trabajas en línea o presencial?', 'En línea, con reuniones por videollamada y un tablero que ves cuando quieras.')]),
 dict(slug='irapuato', nom='Irapuato', edo='Guanajuato', title='Publicidad en Irapuato y marketing digital que vende | Yinet Jiménez',
  intro='Irapuato crece rápido: clínicas, escuelas, inmobiliarias y comercios que todavía venden como hace diez años, por recomendación y con suerte.',
  rubros=[('trend', 'Agroindustria y exportación', 'Productores y empacadoras que buscan compradores nuevos en México y fuera.'),
          ('flow', 'Proveedores industriales', 'Empresas que venden a plantas del corredor y necesitan prospección con criterio.'),
          ('bag', 'Comercio y servicios', 'Negocios de la ciudad que quieren aparecer primero cuando alguien los busca en Google.')],
  kws=['marketing digital Irapuato', 'agencia de marketing Irapuato', 'publicidad Irapuato', 'páginas web Irapuato'],
  faq=[('¿Trabajas con empresas de Irapuato?', 'Sí. Dirijo publicidad, ventas y números para empresas de todo el Bajío, Irapuato incluido. Todo en línea y medido.'),
       ('¿El marketing digital sirve para una escuela o una clínica?', 'Sí, si se hace con método: Google, Meta y una página que filtre. El objetivo son inscripciones y citas, no likes.'),
       ('¿Qué necesito para empezar?', 'Un diagnóstico de 30 minutos. Reviso tus números y tus canales y te digo dónde se pierde la venta.'),
       ('¿Haces páginas web para negocios de Irapuato?', 'Sí. Rápidas, pensadas para el celular y hechas para que te escriban.')]),
 dict(slug='salamanca', nom='Salamanca', edo='Guanajuato',
  intro='Salamanca tiene clínicas, escuelas, despachos y comercios que compiten por los mismos clientes locales. Gana quien aparece primero y responde rápido.',
  rubros=[('shield', 'Proveedores industriales', 'Mantenimiento, seguridad, logística y servicios técnicos que venden a plantas grandes.'),
          ('users', 'Servicios para familias', 'Escuelas, clínicas y comercios que atienden a quien trabaja en la industria.'),
          ('search', 'Negocios que quieren aparecer', 'Empresas que todavía no salen en Google cuando alguien de Salamanca las busca.')],
  kws=['marketing digital Salamanca', 'agencia de marketing Salamanca', 'publicidad Salamanca Guanajuato', 'páginas web Salamanca'],
  faq=[('¿Trabajas con empresas de Salamanca?', 'Sí. Trabajo en línea con empresas de todo el Bajío. Lo que importa es que tus números mejoren, no dónde estemos.'),
       ('¿Cómo consigue clientes un despacho o una clínica?', 'Con el mapa de Google bien hecho, una página que explique qué resuelves, campañas frente a quien ya te busca y un seguimiento ordenado en un CRM. Cada contacto, medido.'),
       ('¿Cuánto debería invertir en publicidad?', 'Depende de cuánto vale un cliente para ti. En el diagnóstico calculamos cuánto puedes pagar por cada uno sin perder dinero.'),
       ('¿También haces el perfil de Google de mi negocio?', 'Sí. Es lo primero que ve quien te busca en el mapa, y bien hecho trae llamadas sin pagar clics.')]),
 dict(slug='salvatierra', nom='Salvatierra', edo='Guanajuato',
  intro='Salvatierra es Pueblo Mágico y una de las ciudades con más historia de Guanajuato. Restaurantes, hospedaje, eventos y comercio que pueden vender a todo el Bajío desde aquí.',
  rubros=[('bag', 'Comercio regional', 'Negocios que atienden a Salvatierra y a los municipios vecinos y quieren que los encuentren primero.'),
          ('spark', 'Turismo y Pueblo Mágico', 'Hoteles, restaurantes y experiencias que necesitan reservas, no solo fotos bonitas.'),
          ('trend', 'Campo y productores', 'Productores que quieren vender directo, sin depender de intermediarios.')],
  kws=['marketing digital Salvatierra', 'publicidad Salvatierra Guanajuato', 'páginas web Salvatierra'],
  faq=[('¿Trabajas con negocios de Salvatierra?', 'Sí. Un negocio de Salvatierra puede vender a todo el Bajío y al país si su publicidad y su atención están bien hechas. Eso es lo que dirijo.'),
       ('¿Vale la pena el marketing digital en una ciudad pequeña?', 'Sí, porque hay menos competencia: con poca inversión puedes ser el primero en Google y en el mapa. Lo importante es medir cada cliente.'),
       ('¿Cómo atraigo turistas a mi negocio?', 'Con tu perfil de Google bien hecho, reseñas, una página rápida y anuncios frente a quien planea su viaje al Bajío.'),
       ('¿Qué necesito para empezar?', 'Un diagnóstico sin compromiso. Te digo qué haría yo con tu negocio, tu presupuesto y tu ciudad.')]),
 dict(slug='san-juan-del-rio', nom='San Juan del Río', edo='Querétaro',
  intro='San Juan del Río está entre Querétaro y la Ciudad de México: clínicas, escuelas, inmobiliarias y hoteles que pueden atender a dos mercados enormes a la vez.',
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
  intro='Aguascalientes tiene comercio fuerte, escuelas, clínicas y despachos, y una de las ferias más grandes del país. Negocios ordenados que quieren crecer con números claros.',
  rubros=[('zap', 'Industria y automotriz', 'Proveedores y empresas de servicios que venden a plantas y parques industriales.'),
          ('bag', 'Comercio y franquicias', 'Negocios con varias sucursales que necesitan medir qué vende cada una.'),
          ('users', 'Servicios profesionales', 'Clínicas, despachos y escuelas que necesitan citas e inscripciones cada mes.')],
  kws=['marketing digital Aguascalientes', 'agencia de marketing Aguascalientes', 'publicidad Aguascalientes', 'páginas web Aguascalientes'],
  faq=[('¿Trabajas con empresas de Aguascalientes?', 'Sí. Trabajo en línea con empresas de todo el Bajío. Lo que se mide son tus ventas.'),
       ('¿Puedo medir qué sucursal vende más con la publicidad?', 'Sí. Se separan campañas, se marca el origen de cada cliente y lo ves en un tablero por sucursal.'),
       ('¿Haces administración y control financiero?', 'Sí. Ordeno flujo de caja, gastos y metas en un sistema con IA aplicada a la administración.'),
       ('¿Qué necesito para empezar?', 'Un diagnóstico sin compromiso. Te digo qué haría yo con tus números y tu presupuesto.')]),
]


EXTRA_C = {'celaya': ((20.52, -100.81), 'agencia de marketing celaya', [('steth', 'Clínicas'), ('graduation', 'Escuelas'), ('home', 'Inmobiliarias'), ('briefcase', 'Despachos'), ('cart', 'Tiendas online'), ('utensils', 'Restaurantes')]), 'queretaro': ((20.59, -100.39), 'marketing digital querétaro', [('home', 'Inmobiliarias'), ('steth', 'Clínicas'), ('graduation', 'Escuelas'), ('briefcase', 'Despachos'), ('cart', 'Tiendas online'), ('plane', 'Agencias de viajes')]), 'leon': ((21.12, -101.68), 'marketing digital en león', [('bag', 'Moda y calzado'), ('cart', 'Tiendas online'), ('steth', 'Clínicas'), ('graduation', 'Escuelas'), ('home', 'Inmobiliarias'), ('briefcase', 'Despachos')]), 'irapuato': ((20.68, -101.35), 'publicidad irapuato', [('steth', 'Clínicas'), ('graduation', 'Escuelas'), ('home', 'Inmobiliarias'), ('utensils', 'Restaurantes'), ('cart', 'Tiendas online'), ('briefcase', 'Despachos')]), 'salamanca': ((20.57, -101.19), 'publicidad salamanca', [('steth', 'Clínicas'), ('graduation', 'Escuelas'), ('briefcase', 'Despachos'), ('home', 'Inmobiliarias'), ('utensils', 'Restaurantes'), ('store', 'Comercio')]), 'salvatierra': ((20.21, -100.88), 'publicidad salvatierra', [('utensils', 'Restaurantes'), ('bed', 'Hospedaje'), ('camera', 'Bodas y eventos'), ('steth', 'Clínicas'), ('graduation', 'Escuelas'), ('store', 'Comercio')]), 'san-juan-del-rio': ((20.39, -99.99), 'publicidad san juan del río', [('steth', 'Clínicas'), ('graduation', 'Escuelas'), ('home', 'Inmobiliarias'), ('briefcase', 'Despachos'), ('utensils', 'Restaurantes'), ('bed', 'Hoteles')]), 'san-miguel-de-allende': ((20.91, -100.74), 'publicidad san miguel de allende', [('bed', 'Hoteles'), ('camera', 'Bodas y eventos'), ('utensils', 'Restaurantes'), ('home', 'Bienes raíces'), ('plane', 'Agencias de viajes'), ('steth', 'Clínicas')]), 'aguascalientes': ((21.88, -102.29), 'agencia de marketing aguascalientes', [('steth', 'Clínicas'), ('graduation', 'Escuelas'), ('home', 'Inmobiliarias'), ('briefcase', 'Despachos'), ('cart', 'Tiendas online'), ('utensils', 'Restaurantes')])}
for c in CIUDADES_BAJIO:
    c['geo'], c['busca'], c['negocios'] = EXTRA_C[c['slug']]

IC.update({
 'factory':'<path d="M2 20a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8l-7 5V8l-7 5V4a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M17 18h1"/><path d="M12 18h1"/><path d="M7 18h1"/>',
 'utensils':'<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/>',
 'truck':'<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
 'sprout':'<path d="M7 20h10"/><path d="M10 20c5.5-2.5.8-6.4 3-10"/><path d="M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4 0 5.5.8z"/><path d="M14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2z"/>',
 'home':'<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
 'graduation':'<path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
 'store':'<path d="m2 7 4.41-4.41A2 2 0 0 1 7.83 2h8.34a2 2 0 0 1 1.42.59L22 7"/><path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8"/><path d="M15 22v-4a2 2 0 0 0-2-2h-2a2 2 0 0 0-2 2v4"/><path d="M2 7h20"/>',
 'bed':'<path d="M2 4v16"/><path d="M2 8h18a2 2 0 0 1 2 2v10"/><path d="M2 17h20"/><path d="M6 8v9"/>',
 'footprints':'<path d="M4 16v-2.38C4 11.5 2.97 10.5 3 8c.03-2.72 1.49-6 4.5-6C9.37 2 10 3.8 10 5.5c0 3.11-2 5.66-2 8.68V16a2 2 0 1 1-4 0Z"/><path d="M20 20v-2.38c0-2.12 1.03-3.12 1-5.62-.03-2.72-1.49-6-4.5-6C14.63 6 14 7.8 14 9.5c0 3.11 2 5.66 2 8.68V20a2 2 0 1 0 4 0Z"/><path d="M16 17h4"/><path d="M4 13h4"/>',
 'plane':'<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
 'car':'<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/>',
 'briefcase':'<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/>',
 'camera':'<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>',
 'fuel':'<line x1="3" x2="15" y1="22" y2="22"/><line x1="4" x2="14" y1="9" y2="9"/><path d="M14 22V4a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v18"/><path d="M14 13h2a2 2 0 0 1 2 2v2a2 2 0 0 0 2 2a2 2 0 0 0 2-2V9.83a2 2 0 0 0-.59-1.42L18 5"/>',
 'landmark':'<line x1="3" x2="21" y1="22" y2="22"/><line x1="6" x2="6" y1="18" y2="11"/><line x1="10" x2="10" y1="18" y2="11"/><line x1="14" x2="14" y1="18" y2="11"/><line x1="18" x2="18" y1="18" y2="11"/><polygon points="12 2 20 7 4 7"/>',
 'wrench':'<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
 'pin':'<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
})
SRV_LOCAL = [('search', 'Google Ads', 'Apareces cuando te buscan, solo frente a quien quiere contratar.', 'experta-google-ads'),
             ('mega', 'Meta Ads', 'Te ven en Instagram y Facebook antes de buscarte.', 'experta-meta-ads'),
             ('users', 'Ventas y CRM', 'Cada consulta con respuesta, seguimiento y cierre.', 'consultoria-de-ventas'),
             ('monitor', 'Páginas web', 'Rápidas, en el celular y hechas para que te escriban.', 'paginas-web'),
             ('chart', 'IA y administración', 'Tus números en un tablero: ventas, gastos y flujo de caja.', 'consultora-ia-empresas'),
             ('target', 'Posicionamiento en Google', 'Que te encuentren sin pagar cada clic.', 'posicionamiento-seo')]
METODO = [('Atraer', 'Publicidad y otras estrategias frente a quien ya quiere comprar.'), ('Nutrir', 'Contenido y respuestas que generan confianza.'),
          ('Cerrar', 'Un equipo que da seguimiento y cierra.'), ('Remarketing', 'Volver a vender a quien ya te conoce.'), ('Medir', 'Cada venta, de dónde vino y cuánto costó.')]
POST_CIUDAD = {'celaya': 'marketing-digital-en-celaya', 'leon': 'marketing-digital-en-leon', 'queretaro': 'agencia-de-marketing-en-queretaro', 'aguascalientes': 'publicidad-en-aguascalientes', 'irapuato': 'publicidad-en-irapuato', 'salamanca': 'como-conseguir-clientes-en-salamanca', 'salvatierra': 'como-vender-mas-en-salvatierra', 'san-juan-del-rio': 'marketing-para-empresas-en-san-juan-del-rio', 'san-miguel-de-allende': 'publicidad-en-san-miguel-de-allende'}

def _url_c(c): return f'marketing-digital-{c["slug"]}.html'

DOMINIO = 'yinetjimenez.com'
def _xy(lat, lon): return round((lon + 102.45) / 2.6 * 500 + 40), round((22.0 - lat) / 1.9 * 330 + 45)

def mapa_bajio(actual):
    pts = {c['slug']: _xy(*c['geo']) for c in CIUDADES_BAJIO}
    ax, ay = pts[actual['slug']]
    rutas = ''.join(f'<line class="mr" x1="{ax}" y1="{ay}" x2="{x}" y2="{y}" style="--d:{k*0.12:.2f}s"/>' for k, (s, (x, y)) in enumerate(pts.items()) if s != actual['slug'])
    pun = ''
    for c in CIUDADES_BAJIO:
        x, y = pts[c['slug']]
        if c is actual: continue
        anchor = 'end' if c['slug'] in ('san-juan-del-rio', 'salamanca', 'irapuato') else 'start'
        dx = -9 if anchor == 'end' else 9
        pun += f'<a href="{_url_c(c)}"><circle class="mp" cx="{x}" cy="{y}" r="5"/><text x="{x+dx}" y="{y+4}" text-anchor="{anchor}">{c["nom"]}</text></a>'
    yo = f'<circle class="mh" cx="{ax}" cy="{ay}" r="16"/><circle class="mh m2" cx="{ax}" cy="{ay}" r="16"/><circle class="ma" cx="{ax}" cy="{ay}" r="8"/><text class="mt" x="{ax}" y="{ay-22}" text-anchor="middle">{actual["nom"]}</text>'
    return f'<svg class="mapa" viewBox="0 0 600 420" role="img" aria-label="Mapa del Bajío con {actual["nom"]} marcada"><defs><pattern id="mg" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="#F1E2D8" stroke-width="1"/></pattern></defs><rect x="1" y="1" width="598" height="418" rx="28" class="mf"/><rect x="1" y="1" width="598" height="418" rx="28" fill="url(#mg)"/>{rutas}{pun}{yo}</svg>'

EJ_BUSQ = {'celaya': ('dentista en celaya', 'Clínica dental en Celaya'),
 'queretaro': ('limpieza de oficinas querétaro', 'Limpieza de oficinas en Querétaro'),
 'leon': ('tienda de zapatos de piel león', 'Zapatos de piel en León'),
 'irapuato': ('escuela de inglés irapuato', 'Escuela de inglés en Irapuato'),
 'salamanca': ('despacho contable salamanca', 'Despacho contable en Salamanca'),
 'salvatierra': ('restaurante en salvatierra', 'Restaurante en el centro de Salvatierra'),
 'san-juan-del-rio': ('casas en venta san juan del río', 'Casas en venta en San Juan del Río'),
 'san-miguel-de-allende': ('salón para bodas san miguel de allende', 'Salón para bodas en San Miguel de Allende'),
 'aguascalientes': ('colegio privado aguascalientes', 'Colegio privado en Aguascalientes')}

def busqueda(c):
    q, t = EJ_BUSQ[c['slug']]
    return f'''<div class="gs rv" aria-hidden="true"><div class="gs-b">{svg("search","","2")}<span class="gs-t" style="--n:{len(q)}">{q}</span></div>
<div class="gs-r"><small>Patrocinado · tunegocio.mx</small><b>{t}</b><span>Cotiza hoy. Te respondemos el mismo día.</span></div>
<div class="gs-r g2"><small>Mapa · {c["nom"]}, {c["edo"]}</small><b>Tu negocio · {t.split(' en ')[0]}</b><span>★★★★★ · Abierto</span></div></div>'''

def _faq_ld(lst):
    import json as _j, re as _r
    t = lambda h: _r.sub(r'<[^>]+>', '', h)
    return '<script type="application/ld+json">' + _j.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': t(q), 'acceptedAnswer': {'@type': 'Answer', 'text': t(a)}} for q, a in lst]}, ensure_ascii=False) + '</script>'

def pag_ciudad(c):
    n = c['nom']
    btn = '<div class="hero-b in d3" style="margin-top:28px"><a href="#solicitud" class="btn btn-a">Solicitar diagnóstico</a></div>'
    corto = c['intro'].split('. ')[0] + '.'
    x = '<section class="top ct"><div class="halo" aria-hidden="true"></div><div class="ct-g">'
    x += f'<div><p class="crumb in d1"><i></i>Bajío · {c["edo"]}</p><h1 class="in d1">Marketing digital<br><span class="gt">en {n}.</span></h1><p class="sub in d2">{corto}</p>{btn}</div>'
    x += f'<div class="in d2">{mapa_bajio(c)}</div></div></section>'
    x += f'<section class="blk"><div class="blk-w ct-2"><div><p class="tag">Google · {n}</p><h2>Cuando buscan lo que vendes,<br><span class="gt">apareces tú.</span></h2><p class="sub" style="margin-top:14px">Así se ve tu negocio en Google cuando lo acompaño.</p></div>{busqueda(c)}</div></section>'
    x += b_numeros(c) + b_consumo(c) + b_temporadas(c) + b_canales(c) + b_comparativa(c)
    x += f'<section class="blk alt tech"><div class="blk-w"><p class="tag">{n}</p><h2>Negocios que acompaño<br><span class="gt">en {n}.</span></h2><div class="ng">' + ''.join(
        f'<div class="ng-i rv" style="--i:{k}">{svg(i,"","1.6")}<b>{t}</b></div>' for k, (i, t) in enumerate(c['negocios'])) + '</div></div></section>'
    x += '<section class="blk"><div class="blk-w"><p class="tag">Lo que hago</p><h2>Una consultora,<br><span class="gt">no cinco proveedores.</span></h2><div class="sv">' + ''.join(
        f'<a class="sv-i rv" href="{s}.html">{svg(i,"","1.6")}<b>{k}</b><span aria-hidden="true">→</span></a>' for i, k, d, s in SRV_LOCAL) + '</div></div></section>'
    x += '<section class="blk alt tech"><div class="blk-w"><p class="tag">Mi método</p><h2>Cinco pasos.<br><span class="gt">Siempre en orden.</span></h2><ol class="mt5">' + ''.join(
        f'<li class="rv" style="--i:{k}"><i>{k+1}</i><b>{t}</b></li>' for k, (t, d) in enumerate(METODO)) + '</ol></div></section>'
    x += '<section class="blk big-n"><div class="blk-w" style="text-align:center"><p class="tag">Resultados</p><p class="bn">hasta <b class="cnt9" data-to="12.3" data-fin="12,3">12,3</b>x</p><p class="sub" style="margin:8px auto 0">de retorno en publicidad en cuentas que acompaño.</p></div></section>'
    x += f'<section class="blk"><div class="blk-w"><p class="tag">Preguntas frecuentes</p><h2>Lo que me preguntan<br><span class="gt">en {n}.</span></h2>' + faq_html(CONSUMO[c['slug']]['faq']) + '</div></section>' + _faq_ld(CONSUMO[c['slug']]['faq'])
    post = POST_CIUDAD.get(c['slug'])
    otras = ''.join(f'<a href="{_url_c(o)}">{o["nom"]}</a>' for o in CIUDADES_BAJIO if o is not c)
    x += '<section class="blk alt"><div class="blk-w">'
    if post:
        a = next((b for b in arts if b['slug'] == post), None)
        if a: x += f'<p class="tag">Del blog</p><div class="cards" style="margin-bottom:56px">{card(a)}</div>'
    x += f'<p class="tag">También en</p><div class="ciu">{otras}<a href="marketing-digital-bajio.html">Todo el Bajío →</a></div></div></section>'
    x += b_cierre(None, None)
    title = c.get('title') or f'Marketing digital en {n}: publicidad y ventas | Yinet Jiménez'
    desc = f'Marketing digital en {n}, {c["edo"]}: Google Ads, Meta Ads, ventas, páginas web e IA aplicada a negocios, dirigidos para que tu empresa venda más. Solicita tu diagnóstico.'
    return pagina2('marketing-digital-' + c['slug'], title, desc, x).replace('</style>', CIU_CSS + MERC_CSS + CONS_CSS + '</style>', 1).replace('</body>', CNT_JS + '</body>', 1)

CIU_CSS = r'''
.ciu{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}.ciu a{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border:1px solid var(--line);border-radius:999px;text-decoration:none;color:var(--dark);font-weight:600;font-size:15.5px;background:#fff}.ciu a:hover{border-color:var(--acc2);color:var(--acc2)}
.ct-g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:40px;align-items:center;max-width:1160px;margin:0 auto;text-align:left}
.ct .sub{max-width:34ch;text-wrap:balance}
.mapa{width:100%;height:auto;display:block}
.mapa .mf{fill:#fff;stroke:var(--line)}
.mapa .mr{stroke:var(--acc);stroke-width:1.5;stroke-dasharray:4 6;opacity:.7;animation:mrd 1.6s ease-out both;animation-delay:var(--d)}
@keyframes mrd{from{stroke-dashoffset:200;opacity:0}to{stroke-dashoffset:0;opacity:.7}}
.mapa .mp{fill:#fff;stroke:var(--acc2);stroke-width:2}
.mapa a:hover .mp{fill:var(--acc2)}
.mapa text{font:500 16px Inter,sans-serif;fill:var(--muted)}
.mapa .mt{font:600 22px "Inter Tight",sans-serif;fill:var(--dark)}
.mapa .ma{fill:var(--acc2)}
.mapa .mh{fill:var(--acc2);opacity:.25;transform-box:fill-box;transform-origin:center;animation:mph 2.4s ease-out infinite}
.mapa .m2{animation-delay:1.2s}
@keyframes mph{from{transform:scale(.5);opacity:.35}to{transform:scale(2.6);opacity:0}}
.ct-2{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1fr);gap:40px;align-items:center}
.gs{background:#fff;border:1px solid var(--line);border-radius:28px;padding:22px;box-shadow:0 30px 60px -40px rgba(90,40,20,.35);display:flex;flex-direction:column;gap:12px}
.gs-b{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:999px;padding:14px 18px;font-size:17px;color:var(--dark)}
.gs-b svg{width:20px;height:20px;color:var(--muted);flex:none}
.gs-t{display:inline-block;min-width:0;white-space:nowrap;padding-right:3px;border-right:2px solid var(--acc2);clip-path:inset(0 100% 0 0);animation:gst 2.6s steps(var(--n)) .4s forwards,gsc .8s step-end infinite}
@keyframes gst{to{clip-path:inset(0 0 0 0)}}@keyframes gsc{50%{border-color:transparent}}
.gs-r{border-radius:18px;padding:14px 16px;background:var(--tint);display:flex;flex-direction:column;gap:3px;opacity:0;transform:translateY(10px);animation:gsr .6s ease-out 3.1s forwards}
.gs-r.g2{background:#fff;border:1px solid var(--line);animation-delay:3.5s}
@keyframes gsr{to{opacity:1;transform:none}}
.gs-r small{font-size:12.5px;color:var(--muted)}.gs-r b{font:600 18px "Inter Tight",sans-serif;color:#1A0DAB;letter-spacing:-.01em}.gs-r span{font-size:14.5px;color:var(--muted)}
.ng{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:34px}
.ng-i{background:#fff;border:1px solid var(--line);border-radius:24px;padding:26px 22px;display:flex;flex-direction:column;gap:16px;align-items:flex-start;transition:translate .35s,box-shadow .35s,border-color .35s}
.ng-i svg{width:34px;height:34px;color:var(--acc2);transition:transform .5s}
.ng-i b{font:600 clamp(18px,2vw,22px)/1.15 "Inter Tight",sans-serif;letter-spacing:-.02em;color:var(--dark)}
.ng-i:hover{translate:0 -4px;border-color:var(--acc);box-shadow:0 24px 48px -30px rgba(90,40,20,.4)}.ng-i:hover svg{transform:scale(1.15) rotate(-6deg)}
.sv{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:34px}
.sv-i{display:flex;align-items:center;gap:14px;padding:20px 22px;border-radius:20px;background:var(--tint);text-decoration:none;color:var(--dark);transition:background .3s,color .3s}
.sv-i svg{width:26px;height:26px;color:var(--acc2);flex:none}.sv-i b{font:600 17.5px "Inter Tight",sans-serif;letter-spacing:-.01em;flex:1}.sv-i span{color:var(--acc2);transition:translate .3s}
.sv-i:hover{background:var(--dark);color:#fff}.sv-i:hover span{translate:4px 0}
.mt5{list-style:none;margin:40px 0 0;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;position:relative}
.mt5 li{display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center}
.mt5 i{font:600 22px "Inter Tight",sans-serif;font-style:normal;width:58px;height:58px;border-radius:50%;display:grid;place-items:center;background:#fff;border:1.5px solid var(--acc2);color:var(--acc2)}
.mt5 b{font:600 18px "Inter Tight",sans-serif;letter-spacing:-.02em}
.mt5:before{content:"";position:absolute;top:29px;left:10%;right:10%;height:2px;background:linear-gradient(90deg,var(--acc),var(--acc2));z-index:-1;transform-origin:left;animation:mtl linear both;animation-timeline:view();animation-range:entry 10% cover 40%}
@keyframes mtl{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.bn{font:600 clamp(64px,11vw,140px)/1 "Inter Tight",sans-serif;letter-spacing:-.05em;margin:18px 0 0;color:var(--dark)}
.bn b{background:linear-gradient(90deg,var(--acc2),var(--acc));-webkit-background-clip:text;background-clip:text;color:transparent}
@media (max-width:860px){.ct-g,.ct-2{grid-template-columns:minmax(0,1fr);gap:28px}.ng,.sv{grid-template-columns:repeat(2,minmax(0,1fr))}.mt5{grid-template-columns:minmax(0,1fr);gap:14px}.mt5 li{flex-direction:row;text-align:left}.mt5:before{top:10%;bottom:10%;left:29px;right:auto;width:2px;height:auto;background:linear-gradient(180deg,var(--acc),var(--acc2));transform-origin:top}@keyframes mtl{from{transform:scaleY(0)}to{transform:scaleY(1)}}}
@media (max-width:480px){.sv{grid-template-columns:minmax(0,1fr)}.ng-i{padding:20px 18px}.gs-b{font-size:14px;padding:13px 14px}.gs{padding:16px}}
.gs-t{max-width:100%}
@media (prefers-reduced-motion:reduce){.gs-t{clip-path:none;animation:none}.gs-r{opacity:1;transform:none;animation:none}.mapa .mh,.mapa .mr{animation:none}}
'''
CNT_JS = '''<script>(function(){var e=document.querySelectorAll('.cnt9,.cntp');if(!('IntersectionObserver'in window))return;var o=new IntersectionObserver(function(es){es.forEach(function(en){if(!en.isIntersecting)return;o.unobserve(en.target);var t=en.target,to=parseFloat(t.dataset.to),s=null;function f(ts){if(!s)s=ts;var p=Math.min((ts-s)/1400,1),v=to*(1-Math.pow(1-p,3));t.textContent=p<1?(t.dataset.fin?v.toFixed(1).replace('.',','):Math.round(v).toLocaleString('es-MX').replace(/,/g,' ')):(t.dataset.fin||Math.round(to).toLocaleString('es-MX').replace(/,/g,' '));if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)})},{threshold:.5});e.forEach(function(x){o.observe(x)})})();</script>'''

for c in CIUDADES_BAJIO:
    open(OUT + 'marketing-digital-' + c['slug'] + '.html', 'w').write(pag_ciudad(c))

# página del Bajío
bj = top('Bajío', 'Marketing digital en el Bajío', 'ciudad por ciudad.', 'El Bajío es uno de los polos comerciales e industriales más fuertes de México. Cada ciudad compra distinto, así que cada una tiene su estrategia. <b class="sb">Sin ventas no hay negocio.</b>', centro=True,
         extra='<a href="#solicitud" class="btn btn-a big-a in d3">Solicitar diagnóstico</a>')
bj += '<section class="blk"><div class="blk-w"><div class="g3">' + ''.join(
    f'<a class="card rv" href="{_url_c(c)}"><small>{c["edo"]}</small><h3>{c["nom"]}</h3><p>{c["intro"].split(". ")[0]}.</p><em>Ver {c["nom"]} →</em></a>' for c in CIUDADES_BAJIO) + '</div></div></section>'
bj += '<section class="blk alt"><div class="blk-w"><p class="tag">Estudio de mercado</p><h2>Cada ciudad<br><span class="gt">compra distinto.</span></h2>' + comparativa() + '<p class="fnt">Habitantes: INEGI, Censo 2020. Búsquedas de servicios de marketing con el nombre de la ciudad: Planificador de Google Ads, noviembre de 2026.</p></div></section>'
bj += b_cierre(None, None)
open(OUT + 'marketing-digital-bajio.html', 'w').write(pagina2('marketing-digital-bajio', 'Marketing digital en el Bajío: Querétaro, León, Celaya y más | Yinet Jiménez',
    'Marketing digital y ventas para empresas del Bajío: Querétaro, León, Celaya, Irapuato, Salamanca, Salvatierra, San Juan del Río, San Miguel de Allende y Aguascalientes.', bj).replace('</style>', CIU_CSS + MERC_CSS + '</style>', 1))
print('ciudades ok', len(CIUDADES_BAJIO))
