# ── Consumo por ciudad y 10 preguntas frecuentes por ciudad (28-nov-2026). Se ejecuta después de mercado.py ──
# Fuentes en /mnt/project-files/web-yinet/estudio-mercado/consumo-por-ciudad.md
# ENIGH 2024 (INEGI), gasto corriente monetario trimestral por hogar, por estado.
ENIGH = {
 'Nacional': (77864, 47674, {'Alimentos y bebidas': 37.7, 'Transporte y comunicaciones': 19.5, 'Educación y esparcimiento': 9.6, 'Vivienda y servicios': 9.1, 'Cuidado personal': 7.8}),
 'Guanajuato': (74545, 45570, {'Alimentos y bebidas': 37.6, 'Transporte y comunicaciones': 19.3, 'Educación y esparcimiento': 10.3, 'Vivienda y servicios': 8.1, 'Cuidado personal': 8.1}),
 'Querétaro': (97615, 61593, {'Alimentos y bebidas': 34.8, 'Transporte y comunicaciones': 20.3, 'Educación y esparcimiento': 11.8, 'Vivienda y servicios': 9.7, 'Cuidado personal': 7.6}),
 'Aguascalientes': (89819, 53870, {'Alimentos y bebidas': 34.0, 'Transporte y comunicaciones': 21.8, 'Educación y esparcimiento': 11.2, 'Vivienda y servicios': 8.5, 'Cuidado personal': 8.1}),
}
IC.update({
 'calendar': '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>',
 'wallet': '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
 'bulb': '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
})

# slug: dict(dato=(cifra, texto, fuente), zonas=[(nombre, qué se compra)], temp=[(cuándo, qué, cifra)], lectura=[...])
CONSUMO = {
'celaya': dict(
  dato=('10 a 24 años', 'es el grupo de edad más grande de Celaya. Una ciudad joven que estudia y compra.', 'DataMéxico, Censo 2020'),
  zonas=[('Mercado Morelos', 'Abarrotes, flores, carne, queso y antojitos. 180 locatarios desde hace más de un siglo.'),
         ('Mercado de Cañitos', 'Frutas, semillas, abarrotes, ropa y la cajeta de leche de cabra.'),
         ('Plaza Zona Celaya', 'Abrió en 2024 en la Glorieta Fundadores: supermercado, cine y gimnasio. El comercio se mueve al poniente.'),
         ('Casa del Diezmo', 'Tianguis de artesanos una vez al mes.')],
  temp=[('Julio y agosto', 'Regreso a clases', 'escuelas, uniformes y útiles'), ('Noviembre', 'Buen Fin', '+30 % en ventas en Guanajuato en 2025'), ('Diciembre', 'Fiestas y aguinaldo', 'restaurantes, regalos y eventos')],
  lectura=['Ciudad joven: escuelas, universidades y academias de idiomas tienen mercado todo el año.', 'El comercio nuevo crece hacia el poniente. Ahí conviene apuntar la publicidad local.', 'La gente compra cada vez más a domicilio y en línea: tienda y WhatsApp bien atendidos venden.'],
  faq=[
   ('¿Qué busca la gente de Celaya en Google antes de contratar?', 'Escribe el servicio y la ciudad. Son pocas búsquedas, pero de gente lista para contratar: ahí tienes que aparecer.'),
   ('¿Cuánto cuesta un clic de Google en Celaya?', 'Menos que en Querétaro o León. En “publicidad” la puja alta ronda los 2,8 dólares, y hay palabras de compra mucho más baratas.'),
   ('¿Me conviene anunciarme si mi negocio está en el centro de Celaya?', 'Sí, pero con un radio corto. Quien busca cerca abre el mapa de Google: fotos, horario y reseñas pesan más que cualquier anuncio.'),
   ('¿Cómo vendo más en el Buen Fin en Celaya?', 'Prepara la oferta en octubre, avisa primero a tus clientes y anuncia solo en la ciudad. En 2025 las ventas en Guanajuato subieron 30 %.'),
   ('¿Qué hago si me escriben muchos y nadie compra?', 'Revisa qué pasa después del mensaje. Casi siempre el problema es el seguimiento: un CRM sencillo con avisos cambia el cierre.'),
   ('¿Puedo vender en todo el Bajío desde Celaya?', 'Sí. Celaya está en medio: Querétaro, León e Irapuato quedan cerca. Se separa una campaña por ciudad para saber cuánto cuesta cada cliente.'),
   ('¿Necesito página web o me bastan las redes?', 'Las redes te dan a conocer; la página te da confianza y te encuentra en Google. Juntas venden más que separadas.'),
   ('¿Cuánto debo invertir al mes para empezar en Celaya?', 'Primero calculamos cuánto vale un cliente para ti. Con eso sale el presupuesto, no al revés. En el diagnóstico te doy el número.'),
   ('¿En qué red está la gente de Celaya?', 'Facebook sigue mandando para el público adulto; Instagram, para los más jóvenes. El grupo de edad más grande de Celaya tiene entre 10 y 24 años.'),
   ('¿Cómo sé si mi publicidad está funcionando?', 'Con un tablero que te diga de dónde vino cada cliente y cuánto te costó. Si solo ves “me gusta”, no lo sabes.')]),
'queretaro': dict(
  dato=('$97 615', 'ingreso promedio de un hogar de Querétaro cada tres meses. El más alto del Bajío: 25 % arriba del país.', 'INEGI, ENIGH 2024'),
  zonas=[('Cerca de 40 centros comerciales', 'Grandes plazas como Antea y las de Juriquilla. Viene otra en camino.'),
         ('Juriquilla, El Marqués y Corregidora', 'Las zonas que más crecen: casas nuevas, escuelas, clínicas y plazas.'),
         ('Central de Abastos', 'El abasto de la ciudad: frutas, verduras y abarrotes, con cerca de 2 000 trabajadores.'),
         ('Centro Histórico', 'Restaurantes, turismo y comercio de toda la vida.')],
  temp=[('Julio y agosto', 'Regreso a clases', 'cerca de $6 000 por familia en México'), ('Noviembre', 'Buen Fin', '$2 350 millones en 2025, ticket promedio de $5 000'), ('Todo el año', 'Mudanzas y empresas nuevas', 'casas, escuelas y despachos')],
  lectura=['Aquí sí se paga por calidad: escuelas, clínicas, inmobiliarias y despachos pueden venderse como premium.', 'En el Buen Fin manda el pago a meses sin intereses. Arma la oferta con eso.', 'Las colonias nuevas son donde más se compra casa y se busca escuela: ahí va la publicidad.'],
  faq=[
   ('¿Cuánto cuesta anunciarse en Google en Querétaro?', 'Es la ciudad más cara del Bajío: “marketing digital Querétaro” llega a 10 dólares por clic. Por eso no compro búsquedas genéricas, solo las de compra.'),
   ('¿Qué contrato: agencia o consultora en Querétaro?', 'Si quieres que alguien ejecute, agencia. Si quieres que alguien responda por las ventas, de la publicidad al cierre, consultora.'),
   ('¿Cómo elijo quién me lleve la publicidad en Querétaro?', 'Pregunta qué te va a reportar. Si no habla de clientes y de costo por cliente, no habla de tu negocio.'),
   ('¿Me conviene un CRM si mi negocio es pequeño?', 'Sí. En Querétaro se buscan miles de veces al mes CRM y HubSpot porque el problema ya no es atraer, es dar seguimiento.'),
   ('¿Puedo cobrar más caro en Querétaro?', 'Sí, si lo demuestras. Los hogares de Querétaro tienen el ingreso más alto del Bajío: aquí se paga por calidad cuando se ve.'),
   ('¿Qué ofrezco en el Buen Fin en Querétaro?', 'Meses sin intereses. Fue lo más pedido en 2025, con un ticket promedio de 5 000 pesos.'),
   ('¿Dónde me anuncio si mis clientes viven en las zonas nuevas?', 'Juriquilla, El Marqués y Corregidora son las que más crecen. Se segmenta por zona y se mide cuánto cuesta cada cliente en cada una.'),
   ('¿Funciona Meta Ads en Querétaro?', 'Sí, bien segmentado por zona y edad. Hay mucha competencia: gana el que responde rápido y muestra casos reales.'),
   ('¿Puedo competir con las cadenas grandes de Querétaro?', 'Sí, en lo local. Ellas pelean palabras caras; tú puedes ganar en tu colonia, en el mapa y en el trato.'),
   ('¿Cómo trabajas con un negocio de Querétaro?', 'En línea, con un tablero de números compartido y seguimiento cada semana. Lo que se mide son tus ventas.')]),
'leon': dict(
  dato=('41 %', 'de las ventas del Buen Fin en León podrían ser en línea, contra 21 % el año anterior, según la Canaco.', 'Canaco León, 2026'),
  zonas=[('Zona Piel', 'Cerca de 4 500 negocios y más de 100 plazas junto a la Central de Autobuses: calzado, bolsas y chamarras.'),
         ('Unos 20 centros comerciales', 'Se llenan de gimnasios, consultorios, estéticas y áreas para niños.'),
         ('Mercado La República y Mercado Aldama', 'Abarrotes, carne y tortillas hechas a mano; piel y calzado.'),
         ('Central de Abastos', 'Abastece a Guanajuato, Aguascalientes y Jalisco.')],
  temp=[('Enero y febrero', 'Feria de León', 'más de 6,7 millones de visitantes en 2025'), ('Noviembre', 'Buen Fin', '$514 millones esperados en 2026'), ('Julio y agosto', 'Regreso a clases', 'zapatos, uniformes y escuelas')],
  lectura=['La venta en línea casi se duplica: tienda online, catálogo y WhatsApp ya no son opcionales.', 'La Feria y el Buen Fin son las dos grandes temporadas: hoteles, restaurantes y eventos deben planear con tiempo.', 'Las plazas se vuelven centros de servicios: buena señal para clínicas y escuelas.'],
  faq=[
   ('¿Cómo empiezo a vender en línea desde León?', 'Tienda online con fotos reales, catálogo en Meta Ads y una forma fácil de cerrar. La Canaco espera que la venta en línea pase de 21 % a 41 %.'),
   ('¿Shopify o vender solo por redes?', 'Shopify si quieres cobrar solo y crecer. En León se busca Shopify miles de veces al mes: tu competencia ya se está moviendo.'),
   ('¿Cómo destaco si hay cientos de negocios como el mío?', 'Con marca propia y presencia en línea. El que solo espera al cliente de paso, compite por precio.'),
   ('¿Cuánto cuesta anunciarse en Facebook en León?', 'Depende del producto y la temporada. Lo importante es medir cuánto te cuesta cada venta, no cada clic.'),
   ('¿Cómo aprovecho la Feria de León?', 'Anuncia desde diciembre a quien viene de fuera. Son más de 6 millones de visitas en pocas semanas.'),
   ('¿Qué conviene más en León: Google o Instagram?', 'Instagram para que vean lo que vendes, Google para quien ya sabe lo que quiere. Casi siempre, los dos.'),
   ('¿Vendo al mayoreo o al cliente final?', 'Al cliente final ganas más margen y un cliente que vuelve. En línea, eso se puede medir y repetir.'),
   ('¿Qué hago en el Buen Fin en León?', 'Únete con tiempo y vende también en línea. En 2026 se esperan 514 millones de pesos en la ciudad.'),
   ('¿Cómo sé si mi publicidad en León está funcionando?', 'Con un tablero que te diga de dónde vino cada venta y cuánto costó. Si solo ves likes, no sabes.'),
   ('¿Me sirve estar en una plaza comercial de León?', 'Te trae gente de paso. Con el mapa de Google y anuncios en la zona, conviertes esa gente en clientes que regresan.')]),
'irapuato': dict(
  dato=('820', 'negocios se registraron al Buen Fin 2025 en Irapuato, de más de 27 000. Casi nadie compite en serio.', 'Canaco Irapuato'),
  zonas=[('Mercado Hidalgo, “La Tanda”', 'Flores, frutas, abarrotes, ropa, calzado, piñatas y las fresas cristalizadas.'),
         ('Plaza Cibeles', 'El centro comercial más grande de la ciudad.'),
         ('Más de 27 000 negocios', 'La mayoría pequeños, de barrio y de trato directo.')],
  temp=[('Marzo', 'Feria de las Fresas', 'más de 500 mil visitantes proyectados en 2026'), ('Noviembre', 'Buen Fin', 'hasta $1 200 millones proyectados en 2026'), ('Julio y agosto', 'Regreso a clases', 'uniformes, útiles, inscripciones y colegiaturas')],
  lectura=['Cliente que cuida el precio: ofertas claras, meses sin intereses y paquetes funcionan mejor que el lujo.', 'Muy pocos negocios se anuncian bien. Estar en línea ya es ventaja.', 'La Feria en marzo y el Buen Fin en noviembre son las dos ventanas fuertes del año.'],
  faq=[
   ('¿Dónde me anuncio para que me encuentren en Irapuato?', 'Primero en el mapa de Google, después en Facebook. Y en Google Ads con la palabra que aquí sí se usa: “publicidad”, no “marketing digital”.'),
   ('¿Cómo aprovecho la Feria de las Fresas?', 'Anuncia dos semanas antes a la gente de Irapuato y de los alrededores. Son más de 500 mil visitantes en pocos días.'),
   ('¿Vale la pena entrar al Buen Fin en Irapuato?', 'Sí. De más de 27 000 negocios solo se registraron unos 820 en 2025. Competencia hay poca.'),
   ('¿Qué se vende más en el Buen Fin en Irapuato?', 'Electrónica, línea blanca, ropa, calzado y abarrotes, según la Canaco. Si vendes otra cosa, una buena oferta destaca más.'),
   ('¿Cómo vendo si mis clientes cuidan mucho el precio?', 'Con paquetes y pagos a meses, no con descuentos sin fin. El cliente de Irapuato compara, pero es fiel cuando lo atienden bien.'),
   ('¿Cuánto cuesta un clic en Irapuato?', 'Entre 0,62 y 4,92 dólares en “publicidad Irapuato”. Pocas búsquedas, pero de gente que quiere contratar.'),
   ('¿Sirve TikTok para un negocio de Irapuato?', 'Solo si vendes al consumidor y alguien graba cada semana. Si no, mejor Facebook y el mapa.'),
   ('¿Necesito página web si ya tengo Facebook?', 'Sí, si quieres que Google te encuentre. Una página rápida, en el celular y con una forma clara de contactarte.'),
   ('¿Cómo pido reseñas a mis clientes?', 'Al terminar la venta, con el enlace directo. Diez reseñas reales cambian cómo te ve Google.'),
   ('¿Me atiendes si estoy en Irapuato?', 'Sí. Trabajo en línea con negocios de todo el Bajío, con reuniones y un tablero de números compartido.')]),
'salamanca': dict(
  dato=('Más de 100', 'negocios entraron al Buen Fin 2025 en Salamanca. Muy pocos se anuncian en serio: hay espacio para destacar.', 'Meganoticias, 2025'),
  zonas=[('Mercado Tomasa Esteves', 'Abierto los 365 días: frutas, comida, ropa, dulces, tule y orfebrería.'),
         ('Mercado Barahona', 'El otro mercado tradicional de la ciudad.'),
         ('Mercado nuevo en el sur', 'Complejo comercial con estacionamiento y plaza cívica, previsto para octubre de 2027.')],
  temp=[('Noviembre', 'Buen Fin', 'descuentos de 30 a 70 %'), ('Julio y agosto', 'Regreso a clases', 'escuelas y uniformes'), ('2027', 'Mercado nuevo', 'el comercio se moverá al sur')],
  lectura=['Aquí se compra en el mercado y por recomendación: reseñas y testimonios valen oro.', 'Muy pocos negocios se anuncian en línea. El que empiece primero se queda con la búsqueda local.', 'Con el mercado nuevo, el sur de la ciudad va a ganar movimiento.'],
  faq=[
   ('¿Cómo consigo clientes en Salamanca sin pagar anuncios?', 'Con el mapa de Google bien hecho: fotos reales, horario, servicios y reseñas. En Salamanca casi nadie lo cuida.'),
   ('¿Por qué no me conviene Google Ads con el nombre de Salamanca?', 'Porque casi nadie lo escribe: menos de 10 búsquedas al mes por servicio. Te anuncias por lo que vendes, no por la ciudad.'),
   ('¿Necesito estar en redes todos los días?', 'No. Necesitas confianza: una página clara, el mapa de Google y casos reales pesan más que publicar a diario.'),
   ('¿Vale la pena el Buen Fin en Salamanca?', 'Sí, porque participan pocos. Con una oferta clara y anuncios en la ciudad, destacas fácil.'),
   ('¿Qué pasa con el comercio cuando abra el mercado nuevo?', 'El sur ganará movimiento en 2027. Si tienes local, conviene estar en el mapa de Google desde antes.'),
   ('¿Cómo pido reseñas sin incomodar?', 'Al terminar la venta, por mensaje, con el enlace directo. Diez reseñas reales cambian cómo te ve Google.'),
   ('¿Sirve Facebook en Salamanca?', 'Sí. Es donde está la gente adulta de la ciudad, la que decide las compras. Fotos reales y un botón para contactarte.'),
   ('¿Qué hago con los mensajes que llegan de noche?', 'Una respuesta automática que agende o pida datos, y seguimiento al día siguiente. Ningún mensaje sin respuesta.'),
   ('¿Cuánto tarda en verse resultado?', 'En el mapa, semanas. En anuncios, días, si tu negocio responde rápido. Lo que importa es medir cada cliente.'),
   ('¿Puedo vender fuera de Salamanca?', 'Sí. Irapuato, Celaya y León están a minutos. Se separa una campaña por ciudad y se mide cuál deja más.')]),
'salvatierra': dict(
  dato=('6 fiestas', 'al año llenan Salvatierra: Candelaria, Rock Fest, la Larga y la Quesadilla, Salvabluesjazz, la Marquesada y el Buen Temporal.', 'Sectur Guanajuato'),
  zonas=[('Mercado Hidalgo', 'Estructura de hierro de 1910. Las famosas “largas” y el abasto de frutas, carne y especias.'),
         ('Licores y vinos de la región', 'Productores locales que venden a visitantes.'),
         ('Artesanía', 'Papel maché y bordados de San Pedro de los Naranjos.')],
  temp=[('Enero y febrero', 'Feria de la Candelaria', 'conciertos gratis y visitantes de todo el Bajío'), ('Junio', 'Festival de la Larga y la Quesadilla', 'restaurantes y comida'), ('Julio a noviembre', 'Salvabluesjazz, Marquesada, Buen Temporal', 'hospedaje y eventos')],
  lectura=['Las fiestas son el calendario de ventas: restaurantes, hospedaje y eventos deben anunciarse antes de cada una.', 'Muchas familias reciben dinero de Estados Unidos: viajes, regalos y servicios para ellas tienen mercado.', 'Ciudad chica y de confianza: reseñas y recomendaciones mandan.'],
  faq=[
   ('¿Cómo atraigo a los visitantes que llegan a Salvatierra?', 'Mapa de Google con fotos reales y anuncios a la gente del Bajío antes de cada fiesta. Las “largas” ya traen gente: haz que te encuentren.'),
   ('¿Cuándo me conviene anunciarme en Salvatierra?', 'Antes de la Candelaria, en enero, y antes de cada festival. Son las semanas con más visitantes.'),
   ('¿Vale la pena el marketing digital en un Pueblo Mágico?', 'Sí. Hay poca competencia en línea: con poca inversión puedes salir primero en Google y en el mapa.'),
   ('¿Cómo vendo en temporada baja?', 'Con ofertas para la gente de Celaya, Querétaro y León, y una lista de clientes a quien avisar. El que ya te compró, vuelve.'),
   ('¿Puedo vender fuera de Salvatierra?', 'Sí, con una tienda online sencilla y envíos. El visitante que te conoció aquí te puede volver a comprar desde su casa.'),
   ('¿Sirve Instagram para mi negocio en Salvatierra?', 'Para el turista, sí: elige por la foto. Para la gente del pueblo, manda Facebook.'),
   ('¿Cómo uso WhatsApp sin que me bloqueen?', 'Escribe solo a quien te dio permiso: listas de clientes y avisos de temporada. El envío masivo a desconocidos bloquea tu número.'),
   ('¿Le puedo vender a las familias con parientes en Estados Unidos?', 'Sí. Salvatierra recibe más de 35 millones de dólares al año en remesas: hay quien compra desde allá para su familia de aquí.'),
   ('¿Necesito página web si ya tengo Facebook?', 'Sí, si quieres que Google te encuentre. Una página rápida da confianza a quien no te conoce.'),
   ('¿Me atiendes si mi negocio es pequeño?', 'Trabajo con pocas empresas al mes que van en serio. En el diagnóstico vemos si tus números dan para crecer.')]),
'san-juan-del-rio': dict(
  dato=('36 %', 'de las compras del Buen Fin 2025 en San Juan del Río se hicieron en línea.', 'Canaco San Juan del Río'),
  zonas=[('Mercado Reforma', 'El mercado tradicional más importante de la ciudad.'),
         ('Comercio del centro', 'Ropa, calzado, electrónica y línea blanca: lo que más se vende en temporada.'),
         ('Entre Querétaro y la Ciudad de México', 'Familias nuevas que llegan a vivir y buscan casa, escuela y clínica.')],
  temp=[('Julio y agosto', 'Regreso a clases', 'cerca de $800 millones estimados en 2025'), ('Noviembre', 'Buen Fin', '$225 millones en 2025, 70 % de los negocios participó'), ('Junio', 'Día del Padre', 'ropa, calzado y restaurantes')],
  lectura=['El regreso a clases mueve más dinero que el Buen Fin: escuelas, uniformes y calzado deben planear desde mayo.', 'Un tercio de las compras ya es en línea: tienda y WhatsApp bien atendidos venden.', 'Llegan familias nuevas cada año: inmobiliarias, escuelas y clínicas tienen clientes que aún no conocen a nadie.'],
  faq=[
   ('¿Cuál es la temporada más fuerte en San Juan del Río?', 'El regreso a clases: mueve cerca de 800 millones de pesos en la ciudad, más que el Buen Fin.'),
   ('¿Cómo le vendo a las familias que se mudan a San Juan del Río?', 'Con anuncios para la gente nueva de la zona y respuesta inmediata. Quien se muda no conoce a nadie: confía en lo que ve en Google.'),
   ('¿Se compra en línea en San Juan del Río?', 'Sí. En el Buen Fin 2025, el 36 % de las compras fueron en línea, según la Canaco.'),
   ('¿Me anuncio en San Juan del Río o en Querétaro?', 'Depende de dónde están tus clientes. Se separa una campaña por ciudad para saber cuánto cuesta cada uno.'),
   ('¿Funciona el Buen Fin para servicios?', 'Sí. Siete de cada diez negocios participaron en 2025. Paquetes y meses sin intereses funcionan también para servicios.'),
   ('¿Qué busca la gente de San Juan del Río en Google?', 'Lo que necesita, con el nombre de la ciudad. Ahí hay que aparecer, en el anuncio y en el mapa.'),
   ('¿Necesito un CRM?', 'Si se te olvida llamar a un cliente, sí. Un CRM sencillo con avisos evita que se enfríe una venta.'),
   ('¿Cómo aprovecho el Día del Padre?', 'Ofertas claras para regalo, anunciadas una semana antes a la gente de la ciudad. La Canaco esperaba hasta 20 % más ventas.'),
   ('¿Haces páginas web para negocios de San Juan del Río?', 'Sí: rápidas, en el celular y hechas para que te escriban. HTML, WordPress o Shopify, según lo que vendas.'),
   ('¿Cuánto tarda en llegar el primer cliente?', 'Con anuncios, días, si respondes rápido. Con el mapa de Google, semanas. Desde el inicio medimos cada uno.')]),
'san-miguel-de-allende': dict(
  dato=('907 bodas', 'se celebraron en San Miguel de Allende en 2025. Cada una mueve entre 1,2 y 1,5 millones de pesos.', 'Guanajuato Informa'),
  zonas=[('Mercado de Artesanías', 'Abierto los 365 días: latón, madera, papel maché, vidrio y cerámica.'),
         ('Mercado Ignacio Ramírez', 'Flores, frutas y comida para la gente de la ciudad.'),
         ('Tianguis La Placita', 'Martes y domingos: ropa, antigüedades y muebles.'),
         ('Hoteles boutique y residencias', 'Llegan marcas nuevas de hotelería y desarrollos de lujo.')],
  temp=[('Diciembre y enero', 'Navidad y Reyes', '100 % de ocupación hotelera y $1 502 millones'), ('Todo el año', 'Temporada de bodas', 'más de $2 000 millones al año'), ('Otoño', 'Festivales', 'cine, arte y turismo internacional')],
  lectura=['Bodas y eventos son el gran negocio: salones, organizadores, banquetes, hoteles y agencias de viajes.', 'Cliente bilingüe y de alto poder de compra: páginas en español e inglés y posicionamiento premium.', 'Diciembre llena la ciudad: hay que vender las reservas desde septiembre.'],
  faq=[
   ('¿Necesito página en inglés en San Miguel?', 'Sí. Muchos clientes son extranjeros o viven fuera. Una página por idioma, no un traductor automático.'),
   ('¿Cuándo vendo la temporada de diciembre?', 'Desde septiembre. En Navidad y Reyes la ocupación llega a 100 %: quien reserva temprano, reserva contigo.'),
   ('¿Cuánto cuesta anunciarse en San Miguel de Allende?', 'Poco: “publicidad San Miguel de Allende” tiene de 100 a mil búsquedas al mes y el clic va de 0,70 a 2,15 dólares.'),
   ('¿Cómo le vendo a extranjeros desde San Miguel?', 'Página bilingüe, anuncios en Estados Unidos y Canadá, y seguimiento con CRM. Es una venta larga: el seguimiento decide.'),
   ('¿Sirve Facebook en San Miguel?', 'Para la gente de la ciudad, sí. El turista y el extranjero te encuentran en Instagram y en Google.'),
   ('¿Cómo vendo entre semana, cuando no hay turistas?', 'Mapa de Google con reseñas en dos idiomas y anuncios a quien ya está de visita o vive en la ciudad.'),
   ('¿Puedo vender en línea desde San Miguel?', 'Sí. El visitante que te compró aquí puede volver a comprar desde su casa, con una tienda online y envíos.'),
   ('¿Cómo cobro sin perder dinero en comisiones?', 'Con venta directa en tu página. Las plataformas ayudan a que te conozcan; tu página, a ganar más.'),
   ('¿Cuánto mueve una temporada alta en San Miguel?', 'Solo la Navidad dejó 1 502 millones de pesos y más de 400 mil visitantes. El que se anuncia antes, se lleva más.'),
   ('¿Respondes por las ventas o solo por los anuncios?', 'Por todo el camino: publicidad, atención y seguimiento, para que cada cotización tenga respuesta y cierre.')]),
'aguascalientes': dict(
  dato=('8,5 millones', 'de visitas tuvo la Feria Nacional de San Marcos 2025, con más de 10 000 millones de pesos de derrama.', 'Universidad Panamericana, 2025'),
  zonas=[('Altaria', 'Más de 145 tiendas, cines, supermercado y gimnasio.'),
         ('Mercados del centro', 'Juárez para la birria, Terán para flores y plantas, Morelos para comida.'),
         ('Centro de Abastos y Centro Comercial Agropecuario', 'El abasto de la ciudad, al norte.'),
         ('Plazas de barrio', 'Crecen cerca de escuelas y zonas de trabajo.')],
  temp=[('Abril y mayo', 'Feria de San Marcos', 'más de 8,5 millones de visitas'), ('Noviembre', 'Buen Fin', '$1 400 millones en 2024, 70 % en hogar y electrónica'), ('Julio y agosto', 'Regreso a clases', 'escuelas y uniformes')],
  lectura=['La Feria manda en el año: hoteles, restaurantes, eventos y viajes deben vender desde febrero.', 'En el Buen Fin se compra sobre todo para la casa: muebles, decoración y electrónica tienen su mejor mes.', 'Las plazas de barrio cerca de escuelas son buen lugar para clínicas y escuelas nuevas.'],
  faq=[
   ('¿Cómo aprovecho la Feria de San Marcos?', 'Vende desde febrero, con paquetes y anuncios para quien viene de fuera. Son más de 8 millones de visitas en pocas semanas.'),
   ('¿Qué agencia de publicidad contrato en Aguascalientes?', 'Una que te reporte clientes y costo por cliente, no likes. Y que responda por la venta, no solo por el anuncio.'),
   ('¿Cuánto cuesta anunciarse en Google en Aguascalientes?', 'Poco: hay cinco búsquedas de compra con el nombre de la ciudad y el clic va de 0,34 a 3,12 dólares.'),
   ('¿Qué se vende más en el Buen Fin en Aguascalientes?', 'Siete de cada diez pesos se fueron a hogar, electrónica y pantallas en 2024. Si vendes otra cosa, prepara la oferta con tiempo.'),
   ('¿Gastan más las familias de Aguascalientes?', 'Su ingreso está arriba del promedio del país y gastan más en educación y transporte. Se paga por calidad cuando se ve.'),
   ('¿Puedo medir qué sucursal vende más con la publicidad?', 'Sí. Se separan campañas, se marca el origen de cada cliente y lo ves en un tablero por sucursal.'),
   ('¿Funciona Meta Ads en Aguascalientes?', 'Sí. Facebook para el público adulto que decide las compras e Instagram para marcas y servicios premium.'),
   ('¿Cuánto debo invertir al mes para empezar?', 'Primero calculamos cuánto vale un cliente para ti. Con eso sale el presupuesto. En el diagnóstico te doy el número.'),
   ('¿Haces administración y control financiero?', 'Sí. Ordeno flujo de caja, gastos y metas en un tablero, con IA aplicada a la administración.'),
   ('¿Diseñas páginas web en Aguascalientes?', 'Sí: “diseño web Aguascalientes” se busca cada mes. Páginas rápidas, en el celular y hechas para vender.')]),
}

def b_consumo(c):
    s = c['slug']; n = c['nom']; d = CONSUMO[s]; ft = FOTO_C[s]
    cifra, txt, fuente = d['dato']
    zonas = ''.join(f'<li>{svg("pin","","1.7")}<div><b>{z}</b><span>{q}</span></div></li>' for z, q in d['zonas'])
    foto = (f'<figure class="cf"><img src="img/ciudad-{s}.jpg" alt="{ft[0]}" width="1200" height="800" loading="lazy" decoding="async">'
            f'<figcaption>{ft[0]} · Foto: {ft[1]}, <a href="{ft[3]}" rel="license noopener">{ft[2]}</a></figcaption></figure>')
    return (f'<section class="blk"><div class="blk-w"><p class="tag">Consumo · {n}</p><h2>Cómo compra<br><span class="gt">{n}.</span></h2>'
            f'<div class="cz">{foto}<div><div class="cz-d"><b>{cifra}</b><span>{txt}</span><small>{fuente}</small></div><ul class="cz-l">{zonas}</ul></div></div></div></section>')

def b_temporadas(c):
    s = c['slug']; n = c['nom']; d = CONSUMO[s]; e = c['edo']
    ing, gas, rub = ENIGH[e]; _, _, nac = ENIGH['Nacional']
    _M = ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
    _o = lambda t: _M.index(t[0].split()[0].lower()) if t[0].split()[0].lower() in _M else 99
    tl = ''.join(f'<li>{svg("calendar","","1.7")}<small>{a}</small><b>{b}</b><span>{x}</span></li>' for a, b, x in sorted(d['temp'], key=_o))
    mx = max(max(rub.values()), max(nac.values()))
    bars = ''.join(f'<li><span>{k}</span><div class="gb"><i class="g1" style="--w:{v/mx*100:.1f}%"></i><em>{str(v).replace(".", ",")} %</em></div><div class="gb"><i class="g2" style="--w:{nac[k]/mx*100:.1f}%"></i><em>{str(nac[k]).replace(".", ",")} %</em></div></li>' for k, v in rub.items())
    lec = ''.join(f'<li>{t}</li>' for t in d['lectura'])
    return (f'<section class="blk alt tech"><div class="blk-w"><p class="tag">Temporadas · {n}</p><h2>Cuándo se vende<br><span class="gt">en {n}.</span></h2><ul class="tl">{tl}</ul>'
            f'<div class="gh"><div><h3>En qué gasta un hogar de {e}</h3><p class="gh-k"><i class="k1"></i>{e} <i class="k2"></i>México</p><ul class="gbl">{bars}</ul>'
            f'<p class="fnt">INEGI, ENIGH 2024: gasto corriente monetario por trimestre. Ingreso promedio de un hogar de {e}: ${fmt(ing)} cada tres meses (México: ${fmt(77864)}).</p></div>'
            f'<div class="lec"><p class="tag">{svg("bulb","","1.7")} Mi lectura</p><ul>{lec}</ul></div></div></div></section>')

CONS_CSS = r'''
.cz{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:36px;margin-top:34px;align-items:start}
.cf{margin:0;border-radius:24px;overflow:hidden;background:var(--tint);box-shadow:0 30px 60px -40px rgba(90,40,20,.4)}
.cf img{display:block;width:100%;height:auto;aspect-ratio:3/2}
.cf figcaption{font-size:12px;color:var(--muted);padding:10px 16px;background:#fff}.cf figcaption a{color:var(--muted)}
.cz-d{background:var(--dark);color:#fff;border-radius:24px;padding:24px;display:flex;flex-direction:column;gap:6px}
.cz-d b{font:600 clamp(32px,4vw,44px)/1 "Inter Tight",sans-serif;letter-spacing:-.04em;color:var(--acc)}
.cz-d span{font-size:16px;line-height:1.45;text-wrap:pretty}.cz-d small{font:500 11.5px "JetBrains Mono",monospace;color:rgba(255,255,255,.55);margin-top:6px}
.cz-l{list-style:none;margin:18px 0 0;padding:0;display:flex;flex-direction:column;gap:14px}
.cz-l li{display:flex;gap:12px;align-items:flex-start}.cz-l svg{width:22px;height:22px;color:var(--acc2);flex:none;margin-top:2px}
.cz-l b{display:block;font:600 17px "Inter Tight",sans-serif;letter-spacing:-.01em}.cz-l span{display:block;font-size:15px;line-height:1.45;color:var(--muted);text-wrap:pretty}
.gh .fnt{margin-top:16px}
.tl{list-style:none;margin:34px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.tl li{background:#fff;border:1px solid var(--line);border-radius:22px;padding:22px;display:flex;flex-direction:column;gap:6px}
.tl svg{width:24px;height:24px;color:var(--acc2);margin-bottom:6px}.tl small{font:500 12px "JetBrains Mono",monospace;color:var(--acc2);text-transform:uppercase;letter-spacing:.05em}
.tl b{font:600 19px "Inter Tight",sans-serif;letter-spacing:-.02em}.tl span{font-size:14.5px;color:var(--muted)}
.gh{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:24px;margin-top:24px}
.gh>div:first-child{background:#fff;border:1px solid var(--line);border-radius:24px;padding:26px}
.gh h3{font:600 20px "Inter Tight",sans-serif;letter-spacing:-.02em;margin:0}
.gh-k{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--muted);margin:10px 0 0}.gh-k i{width:12px;height:12px;border-radius:3px;display:inline-block}.gh-k .k2{margin-left:10px}
.k1,.g1{background:linear-gradient(90deg,var(--acc),var(--acc2))}.k2,.g2{background:var(--line)}
.gbl{list-style:none;margin:18px 0 0;padding:0;display:flex;flex-direction:column;gap:14px}
.gbl li>span{font-size:14px;font-weight:600;display:block;margin-bottom:6px}
.gb{display:grid;grid-template-columns:minmax(0,1fr) 50px;align-items:center;gap:10px;margin-top:4px}.gb i{display:block;height:10px;border-radius:99px;width:var(--w);transform-origin:left;animation:cbg linear both;animation-timeline:view();animation-range:entry 5% cover 35%}
.gb em{text-align:right;font-style:normal;font-size:12.5px;color:var(--muted);white-space:nowrap}
.lec{align-self:start;background:var(--dark);color:#fff;border-radius:24px;padding:26px}
.lec .tag{display:flex;align-items:center;gap:8px;color:var(--acc)}.lec .tag svg{width:18px;height:18px}
.lec ul{margin:14px 0 0;padding:0 0 0 18px;display:flex;flex-direction:column;gap:12px}.lec li{font-size:15.5px;line-height:1.45;text-wrap:pretty}.lec li::marker{color:var(--acc)}
@media (max-width:860px){.cz,.gh{grid-template-columns:minmax(0,1fr)}.tl{grid-template-columns:minmax(0,1fr)}}
@media (prefers-reduced-motion:reduce){.gb i{animation:none}}
'''
