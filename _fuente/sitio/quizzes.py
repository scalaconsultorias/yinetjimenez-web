# Diagnósticos interactivos de los posts (directiva "!quiz nombre" en art/*.txt)
QUIZ = {
'claude-o-chatgpt': quiz('¿Claude o ChatGPT para tu negocio?', [
    ('¿Qué vas a hacer más con la IA?', [('Escribir y revisar textos largos', 2), ('Analizar documentos y hojas de cálculo', 2), ('Crear imágenes', 0), ('Un poco de todo', 1)]),
    ('¿Cuánto pesa el tono y la precisión en lo que entregas?', [('Mucho: contratos, propuestas, reportes', 2), ('Algo', 1), ('Poco', 0)]),
    ('¿Vas a trabajar con manuales, políticas y archivos de tu empresa?', [('Sí, todos los días', 2), ('A veces', 1), ('No', 0)]),
    ('¿Necesitas voz o generar fotos y videos?', [('No', 1), ('Sí, es clave', 0)])],
    [(0, '<b>Te conviene empezar por ChatGPT</b> si lo tuyo es crear imágenes y usar voz. Para textos y análisis serios, prueba también Claude con un caso real.'),
     (4, '<b>Prueba las dos con la misma tarea.</b> Usa una propuesta o un reporte real de tu negocio y quédate con la que te ahorre más correcciones.'),
     (6, '<b>Claude es tu primera opción.</b> Para escribir, analizar documentos y trabajar con el conocimiento de tu empresa en Proyectos, es la herramienta que más uso con mis clientes.')]),
'agente-o-no': quiz('¿Tu negocio necesita un agente de IA?', [
    ('¿La tarea se repite igual muchas veces por semana?', [('Sí, decenas de veces', 2), ('Algunas veces', 1), ('Casi nunca', 0)]),
    ('¿Está escrito cómo se hace?', [('Sí, paso a paso', 2), ('Más o menos', 1), ('No, está en la cabeza de alguien', 0)]),
    ('¿Si sale mal, el daño es pequeño y se corrige rápido?', [('Sí', 2), ('Depende', 1), ('No: dinero, salud o temas legales', 0)]),
    ('¿Los datos están en un solo lugar (CRM, hojas, correo)?', [('Sí', 2), ('Repartidos', 1), ('En libretas y chats', 0)])],
    [(0, '<b>Todavía no.</b> Primero escribe el proceso y junta los datos en un solo lugar. Un agente sobre el desorden solo hace desorden más rápido.'),
     (4, '<b>Empieza con un asistente, no con un agente.</b> Que la IA prepare el borrador y una persona apruebe. Cuando funcione un mes, automatiza más.'),
     (7, '<b>Sí, es buen candidato.</b> Tarea repetida, escrita, de bajo riesgo y con datos ordenados. Define qué puede hacer solo y qué siempre pasa por una persona.')]),
'chatbot-whatsapp': quiz('¿Te conviene un chatbot con IA en WhatsApp?', [
    ('¿Cuántos mensajes recibes al día?', [('Menos de 10', 0), ('10 a 50', 1), ('Más de 50', 2)]),
    ('¿Te escriben fuera de horario?', [('Casi nunca', 0), ('A veces', 1), ('Mucho, sobre todo de noche', 2)]),
    ('¿Las preguntas se repiten (precio, ubicación, horarios, requisitos)?', [('No, cada caso es distinto', 0), ('Algunas', 1), ('Casi todas', 2)]),
    ('¿Usas un CRM donde quede registrada cada conversación?', [('No', 0), ('Estoy por empezar', 1), ('Sí', 2)])],
    [(0, '<b>Hoy no lo necesitas.</b> Con respuestas guardadas y una persona atenta basta. Mide cuántos mensajes llegan y cuánto tardas en contestar.'),
     (4, '<b>Empieza con un bot de bienvenida.</b> Que salude, haga tres preguntas y pase a una persona. Nada de inventar precios ni prometer citas.'),
     (7, '<b>Sí, y conectado a tu CRM.</b> Un bot que responda en segundos, califique y agende, con cada conversación guardada para darle seguimiento.')]),
}
