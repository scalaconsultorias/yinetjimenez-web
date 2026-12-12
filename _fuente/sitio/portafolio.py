# Portafolio: una ficha por cuenta (nov 2026).
# Regla de Yinet: marcas con su nombre y sin cifras de ventas; clínicas sin nombre (por rubro y ciudad), con resultados reales.
# Se ejecuta después de ciudades.py y antes de mapa.py (usa top, pagina2, ic, b_cierre, svg, IC).
from PIL import Image as _ImP
_qs = open('../sitio/quien.py').read(); exec(_qs[_qs.index('FLAG = {'):_qs.index('\n}\n', _qs.index('FLAG = {')) + 3].replace('FLAG', '_PF_FLAG', 1))
_PF_PAIS = {'mx': 'México', 'us': 'EE. UU.', 'ca': 'Canadá', 'uy': 'Uruguay'}
def _pf_flag(p):
    k = next(f for f in p['filtros'] if f in _PF_PAIS)
    return f'<span class="pf-bd" role="img" aria-label="{_PF_PAIS[k]}" title="{_PF_PAIS[k]}">{_PF_FLAG[k]}</span>'

IC.update({
 'mail': '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
 'qr': '<rect width="5" height="5" x="3" y="3" rx="1"/><rect width="5" height="5" x="16" y="3" rx="1"/><rect width="5" height="5" x="3" y="16" rx="1"/><path d="M21 16h-3a2 2 0 0 0-2 2v3"/><path d="M21 21v.01"/><path d="M12 7v3a2 2 0 0 1-2 2H7"/><path d="M3 12h.01"/><path d="M12 3h.01"/><path d="M12 16v.01"/><path d="M16 12h1"/><path d="M21 12v.01"/><path d="M12 21v-1"/>',
 'plane': '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
 'camera': '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>',
 'video': '<path d="m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5"/><rect x="2" y="6" width="14" height="12" rx="2"/>',
 'bell': '<path d="M10.268 21a2 2 0 0 0 3.464 0"/><path d="M3.262 15.326A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.673C19.41 13.956 18 12.499 18 8A6 6 0 0 0 6 8c0 4.499-1.411 5.956-2.738 7.326"/>',
 'tooth': '<path d="M7 3c-2.5 0-4 2-4 4.5 0 2 1 3.5 1.5 5.5S5 18 6 20c.5 1 1.5 1 2 0 .7-1.5 1-4 2-5 .5-.5 1.5-.5 2 0 1 1 1.3 3.5 2 5 .5 1 1.5 1 2 0 1-2 1-5 1.5-7S21 9.5 21 7.5C21 5 19.5 3 17 3c-2 0-3 1-5 1S9 3 7 3z"/>',
 'leaf': '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>',
})

# Filtros: clave → etiqueta
PF_FILTROS = [('', 'Todas'), ('publicidad', 'Publicidad'), ('ecommerce', 'Tiendas online'), ('crm', 'CRM y ventas'), ('web', 'Webs'), ('ia', 'IA y tableros'), ('salud', 'Salud'), ('|', ''), ('mx', 'México'), ('us', 'EE. UU.'), ('ca', 'Canadá'), ('uy', 'Uruguay')]

PORTAFOLIO = [
 dict(slug='clinica-estetica-miami', nombre='Clínica Dr. Pardo', lugar='Miami, EE. UU.', icon='steth', anonima=False, rubro='Medicina estética',
  img='pf-clinica-dr-pardo.jpg', alt='El Dr. Pardo en su consultorio de Miami', tinte='#B5532B',
  filtros=['publicidad', 'crm', 'salud', 'ia', 'us'],
  corto='Publicidad, CRM y retención de pacientes con cada dólar medido.',
  reto='Muchos mensajes, pocas citas cumplidas y ningún dato de cuánto dejaba cada anuncio.',
  solucion='Un sistema completo: anuncios, bots, agenda cruzada con el CRM e informe de retorno cada mes.',
  res=[('12,3x', 'retorno en publicidad', 'septiembre 2026'), ('88%', 'de asistencia a la cita', 'pacientes de publicidad'), ('+200%', 'consultas en 6 meses', 'desde que acompaño la cuenta')],
  res_nota='Datos reales de la agenda de la clínica, cruzados con la inversión en publicidad.',
  hechos=[('video', 'Guiones y contenido', 'Guiones de video por tratamiento: botox, fillers, papada y pérdida de peso.'),
          ('mega', 'Campañas de atracción', 'Meta Ads de mensajes, una por tratamiento, para atraer el tráfico correcto.'),
          ('bot', 'Bots que responden 24/7', 'Bienvenida según el tratamiento y seguimiento en horario.'),
          ('kanban', 'CRM con automatizaciones', 'Cuatro embudos en Kommo y cruce diario con la agenda, sin pasos manuales.'),
          ('users', 'Retención de pacientes', 'Aviso cuando a cada paciente le toca volver.'),
          ('chart', 'Dashboards de control', 'Inversión, citas, asistencia y dinero generado, en un tablero cada mes.')],
  flujo=[('mega', 'Anuncio'), ('msg', 'Mensaje'), ('bot', 'Bot'), ('cal', 'Cita'), ('steth', 'Paciente'), ('repeat', 'Vuelve')],
  tools=['Meta Ads', 'Kommo', 'Salesbots', 'Boulevard', 'API de conversiones', 'Google Sheets', 'Informes PDF']),

 dict(slug='david-roche-photography', nombre='David Roche Photography', lugar='Celaya, México', icon='camera', anonima=False,
  img='pf-david-roche-photography.jpg', alt='Página web de David Roche Photography', tinte='#8C4A2F', url='https://davidrochephotography.mx',
  filtros=['publicidad', 'web', 'crm', 'ia', 'mx'],
  rubro='Fotografía y video',
  corto='Consultoría integral: publicidad, web, guiones, CRM y administración.',
  reto='Un estudio con mucha demanda, sin un sistema que uniera la publicidad, las ventas y los números.',
  solucion='Acompañamos todo el camino de la venta: Meta, Google, web, contenido, CRM y consultoría administrativa, todo conectado.',
  logro='Consultoría integral de marketing y ventas',
  hechos=[('mega', 'Meta Ads', 'Campañas de mensajes para sesiones, bodas y XV años.'),
          ('search', 'Google Ads', 'Frente a quien busca fotógrafo en Celaya y el Bajío.'),
          ('monitor', 'Web que vende', 'Catálogos por temporada, páginas por ciudad y cotización.'),
          ('video', 'Guiones y contenido', 'Reels, YouTube y blog pensados para vender y salir en Google.'),
          ('bot', 'Seguimiento de ventas', 'Kommo y bots: cada consulta con respuesta, seguimiento y cierre.'),
          ('chart', 'Consultoría administrativa', 'Creamos Eventia: flujo de caja, cobros, gastos y metas en un panel.'),
          ('kanban', 'Tablero de entregas', 'Organizamos cada entrega con su etapa y su responsable.'),
          ('bell', 'Avisos push', 'Promociones directo al celular de quien visitó la web.'),
          ('target', 'Inversión con retorno', 'Cuánto deja cada peso invertido en publicidad, mes a mes.')],
  flujo=[('mega', 'Anuncio'), ('search', 'Google'), ('monitor', 'Web'), ('msg', 'Kommo'), ('cal', 'Evento'), ('dollar', 'Cobro'), ('chart', 'Eventia')],
  tools=['Meta Ads', 'Google Ads', 'Web a medida', 'Guiones', 'Kommo', 'Google Sheets', 'Apps Script', 'OneSignal', 'IA aplicada'],
  extra_link=('portafolio-eventia.html', 'Ver la ficha de Eventia →')),

 dict(slug='eventia', nombre='Eventia', lugar='Celaya, México', icon='chart', anonima=False,
  img='pf-eventia.jpg', alt='Panel de control de Eventia en Google Sheets, con datos de muestra', tinte='#1E3A5F',
  img2='eventia-hoja-panel.jpg', alt2='Panel completo de Eventia: eventos, cobros, ventas, alertas y próximos eventos (datos de muestra)',
  filtros=['ia', 'crm', 'mx'],
  rubro='Sistema de gestión',
  corto='Creamos un sistema a medida en Google Sheets para administrar un negocio de eventos.',
  reto='Eventos, cobros, pagos al equipo y entregas anotados en libretas, chats y hojas sueltas.',
  solucion='Diseñamos una hoja inteligente con menú propio: se registra una vez y el panel calcula todo solo.',
  hechos=[('chart', 'Panel de control', 'Eventos, cobrado, por cobrar y equipo, por mes o por año.'),
          ('dollar', 'Flujo de caja', 'Lo que entra y lo que sale, mes a mes, con cuenta congelada para metas.'),
          ('cal', 'Calendario y clientes', 'Cada contrato con su fecha, su paquete, su anticipo y su saldo.'),
          ('kanban', 'Entregas y equipo', 'Edición, entregas y pagos al equipo por evento.'),
          ('bell', 'Requiere atención', 'Avisa saldos por cobrar, eventos sin equipo y pagos pendientes.'),
          ('target', 'Marketing con retorno', 'Inversión, conversaciones, tasa de cierre y venta por canal.')],
  flujo=[('msg', 'Consulta'), ('users', 'Contrato'), ('dollar', 'Anticipo'), ('cal', 'Evento'), ('kanban', 'Entrega'), ('chart', 'Ganancia')],
  tools=['Google Sheets', 'Apps Script', 'Menú Eventia', 'Kommo', 'IA aplicada'],
  extra_link=('portafolio-david-roche-photography.html', 'Ver la ficha de David Roche Photography →')),

 dict(slug='mexaframe', nombre='Mexaframe', lugar='Celaya, México', icon='bag', anonima=False,
  img='pf-mexaframe.jpg', alt='Tienda online de Mexaframe con photobooks, cuadros e invitaciones', tinte='#9A7A2E', url='https://davidrochephotography.mx/tienda/',
  filtros=['ecommerce', 'web', 'mx'],
  rubro='Photobooks y recuerdos de eventos',
  corto='Tienda online de photobooks, cuadros e invitaciones, con editor propio y venta a fotógrafos.',
  reto='Productos de recuerdo de bodas y XV años que se vendían uno a uno por mensaje, sin catálogo ni precios a la vista.',
  solucion='Una tienda con catálogo por categoría, pedido directo por WhatsApp, una línea de mayoreo para fotógrafos y un editor que arma los libros en minutos.',
  hechos=[('bag', 'Tienda online', 'Photobooks, cuadros, impresiones, libro de firmas e invitaciones digitales.'),
          ('search', 'Buscador y categorías', 'Cada cliente encuentra su producto por evento y tamaño.'),
          ('cart', 'Carrito a WhatsApp', 'El pedido llega armado y se confirma la fecha de entrega.'),
          ('briefcase', 'Venta a fotógrafos', 'Página de mayoreo para estudios que entregan fotolibros a sus clientes.'),
          ('layout', 'Editor de fotolibros', 'Arrastrar y soltar con modelos listos: el libro se diseña en minutos.'),
          ('repeat', 'Cupones para clientes', 'Un cupón único por cliente para volver a comprar.')],
  flujo=[('search', 'Google'), ('bag', 'Tienda'), ('cart', 'Carrito'), ('msg', 'WhatsApp'), ('camera', 'Photobook')],
  tools=['Tienda a medida', 'Editor propio', 'WhatsApp', 'SEO', 'Netlify']),

 dict(slug='auto-gatineau', nombre='Auto Gatineau', lugar='Gatineau, Canadá', icon='car', anonima=False,
  img='pf-auto-gatineau.jpg', alt='Anuncio de Auto Gatineau con un Mazda3 de su inventario', tinte='#2F4A6B',
  filtros=['publicidad', 'crm', 'ca'],
  rubro='Concesionario de autos',
  corto='Cada auto del inventario convertido en un anuncio que trae conversaciones.',
  reto='Un inventario que cambia cada semana y anuncios que no seguían el ritmo.',
  solucion='Conectamos el inventario a un catálogo de Meta, lanzamos campañas de mensajes y escribimos reels en francés.',
  hechos=[('car', 'Catálogo automático', 'El inventario alimenta a Meta: cada auto con foto, precio y kilometraje.'),
          ('mega', 'Meta Ads de mensajes', 'Anuncios que abren la conversación con el vendedor.'),
          ('video', 'Reels en francés', 'Guiones con gancho sobre financiamiento y autos del día.'),
          ('pen', 'Textos que venden', 'Anuncios con el pago semanal a la vista para quitar el miedo al precio.')],
  flujo=[('car', 'Inventario'), ('mega', 'Anuncio'), ('msg', 'Mensaje'), ('users', 'Vendedor'), ('car', 'Venta')],
  tools=['Meta Ads', 'Catálogo de Meta', 'Google Sheets', 'Guiones de video']),

 dict(slug='shines-king', nombre="Shine's King Floor Polisher", lugar='Tampa, EE. UU.', icon='wrench', anonima=False,
  img='pf-shines-king.jpg', alt="Equipo de Shine's King junto a su camioneta de trabajo", tinte='#3E5F8A',
  filtros=['publicidad', 'us'],
  rubro='Pulido de pisos',
  corto='Anuncios y reels que llenan la agenda de un equipo de pulido de pisos.',
  reto='Un servicio que se entiende mejor viéndolo que leyéndolo.',
  solucion='Videos del antes y el después, precios claros y campañas de mensajes.',
  hechos=[('mega', 'Meta Ads de mensajes', 'Cada anuncio abre una conversación para cotizar.'),
          ('video', 'Tres versiones de reel', 'Probamos ganchos distintos y escalamos el que mejor vende.'),
          ('dollar', 'Reel de precios', 'Precios claros desde el primer segundo, sin vueltas.'),
          ('users', 'El equipo en cámara', 'Gente real trabajando: confianza antes de la visita.')],
  flujo=[('video', 'Reel'), ('mega', 'Anuncio'), ('msg', 'Cotización'), ('cal', 'Visita'), ('spark', 'Piso nuevo')],
  tools=['Meta Ads', 'Guiones de video', 'Instagram', 'Facebook']),

 dict(slug='veta-productora', nombre='Veta Productora', lugar='Celaya, México', icon='qr', anonima=False,
  img='pf-veta-productora.jpg', alt='Invitaciones digitales de Veta Productora', tinte='#C9963F', url='https://davidrochephotography.mx',
  filtros=['web', 'ia', 'mx'],
  rubro='Invitaciones digitales',
  corto='Desarrollamos su sistema de invitaciones: registro, pase QR y control de puerta.',
  reto='Graduaciones y fiestas con cientos de invitados, listas en papel y filas en la entrada.',
  solucion='Programamos una web por evento: invitación, registro, pase con QR y puerta con control en vivo.',
  hechos=[('spark', 'Invitación que se abre', 'Sello, música, cuenta regresiva e itinerario animado.'),
          ('users', 'Registro único', 'Cada invitado se registra una vez y elige con quién va.'),
          ('qr', 'Pase con QR', 'Mesa, croquis y álbum de fotos en el mismo pase.'),
          ('mail', 'Correo y recordatorios', 'El pase en PDF y avisos un día antes y el mismo día.'),
          ('shield', 'Puerta con PIN', 'El personal escanea, suma entradas y respeta el cupo.'),
          ('chart', 'Hoja de control', 'Quién confirmó y quién llegó, en vivo.')],
  flujo=[('mail', 'Invitación'), ('users', 'Registro'), ('qr', 'Pase QR'), ('bell', 'Recordatorio'), ('shield', 'Puerta')],
  tools=['HTML a medida', 'Netlify', 'Google Sheets', 'Apps Script', 'Correo automático']),

 dict(slug='gallo-travel', nombre='Gallo Travel', lugar='Miami, EE. UU.', icon='plane', anonima=False,
  img='pf-gallo-travel.jpg', alt='Viajeros de Gallo Travel en San Agustín, Florida', tinte='#5E4636',
  filtros=['publicidad', 'us'],
  rubro='Agencia de viajes',
  corto='Publicidad y contenido viral con la voz de la CEO para vender viajes.',
  reto='Vender viajes por carretera y al Caribe en un mercado lleno de agencias.',
  solucion='Anuncios por destino y guiones para que la dueña cuente cada viaje día por día.',
  hechos=[('mega', 'Meta Ads por destino', 'Viajes por carretera y Punta Cana, cada uno con su campaña.'),
          ('search', 'Google Ads', 'Frente a quien ya busca su próximo viaje.'),
          ('video', 'Vlogs y reels por día', 'Guiones con gancho para cada día del viaje.'),
          ('mic', 'Marca personal de la CEO', 'Guiones para que ella cuente cada viaje en primera persona.')],
  flujo=[('video', 'Reel'), ('mega', 'Anuncio'), ('msg', 'Consulta'), ('plane', 'Viaje')],
  tools=['Meta Ads', 'Google Ads', 'Guiones de video', 'Instagram'],
  logro='Campañas para liderar los viajes por carretera en Florida'),

 dict(slug='gallo-multiservices', nombre='Gallo Multiservices', lugar='Miami, EE. UU.', icon='truck', anonima=False,
  img='pf-gallo-multiservices.jpg', alt='Anuncio del Mercadito de Gallo Multiservices para envíos a Cuba', tinte='#5E7F3A',
  filtros=['publicidad', 'us'],
  rubro='Envíos y trámites',
  corto='Una campaña de Meta por cada servicio, para que cada consulta llegue clara.',
  reto='Muchos servicios distintos bajo una misma marca y un público que pregunta por todo.',
  solucion='Separamos las campañas por servicio, cada una con su mensaje, su público y su diseño.',
  hechos=[('mega', 'Una campaña por servicio', 'Mercadito, vuelos, paquetería y trámites, cada uno con su anuncio y su público.'),
          ('pen', 'Diseño de anuncios', 'Piezas con el precio y el teléfono a la vista para que escriban.'),
          ('msg', 'Meta Ads de mensajes', 'Cada anuncio abre una conversación por WhatsApp o Messenger.'),
          ('users', 'Públicos a medida', 'Familias en Miami que envían a Cuba, separadas por interés.')],
  flujo=[('mega', 'Anuncio'), ('msg', 'Consulta'), ('store', 'Servicio'), ('truck', 'Envío')],
  tools=['Meta Ads', 'Facebook', 'Instagram', 'Diseño de anuncios']),

 dict(slug='arme-su-viaje', nombre='Arme su Viaje', lugar='Mérida, México', icon='plane', anonima=False,
  img='pf-arme-su-viaje.jpg', alt='Anuncio de Arme su Viaje: vuelos de Mérida a La Habana', tinte='#1F4E8C',
  filtros=['publicidad', 'mx'],
  rubro='Agencia de viajes',
  corto='Vuelos desde Mérida a Cuba, Monterrey y Cancún, cada ruta con su anuncio.',
  reto='Competir por precio con aerolíneas y buscadores de vuelos.',
  solucion='Anuncios por ruta, con el precio desde y un botón para cotizar con un agente.',
  hechos=[('plane', 'Una campaña por ruta', 'La Habana, Monterrey, Cancún y la oferta nacional, cada una con su anuncio.'),
          ('layout', 'Cada formato a medida', 'Versiones para feed, historias y horizontal en cada pieza.'),
          ('users', 'Agentes para Cuba', 'Campaña para sumar agentes que venden desde Mérida.'),
          ('msg', 'Cotizar en un mensaje', 'Del anuncio a la conversación con la agencia.')],
  flujo=[('mega', 'Anuncio'), ('msg', 'Cotización'), ('dollar', 'Reserva'), ('plane', 'Vuelo')],
  tools=['Meta Ads', 'Diseño de anuncios', 'Manual de marca']),

 dict(slug='preggoland-mamas', nombre='Preggoland Mamas', lugar='Tampa, EE. UU.', icon='camera', anonima=False,
  img='pf-preggoland-mamas.jpg', alt='Sesión de fotos de embarazo de Preggoland Mamas en la playa', tinte='#3B6FA8',
  filtros=['publicidad', 'us'],
  rubro='Ultrasonido 3D/4D y fotos',
  corto='Reels por semana de embarazo para llenar la agenda de ultrasonidos y sesiones.',
  reto='Mamás que no saben cuándo es el mejor momento para ver a su bebé.',
  solucion='Un reel para cada etapa del embarazo, en inglés y en español, con su llamada a agendar.',
  hechos=[('video', 'Reels por etapa', 'De 7 a 39 semanas: qué se puede ver en cada momento.'),
          ('mic', 'Inglés y español', 'Guiones bilingües para el público de Tampa.'),
          ('mega', 'Meta Ads de mensajes', 'Los mejores reels se vuelven anuncios que abren la conversación.'),
          ('cal', 'Agendar en un toque', 'Cada video termina con una invitación a reservar.')],
  flujo=[('video', 'Reel'), ('mega', 'Anuncio'), ('msg', 'Mensaje'), ('cal', 'Sesión')],
  tools=['Meta Ads', 'Guiones de video', 'Instagram']),

 dict(slug='braojos-insurance', nombre='Braojos Insurance', lugar='Miami, EE. UU.', icon='shield', anonima=False,
  img='pf-braojos-insurance.jpg', alt='Guion de reel de Braojos Insurance sobre las fechas de Obamacare', tinte='#1E4E86',
  filtros=['publicidad', 'us'],
  rubro='Seguros médicos',
  corto='Contenido y anuncios para captar familias antes de la inscripción a Obamacare.',
  reto='Un mercado saturado de agentes y un público lleno de dudas sobre fechas y coberturas.',
  solucion='Calentar la audiencia con reels útiles y activar la captación justo antes de la inscripción.',
  hechos=[('video', 'Reels de preguntas reales', 'Escenas cortas que responden lo que la gente pregunta.'),
          ('users', 'Marca personal del agente', 'Que lo reconozcan antes de pedirle una cotización.'),
          ('mega', 'Meta Ads de captación', 'Formularios y mensajes para la temporada de inscripción.'),
          ('cal', 'Calendario por temporada', 'Ocho piezas al mes, de la fase de calentamiento a la de venta.')],
  flujo=[('video', 'Reel'), ('users', 'Confianza'), ('mega', 'Anuncio'), ('msg', 'Cotización'), ('shield', 'Póliza')],
  tools=['Meta Ads', 'Guiones de video', 'Instagram', 'Facebook']),

 dict(slug='dulcinea-insurance', nombre='Dulcinea Insurance', lugar='Miami, EE. UU.', icon='shield', anonima=False,
  img='pf-dulcinea-insurance.jpg', alt='Reel de Dulcinea Insurance sobre seguros de salud', tinte='#1F6B4A',
  filtros=['publicidad', 'us'],
  rubro='Seguros de salud',
  corto='Videos cortos y anuncios para vender seguros de salud en Miami.',
  reto='Un producto difícil de explicar en pocos segundos.',
  solucion='Videos simples y cercanos que explican cada seguro y terminan en una conversación.',
  hechos=[('video', 'Videos explicativos', 'Alertas, comparativas y charlas con café, en formato vertical.'),
          ('mega', 'Meta Ads de mensajes', 'Cada video abre una conversación para cotizar.'),
          ('msg', 'Seguimiento', 'Respuesta rápida a quien escribe desde el anuncio.')],
  flujo=[('video', 'Video'), ('mega', 'Anuncio'), ('msg', 'Mensaje'), ('shield', 'Póliza')],
  tools=['Meta Ads', 'Edición de video', 'Instagram', 'Facebook']),

 dict(slug='andres-sandoval', nombre='Andrés Sandoval', lugar='Sinaloa, México', icon='shield', anonima=False,
  img='pf-andres-sandoval.jpg', alt='Guion de reel de Andrés Sandoval, asesor de seguros', tinte='#8C4A2F',
  filtros=['publicidad', 'mx'],
  rubro='Asesor de seguros',
  corto='Reels con historias reales para vender seguros de vida y ahorro.',
  reto='Hablar de seguros sin aburrir ni asustar.',
  solucion='Guiones conversacionales donde la historia vende el seguro, no el vendedor.',
  hechos=[('video', 'Guiones con historia', 'Diálogos cortos con gancho desde la primera frase.'),
          ('users', 'Marca personal', 'El asesor en cámara, cercano y confiable.'),
          ('mega', 'Anuncios en Meta', 'Los mejores reels se convierten en campañas.')],
  flujo=[('video', 'Reel'), ('users', 'Confianza'), ('msg', 'Mensaje'), ('shield', 'Seguro')],
  tools=['Meta Ads', 'Guiones de video', 'Instagram']),

 dict(slug='luisana-afrodit', nombre='Luisana Afrodit Beauty Studio', lugar='Mérida, México', icon='spark', anonima=False,
  img='pf-luisana-afrodit.jpg', alt='Anuncio de micropigmentación de cejas y labios de Luisana Afrodit', tinte='#9C3B4A',
  filtros=['publicidad', 'mx'],
  rubro='Estudio de belleza',
  corto='Promociones de micropigmentación que se convierten en citas.',
  reto='Un servicio de alto valor que la gente compara mucho antes de animarse.',
  solucion='Promos con fecha límite, el ahorro bien visible y un botón para apartar lugar.',
  hechos=[('mega', 'Meta Ads de mensajes', 'Cada anuncio abre una conversación para apartar.'),
          ('dollar', 'Antes y ahora', 'El ahorro grande y claro, sin letra chica.'),
          ('clock', 'Fecha límite', 'Promos con cierre real para decidir hoy.'),
          ('cal', 'Apartar lugar', 'Del anuncio a la cita en un par de mensajes.')],
  flujo=[('mega', 'Anuncio'), ('msg', 'Mensaje'), ('cal', 'Cita'), ('spark', 'Resultado')],
  tools=['Meta Ads', 'Instagram', 'Diseño de anuncios']),

 dict(slug='sarah-guilhem', nombre='Sarah Guilhem', lugar='Montevideo, Uruguay', icon='bag', anonima=False,
  img='pf-sarah-guilhem.jpg', alt='Vestidos de la tienda online Sarah Guilhem', tinte='#D9785A', url='https://sarahguilhem.com',
  filtros=['publicidad', 'ecommerce', 'web', 'uy'],
  rubro='Moda femenina',
  corto='Publicidad, mejoras de la tienda y recompra en un solo plan.',
  reto='Clientas que llegan desde Instagram, miran en el celular y se van sin comprar.',
  solucion='Medimos qué tocan, mejoramos la tienda y anunciamos solo lo que hay en su talle.',
  hechos=[('eye', 'Mapas de calor', 'Revisamos dónde tocan y dónde abandonan con Clarity.'),
          ('layout', 'Tienda pensada para el celular', 'Filtro por talle primero, barra inferior y carga continua.'),
          ('search', 'Google por estilo', 'Midi, boho, de playa, broderie: cada búsqueda con su vestido.'),
          ('cart', 'Shopping según stock', 'Se puja más por los modelos con todos los talles.'),
          ('dollar', '15% por transferencia', 'Descuento automático en el carrito, sin trámites.'),
          ('mail', 'Carrito abandonado', 'El correo muestra las prendas exactas que dejaron.')],
  flujo=[('mega', 'Instagram'), ('search', 'Google'), ('bag', 'Tienda'), ('cart', 'Carrito'), ('dollar', '−15%'), ('mail', 'Correo')],
  tools=['Shopify', 'Google Ads', 'Shopping', 'Meta Ads', 'Microsoft Clarity', 'Shopify Messaging']),

 dict(slug='el-mirador-motul', nombre='El Mirador', lugar='Motul, México', icon='utensils', anonima=False,
  img='pf-el-mirador-motul.jpg', alt='Página web del restaurante El Mirador en Motul', tinte='#7A5A2E', url='https://elmiradormotul.mx',
  filtros=['web', 'publicidad', 'mx'],
  rubro='Restaurante',
  corto='Web, Google Ads y perfil de Google para que lleguen a desayunar huevos motuleños.',
  reto='Turistas y vecinos que buscan dónde comer en Motul y no lo encontraban.',
  solucion='Una web rápida, campañas de búsqueda por cercanía y el perfil de Google atendido todos los días.',
  hechos=[('monitor', 'Web a medida', 'Menú, fotos del lugar y cómo llegar, pensada para el celular.'),
          ('search', 'Google Ads por cercanía', 'Una campaña para quien ya está cerca de Motul y otra para quien planea el viaje.'),
          ('target', 'Primeros en lo importante', 'Puja por la parte superior en "desayunos en Motul" y "huevos motuleños".'),
          ('filter', 'Solo búsquedas para comer', 'Negativas de turismo, hospedaje y platillos que no están en la carta.'),
          ('pin', 'Perfil de Empresa de Google', 'Datos al día y respuesta a cada reseña.'),
          ('chart', 'Conversión "Cómo llegar"', 'Medimos cuántas personas piden la ruta al restaurante.')],
  flujo=[('search', 'Google'), ('monitor', 'Web'), ('pin', 'Cómo llegar'), ('utensils', 'Mesa')],
  tools=['HTML a medida', 'Google Ads', 'Perfil de Empresa', 'SEO local']),

 dict(slug='diana-lara', nombre='Diana Lara', lugar='Celaya, México', icon='spark', anonima=False,
  img='pf-diana-lara.jpg', alt='Página web de Diana Lara, makeup artist en Celaya', tinte='#8A6A4A', url='https://www.dianalara.mx',
  filtros=['web', 'mx'],
  rubro='Makeup artist',
  corto='Una web con estética de revista para una maquillista de novias y XV años en el Bajío.',
  reto='Un trabajo muy cuidado que solo se veía en Instagram y no aparecía en Google.',
  solucion='Una web editorial, rápida y pensada para el celular, que muestra cada tipo de maquillaje y lleva directo a agendar.',
  hechos=[('layout', 'Diseño editorial', 'Portada estilo revista de belleza, a la altura de su trabajo.'),
          ('spark', 'Una sección por servicio', 'Novias, XV años, graduaciones, certámenes, editorial y más.'),
          ('eye', '"Descubre tu look"', 'Los 8 tipos de maquillaje explicados para que cada clienta elija.'),
          ('ig', 'Agenda por Instagram', 'Cada botón abre un mensaje directo a su cuenta.'),
          ('users', 'Página de proveedores', 'Fichas de proveedores de bodas y XV recomendados.'),
          ('zap', 'Rápida en el celular', 'Fotos optimizadas y tipografías propias para que cargue al instante.')],
  flujo=[('search', 'Google'), ('monitor', 'Web'), ('eye', 'Su look'), ('ig', 'Mensaje'), ('cal', 'Cita')],
  tools=['HTML a medida', 'Cloudflare', 'SEO local', 'Instagram']),

 dict(slug='nexora-imagen', nombre='Nexora Imagen', lugar='Montevideo, Uruguay', icon='tooth', anonima=False,
  img='pf-nexora-imagen.jpg', alt='Página web de Nexora Imagen, radiología dental en Montevideo', tinte='#2F5FB5', url='https://nexoraimagen.uy',
  filtros=['web', 'salud', 'uy'],
  rubro='Radiología dental',
  corto='Web, medición y cuentas publicitarias para un laboratorio de radiología dental que abre sus puertas.',
  reto='Un laboratorio nuevo que necesitaba salir a captar pacientes y odontólogos desde el primer día.',
  solucion='Una web clara con cada estudio, agenda por WhatsApp, página para odontólogos y la medición lista antes de anunciar.',
  hechos=[('monitor', 'Web a medida', 'Cada estudio con su explicación, ubicación y horarios.'),
          ('msg', 'Agenda por WhatsApp', 'El paciente elige el estudio y el día, y llega el mensaje listo.'),
          ('steth', 'Página para odontólogos', 'Para que cada consultorio envíe a sus pacientes en un minuto.'),
          ('chart', 'Medición desde el día uno', 'Google Analytics 4 y Tag Manager con eventos clave y el origen de cada consulta.'),
          ('mega', 'Cuentas publicitarias', 'Google Ads y Meta configurados y listos para anunciar.'),
          ('search', 'Lista para Google', 'Dominio .uy, datos estructurados y textos para búsquedas locales.')],
  flujo=[('search', 'Google'), ('monitor', 'Web'), ('msg', 'WhatsApp'), ('cal', 'Turno'), ('tooth', 'Estudio')],
  tools=['HTML a medida', 'Cloudflare', 'Google Analytics 4', 'Tag Manager', 'Google Ads', 'Meta']),

 dict(slug='yova-salon', nombre='Yova Salón', lugar='Montevideo, Uruguay', icon='spark', anonima=False,
  img='pf-yova-salon.jpg', alt='Anuncio de extensiones de pestañas de Yova Salón', tinte='#A0566B',
  filtros=['publicidad', 'uy'],
  rubro='Uñas y pestañas',
  corto='Anuncios por servicio para un salón de uñas y pestañas.',
  reto='Agenda despareja: días llenos y días vacíos.',
  solucion='Campañas por servicio y promos para los días con más huecos.',
  hechos=[('mega', 'Meta Ads por servicio', 'Uñas y pestañas, cada uno con su anuncio.'),
          ('pin', 'Público de la zona', 'Solo mujeres cerca del salón, en Montevideo.'),
          ('cal', 'Agenda más pareja', 'Promos pensadas para los días flojos.')],
  flujo=[('mega', 'Anuncio'), ('msg', 'Mensaje'), ('cal', 'Turno'), ('repeat', 'Vuelve')],
  tools=['Meta Ads', 'Instagram', 'Diseño de anuncios']),

 dict(slug='mudanzas-dlujo', nombre="Mudanzas D'Lujo", lugar='Montevideo, Uruguay', icon='truck', anonima=False,
  img='pf-mudanzas-dlujo.jpg', alt="Anuncio de Mudanzas D'Lujo con su camión y un ayudante", tinte='#1F3A7A',
  filtros=['publicidad', 'uy'],
  rubro='Mudanzas',
  corto='Contenido viral, Meta de mensajes y consultoría de ventas para cerrar más mudanzas.',
  reto='Clientes que piden cinco presupuestos y eligen solo por precio.',
  solucion='Guiones de video con gancho, campañas de mensajes y acompañamiento al equipo para cerrar más presupuestos.',
  hechos=[('video', 'Contenido viral', 'Guiones de video con gancho en el primer segundo: la mudanza contada en segundos.'),
          ('mega', 'Meta Ads de mensajes', 'Campañas que abren una conversación por WhatsApp para pedir presupuesto.'),
          ('msg', 'Seguimiento de la venta', 'Cada presupuesto con respuesta rápida y su recordatorio.'),
          ('target', 'Consultoría de ventas', 'Guion de atención para que el equipo cierre más presupuestos.')],
  flujo=[('mega', 'Anuncio'), ('msg', 'Presupuesto'), ('cal', 'Fecha'), ('truck', 'Mudanza')],
  tools=['Meta Ads', 'Guiones de video', 'Diseño de anuncios']),

 dict(slug='brote', nombre='Brote', lugar='Montevideo, Uruguay', icon='leaf', anonima=False,
  img='pf-brote.jpg', alt='Tienda online de Brote', tinte='#6F7F4E',
  filtros=['publicidad', 'ecommerce', 'uy'],
  rubro='Tienda de plantas',
  corto='Google y Meta trabajando para una tienda de plantas.',
  reto='Vender todo el año, no solo en las fechas fuertes.',
  solucion='Campañas por temporada y un costo por clic cada vez más bajo.',
  hechos=[('search', 'Google Ads', 'Búsqueda y Shopping para quien busca plantas a domicilio.'),
          ('mega', 'Meta Ads', 'Campañas por temporada: Black Friday, Navidad y fechas bajas.'),
          ('target', 'Costo por clic a la baja', 'Más conversiones pagando menos por cada visita.')],
  flujo=[('search', 'Google'), ('leaf', 'Tienda'), ('cart', 'Compra'), ('repeat', 'Recompra')],
  tools=['Google Ads', 'Shopping', 'Meta Ads']),

 dict(slug='clinicas-dentales-montevideo', nombre='Red de 11 clínicas dentales', lugar='Montevideo, Uruguay', icon='tooth', anonima=True,
  img='pf-clinicas-dentales-montevideo.jpg', alt='Dentista atendiendo a un paciente', tinte='#B5532B',
  filtros=['publicidad', 'salud', 'ia', 'uy'],
  corto='De la base de pacientes a anuncios que llenan la agenda.',
  reto='Pagar mucho por cada clic sin saber qué pacientes dejaban más.',
  solucion='Leer la base de pacientes, encontrar a los que más invierten y anunciar para atraer a otros como ellos.',
  res=[('hasta 9,63x', 'retorno en publicidad', 'clínica de estética dental'), ('US$ 80 → 35', 'costo por clic', 'misma cantidad de pacientes'), ('+75%', 'pacientes con Meta Ads', 'clínica dental')],
  res_nota='Resultados reales de dos clínicas que acompaño en Montevideo.',
  hechos=[('users', 'Análisis de la base', 'Edad, zona y gasto por tratamiento, y listas de alto valor sin datos de salud.'),
          ('video', 'Guiones y contenido', 'Videos por tratamiento pensados para atraer al paciente ideal.'),
          ('mega', 'Campañas de atracción', 'Meta Ads con públicos parecidos a los mejores pacientes.'),
          ('search', 'Google Ads', 'Frente a quien busca un dentista ahora.'),
          ('kanban', 'CRM con automatizaciones', 'Cada consulta con respuesta, recordatorio de cita y seguimiento.'),
          ('chart', 'Dashboards de control', 'Inversión, costo por clic y pacientes nuevos, mes a mes.')],
  flujo=[('users', 'Base'), ('dollar', 'Valor'), ('mega', 'Anuncio'), ('cal', 'Cita'), ('tooth', 'Tratamiento')],
  tools=['Doctocliq', 'Excel', 'Meta Ads', 'Google Ads']),
]

def _pf_url(p): return 'portafolio-' + p['slug'] + '.html'
_PFD = {}
def _pf_dim(f):
    if f not in _PFD: _PFD[f] = _ImP.open(OUT + 'img/' + f).size
    return _PFD[f]
def _pf_titulo(p): return p['nombre'] if not p['anonima'] else f'{p["nombre"]} en {p["lugar"].split(",")[0]}'
def _pf_rubro(p): return p.get('rubro') or ('Salud' if 'salud' in p['filtros'] else '')

def _pf_cv(p):
    w, h = _pf_dim(p['img']); return ' class="cv"' if 1.3 <= w / h <= 2 else ''

def _pf_img(p, key='img', alt='alt', lazy=True):
    f = p[key]; w, h = _pf_dim(f)
    return f'<img src="img/{f}" alt="{p[alt]}" width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""} decoding="async">'

def pf_card(p, i=0):
    tags = ''.join(f'<span>{t}</span>' for t in p['tools'][:3])
    return (f'<a class="pf-c" href="{_pf_url(p)}" data-f="{" ".join(p["filtros"])}" style="--t:{p["tinte"]};--i:{i}">'
            f'<figure{_pf_cv(p)}>{_pf_img(p)}</figure><div class="bd"><small>{_pf_flag(p)}{p["lugar"]}</small>'
            f'<h3>{_pf_titulo(p)}</h3><p>{p["corto"]}</p><div class="pf-tg">{tags}</div><em>Ver ficha →</em></div></a>')

PF_CSS = '''
.pf-ch{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:0 auto 34px}
.pf-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.pf-c{border-top:4px solid var(--t) !important;display:flex;flex-direction:column;text-decoration:none;color:inherit;background:#fff;border:1px solid var(--rule);border-radius:26px;overflow:hidden;transition:translate .45s cubic-bezier(.2,.7,.2,1),box-shadow .45s}
.pf-c:hover{translate:0 -6px;box-shadow:0 24px 50px -24px rgba(60,30,15,.35)}
.pf-c figure{margin:0;aspect-ratio:3/2;background:linear-gradient(160deg,#fff,color-mix(in srgb,var(--t) 16%,#fff));display:flex;align-items:center;justify-content:center;overflow:hidden;border-bottom:1px solid var(--rule)}
.pf-c figure img{width:100%;height:100%;object-fit:cover;transition:scale .8s cubic-bezier(.2,.7,.2,1)}
.pf-c:hover figure img{scale:1.04}
.pf-c .bd{background:linear-gradient(180deg,color-mix(in srgb,var(--t) 7%,#fff),#fff 70%);padding:22px 22px 24px;display:flex;flex-direction:column;gap:10px;flex:1}
.pf-c small{display:inline-flex;align-items:center;gap:7px;font-family:"JetBrains Mono",monospace;font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--acc2)}
.pf-c small svg{width:15px;height:15px}
.pf-c h3{font-family:"Inter Tight",sans-serif;font-size:23px;letter-spacing:-.03em;line-height:1.15;margin:0;text-wrap:balance}
.pf-c p{margin:0;color:var(--gray);font-size:15.5px;line-height:1.45;text-wrap:pretty}
.pf-c em{margin-top:auto;padding-top:6px;font-style:normal;font-weight:600;color:var(--t);font-size:15px}
.pf-tg{display:flex;flex-wrap:wrap;gap:6px}
.pf-tg span{font-size:12.5px;padding:5px 10px;border-radius:999px;background:color-mix(in srgb,var(--t) 13%,#fff);color:color-mix(in srgb,var(--t) 80%,#000)}
.pf-c[hidden]{display:none}
@media (min-width:621px){.pf-g.idx .pf-c:first-child:not([hidden]){grid-column:span 2;flex-direction:row}.pf-g.idx .pf-c:first-child figure{position:relative;flex:0 0 58%;aspect-ratio:auto;min-height:300px;align-self:stretch;border-bottom:0;border-right:1px solid var(--rule);}.pf-g.idx .pf-c:first-child figure img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 0%}.pf-g.idx .pf-c:first-child .bd{padding:30px 28px;justify-content:center}.pf-g.idx .pf-c:first-child h3{font-size:28px}}
.pf-ch button .pf-bd{min-height:0;padding:0;border:0;border-radius:3px;width:20px;height:14px;margin-right:7px;vertical-align:-2px}
.pf-ch .pf-sep{flex-basis:100%;height:0}
/* ficha */
.pf-hero{display:grid;grid-template-columns:1.15fr 1fr;gap:28px;align-items:center}
.pf-hero figure{margin:0;border-radius:26px;overflow:hidden;background:linear-gradient(160deg,#fff,color-mix(in srgb,var(--t) 16%,#fff));border:1px solid var(--rule);aspect-ratio:3/2;display:flex;align-items:center;justify-content:center;box-shadow:0 30px 60px -36px rgba(60,30,15,.4)}
.pf-hero figure img{width:100%;height:100%;object-fit:contain}
.pf-rs{display:flex;flex-direction:column;gap:14px}
.pf-rs .bx{background:var(--soft);border-radius:22px;padding:22px 24px}
.pf-rs small{display:block;font-family:"JetBrains Mono",monospace;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--acc2);margin-bottom:6px}
.pf-rs p{margin:0;font-family:"Inter Tight",sans-serif;font-size:clamp(19px,2vw,23px);font-weight:600;letter-spacing:-.02em;line-height:1.3;color:var(--ink);text-wrap:balance}
.pf-num{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
.pf-num div{background:#fff;border:1px solid var(--rule);border-radius:24px;padding:24px}
.pf-num b{display:block;font-family:"Inter Tight",sans-serif;font-size:clamp(36px,4.4vw,52px);font-weight:600;letter-spacing:-.045em;line-height:1;color:var(--ink);margin-bottom:12px;font-variant-numeric:tabular-nums}
.pf-num b i{font-style:normal;color:var(--acc2)}
.pf-num span{display:block;font-size:15.5px;color:var(--ink);font-weight:600;line-height:1.35}
.pf-num em{display:block;font-style:normal;font-size:13.5px;color:var(--gray);margin-top:4px}
.pf-nota{margin:18px 0 0;font-size:13.5px;color:var(--gray);text-wrap:pretty}
.pf-h{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;counter-reset:h}
.pf-c figure.cv img,.pf-hero figure.cv img{object-fit:cover}.pf-bd{display:inline-flex;flex:0 0 auto;width:20px;height:14px;border-radius:3px;overflow:hidden;box-shadow:0 0 0 1px rgba(0,0,0,.08);vertical-align:-2px;margin-right:2px}.pf-bd svg{width:100%;height:100%;display:block}
.pf-h.c2{grid-template-columns:repeat(2,minmax(0,1fr))}.pf-hero figure.pt{aspect-ratio:1/1}
.pf-h .it{position:relative;counter-increment:h}
.pf-h .it::after{content:counter(h,decimal-leading-zero);position:absolute;top:22px;right:24px;font-family:"JetBrains Mono",monospace;font-size:12px;color:var(--gray);opacity:.7}
.pf-h .it h3{margin-top:14px}
.pf-fl{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:8px auto 0}
.pf-fl span{display:inline-flex;align-items:center;gap:8px;padding:12px 18px;border-radius:999px;background:#fff;border:1px solid var(--rule);font-size:15.5px;font-weight:600;color:var(--ink);animation:pfl 5s ease-in-out infinite;animation-delay:calc(var(--i)*.75s)}
.pf-fl span svg{width:18px;height:18px;color:var(--acc2)}
.pf-fl span:not(:last-child)::after{content:"→";margin-left:4px;color:var(--acc2);opacity:.55;font-weight:400}
@keyframes pfl{0%,64%,100%{box-shadow:0 0 0 0 rgba(181,83,43,0);translate:0 0;border-color:var(--rule)}10%{box-shadow:0 0 0 7px rgba(181,83,43,.13);translate:0 -3px;border-color:var(--acc2)}}
.pf-tl{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:30px}
.pf-tl span{font-family:"JetBrains Mono",monospace;font-size:12.5px;letter-spacing:.02em;padding:8px 14px;border-radius:999px;border:1px dashed color-mix(in srgb,var(--acc2) 45%,transparent);color:var(--ink)}
.pf-lk{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.pf-lk a{font-weight:600;color:var(--acc2);text-decoration:none}
.pf-lk a:hover{text-decoration:underline}
.pf-im2{margin:40px 0 0;border-radius:22px;overflow:hidden;border:1px solid var(--rule)}
.pf-im2 img{width:100%;height:auto;display:block}
.pf-logro{display:inline-flex;align-items:center;gap:10px;margin-top:6px;padding:12px 18px;border-radius:999px;background:var(--ink);color:#fff;font-weight:600;font-size:15.5px}
.pf-logro svg{width:18px;height:18px;color:#E7A27D}
@media (prefers-reduced-motion:reduce){.pf-fl span{animation:none}.pf-c,.pf-c figure img{transition:none}}
@media (max-width:900px){.pf-g,.pf-h{grid-template-columns:repeat(2,minmax(0,1fr))}.pf-hero{grid-template-columns:minmax(0,1fr)}}
@media (max-width:620px){.pf-g,.pf-h,.pf-h.c2{grid-template-columns:minmax(0,1fr)}.pf-h .it{padding:22px}.pf-fl{gap:8px}.pf-fl span{font-size:14px;padding:10px 14px}}
'''

PF_JS = '''<script>(function(){
var bs=document.querySelectorAll('.pf-ch button'),cs=document.querySelectorAll('.pf-c[data-f]');
function f(v){bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===v)});cs.forEach(function(c){c.hidden=!!v&&c.dataset.f.split(' ').indexOf(v)<0})}
bs.forEach(function(b){b.onclick=function(){f(b.dataset.f)}});
var ns=document.querySelectorAll('.pf-num b[data-n]');if(!ns.length||!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;io.unobserve(e.target);var el=e.target,n=parseFloat(el.dataset.n),d=+el.dataset.d||0,pre=el.dataset.p||'',suf=el.dataset.s||'',t0=null;
function st(t){if(!t0)t0=t;var k=Math.min(1,(t-t0)/1300),v=n*(1-Math.pow(1-k,3));el.innerHTML=pre+v.toFixed(d).replace('.',',')+'<i>'+suf+'</i>';if(k<1)requestAnimationFrame(st)}requestAnimationFrame(st)})},{threshold:.5});
ns.forEach(function(n){io.observe(n)})})();</script>'''

def _pf_num(v):
    # "12,3x" → contador animado; lo demás se muestra tal cual
    m = re.fullmatch(r'([+]?)(\d+(?:,\d+)?)(x|%)', v)
    if not m: return f'<b>{v}</b>'
    pre, n, suf = m.groups(); d = len(n.split(',')[1]) if ',' in n else 0
    return f'<b data-n="{n.replace(",", ".")}" data-d="{d}" data-p="{pre}" data-s="{suf}">{pre}{n}<i>{suf}</i></b>'

def pag_ficha(p, k):
    tit = _pf_titulo(p)
    sub = p['corto']
    chips = '<div class="pf-tg in d3" style="margin-top:22px">' + ''.join(f'<span>{t}</span>' for t in p['tools']) + '</div>'
    x = top(f'{_pf_flag(p)}{_pf_rubro(p) or "Portafolio"} · {p["lugar"].split(",")[0]}', tit, '', sub, extra=chips)
    # imagen + reto/solución
    x += f'<section class="blk" style="padding-top:40px;--t:{p["tinte"]}"><div class="blk-w"><div class="pf-hero"><figure class="x{" cv" if _pf_cv(p) else ""}">{_pf_img(p, lazy=False)}</figure><div class="pf-rs"><div class="bx"><small>El reto</small><p>{p["reto"]}</p></div><div class="bx"><small>Lo que hicimos</small><p>{p["solucion"]}</p></div>'
    if p.get('logro'): x += f'<span class="pf-logro">{svg("trend", "", "2")}{p["logro"]}</span>'
    lk = []
    if p.get('url'): lk.append(f'<a href="{p["url"]}" target="_blank" rel="noopener">Ver {p["url"].split("//")[1]} →</a>')
    if p.get('extra_link'): lk.append(f'<a href="{p["extra_link"][0]}">{p["extra_link"][1]}</a>')
    if lk: x += '<div class="pf-lk">' + ''.join(lk) + '</div>'
    x += '</div></div></div></section>'
    # resultados (solo cuentas sin nombre)
    if p.get('res'):
        x += '<section class="blk alt tech"><div class="blk-w"><p class="tag">Resultados reales</p><h2>Los números<br><span class="gt">hablan solos.</span></h2><div class="pf-num">' + ''.join(
            f'<div class="rv">{_pf_num(v)}<span>{t}</span><em>{e}</em></div>' for v, t, e in p['res']) + f'</div><p class="pf-nota">{p["res_nota"]}</p></div></section>'
    # lo que hicimos
    x += f'<section class="blk"><div class="blk-w"><p class="tag">Paso a paso</p><h2>Todo lo que hicimos<br><span class="gt">en esta cuenta.</span></h2><div class="pf-h{" c2" if len(p["hechos"]) in (2, 4) else ""}">' + ''.join(
        f'<div class="it">{ic(i)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in p['hechos']) + '</div>'
    if p.get('img2'):
        w, h = _pf_dim(p['img2']); x += f'<figure class="pf-im2"><img src="img/{p["img2"]}" alt="{p["alt2"]}" width="{w}" height="{h}" loading="lazy" decoding="async"></figure>'
    x += '</div></section>'
    # recorrido animado + herramientas
    x += '<section class="blk alt tech" style="text-align:center"><div class="blk-w"><p class="tag">El recorrido del cliente</p><h2>Así llega<br><span class="gt">cada venta.</span></h2><div class="pf-fl">' + ''.join(
        f'<span style="--i:{i}">{svg(ic_, "", "1.8")}{t}</span>' for i, (ic_, t) in enumerate(p['flujo'])) + '</div><div class="pf-tl">' + ''.join(f'<span>{t}</span>' for t in p['tools']) + '</div></div></section>'
    # otras fichas
    otras = [PORTAFOLIO[(k + j) % len(PORTAFOLIO)] for j in (1, 2, 3)]
    x += '<section class="blk"><div class="blk-w"><p class="tag">Más cuentas</p><h2>Otros negocios<br><span class="gt">que acompaño.</span></h2><div class="pf-g">' + ''.join(pf_card(o, j) for j, o in enumerate(otras)) + '</div><p style="margin-top:28px;text-align:center"><a class="lnk" href="portafolio.html">Ver todo el portafolio</a></p></div></section>'
    x += b_cierre(None, None)
    title = f'{tit}: caso de éxito | Yinet Jiménez'
    desc = f'{tit} ({p["lugar"]}): {p["corto"]} Todo lo que hicimos en la cuenta, paso a paso.'
    return pagina2(_pf_url(p)[:-5], title, desc, x).replace('</style>', PF_CSS + '</style>', 1).replace('</body>', PF_JS + '</body>', 1)

for k, p in enumerate(PORTAFOLIO):
    open(OUT + _pf_url(p), 'w').write(pag_ficha(p, k))

# página índice
_pi = top('Portafolio', 'Negocios que acompaño.', 'Una ficha por cuenta.', 'Lo que hicimos en cada una, paso a paso. <b class="sb">Sin ventas no hay negocio.</b>', centro=True)
_pi += '<section class="blk" style="padding-top:24px"><div class="blk-w"><div class="pf-ch chips">' + ''.join(
    ('<i class="pf-sep"></i>' if k == '|' else f'<button type="button" data-f="{k}" aria-pressed="{"true" if not k else "false"}">{(f'<span class="pf-bd" aria-hidden="true">{_PF_FLAG[k]}</span>' if k in _PF_PAIS else "")}{t}</button>') for k, t in PF_FILTROS) + '</div><div class="pf-g idx">' + ''.join(pf_card(p, i) for i, p in enumerate(PORTAFOLIO)) + '</div></div></section>'
_pi += '<section class="blk alt tech"><div class="blk-w"><div class="pf-num">' + ''.join(f'<div class="rv">{_pf_num(v)}<span>{t}</span><em>{e}</em></div>' for v, t, e in [
    ('12,3x', 'retorno en un mes', 'clínica estética en Miami'), ('6', 'países con negocios que acompaño', 'Canadá, EE. UU., España, México, Uruguay y Cuba'), ('+10', 'años en publicidad y ventas', 'agencias y consultora propia')]) + '</div></div></section>'
_pi += b_cierre(None, None)
open(OUT + 'portafolio.html', 'w').write(pagina2('portafolio', 'Portafolio: negocios que acompaño | Yinet Jiménez',
    'Casos reales de Yinet Jiménez: clínicas, tiendas online, fotografía, viajes y eventos. Lo que hicimos en cada cuenta: publicidad, CRM, webs e IA aplicada a negocios.', _pi).replace('</style>', PF_CSS + '</style>', 1).replace('</body>', PF_JS + '</body>', 1))
print('portafolio ok', len(PORTAFOLIO))
