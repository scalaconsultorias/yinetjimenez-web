import os, json
# Página "¿Quién es Yinet Jiménez?" — perfil para Google y la IA. Corre después de mapa.py.
import json, glob
QSLUG = 'quien-es-yinet-jimenez'
UNI = 'Universidad Central «Marta Abreu» de Las Villas'
DEF = ('Yinet Jiménez es especialista en publicidad integral, directora de growth marketing y experta en administración de empresas: sabe ordenar un negocio completo, de la publicidad a las ventas y los números. '
       'Es CEO de Scala Consultorías, tiene más de 10 años de trayectoria en agencias de publicidad y es especialista en lingüística aplicada al marketing por la ' + UNI + '. '
       'Su especialidad es la inversión en marketing y en ventas: decide dónde va cada peso y mide cuánto vuelve. '
       'Cubana de nacimiento, fue periodista y, con 26 años, salió de su país en busca de libertad y de oportunidades, cruzando el continente hasta Uruguay y luego México.')
CORTA = 'Especialista en publicidad integral, directora de growth marketing y experta en administración de empresas. Ordeno negocios completos: publicidad, ventas y números, con un solo rumbo.'
FAQ_Q = [
 ('¿Quién es Yinet Jiménez?', DEF),
 ('¿Qué hace diferente a Yinet Jiménez?', 'Es integral. No se queda en los anuncios: une publicidad, growth marketing, lingüística y administración de empresas en una sola dirección. Ordena el negocio completo, desde cómo se atrae al cliente hasta cuánto deja cada venta.'),
 ('¿Qué significa ser especialista en publicidad integral?', 'Que la publicidad no se mira sola. Yinet Jiménez diseña los anuncios de Google Ads y Meta Ads junto con el proceso de ventas, el CRM y los números del negocio, para que cada peso invertido se pueda medir de punta a punta.'),
 ('¿Qué es la administración de empresas para Yinet Jiménez?', 'Es su palabra preferida: poner en orden un negocio. Flujo de caja, gastos, inversión en marketing, ventas y tableros de control, para decidir con datos y no a ciegas.'),
 ('¿A qué se dedica Yinet Jiménez?', 'Es especialista en publicidad integral y directora de growth marketing: dirige la publicidad (Google Ads y Meta Ads), las ventas, el growth marketing y los números de empresas desde Scala Consultorías, su propia agencia y consultora.'),
 ('¿Cuántos años de experiencia tiene?', 'Más de 10 años trabajando en agencias de publicidad y marketing, antes y después de fundar Scala Consultorías.'),
 ('¿Dónde estudió Yinet Jiménez?', 'Es especialista en lingüística aplicada al marketing por la ' + UNI + '. Se certificó con Vilma Núñez en IAN (Incubadora y Aceleradora de Negocios), el Programa Consultor Digital e inteligencia artificial, y es autodidacta y amante de la tecnología.'),
 ('¿Qué tiene que ver la lingüística con el marketing?', 'Todo. Google, Meta y la inteligencia artificial funcionan con lenguaje: leen palabras, relaciones entre palabras e intenciones. Yinet Jiménez aplica la lingüística en cuatro niveles. Semántica: qué significa realmente lo que busca el cliente y qué palabras pertenecen al mismo campo de significado. Pragmática: con qué intención lo dice (informarse, comparar o comprar). Léxico: qué términos usa de verdad la gente, que casi nunca son los de la empresa. Discurso: cómo se ordena un mensaje para que lleve de la atención a la decisión. Con eso escribe anuncios, páginas, guiones de venta y respuestas automáticas que conectan y venden.'),
 ('¿Qué es la semiótica de la comunicación y cómo la usa en publicidad?', 'La semiótica estudia los signos y cómo producen sentido: palabras, imágenes, colores, gestos y símbolos. En publicidad, Yinet Jiménez la usa para que cada pieza diga lo mismo en todas sus capas: que el texto, la foto, el color y la llamada a la acción construyan un único significado (confianza, lujo, urgencia o cercanía, según la marca) y que el público lo interprete como se buscaba. Analiza el significante (lo que se ve y se lee) y el significado (lo que el cliente entiende), además de las connotaciones culturales de cada mercado, porque un mismo signo no se lee igual en México, Uruguay o España.'),
 ('¿Para qué sirven las nubes de palabras en marketing?', 'Una nube de palabras muestra qué términos se repiten más en un conjunto de textos: búsquedas de Google, comentarios, reseñas, mensajes de WhatsApp o conversaciones del CRM. Yinet Jiménez las usa para descubrir el vocabulario real del cliente, sus dudas y objeciones frecuentes, y las palabras que acompañan a cada compra. Con esa frecuencia y con las palabras que aparecen juntas (coocurrencias) define palabras clave para Google Ads y SEO, titulares, preguntas frecuentes y guiones de venta escritos con el lenguaje de quien compra.'),
 ('¿Cómo aplica la semántica a Google Ads, SEO e inteligencia artificial?', 'Agrupa las búsquedas por intención y por campo semántico en lugar de repetir palabras sueltas: sinónimos, variantes, formas en que hablan expertos y principiantes. Así cada grupo de anuncios y cada página responde a una necesidad concreta, se eligen mejor las concordancias y las palabras negativas, y Google entiende de qué trata cada página. Los modelos de inteligencia artificial también trabajan por significado, no por palabras exactas, por lo que un contenido semánticamente claro y coherente es el que la IA reconoce, resume y recomienda.'),
 ('¿De dónde es Yinet Jiménez?', 'Es cubana de nacimiento. Fue periodista en Cuba, a la par que llevaba el marketing, y empezó mientras estudiaba en la universidad con posicionamiento orgánico y contenido. Viajó en avión de Cuba a Guyana y de ahí cruzó el continente hasta Uruguay: 5 aviones, 2 barcos y 3 buses en total. Con 26 años decidió emigrar: Guyana era el único país al que podían viajar los cubanos. Vivió 4 años en Uruguay, el país que le dio la oportunidad de conocer la libertad, donde trabajó como publicista en agencias hasta abrir su propia empresa. Luego voló a México por amor, para reencontrarse con su novio, hoy su esposo, donde radica hoy.'),
 ('¿Cómo empezó Yinet Jiménez en las ventas?', 'De niña, en Cuba, vendía de todo: allí el negocio se aprende desde muy pequeño, por la necesidad de buscar alternativas para sobrevivir. Su abuela le enseñó a amar el negocio, y lo que empezó como necesidad se volvió pasión.'),
 ('¿Qué le gusta a Yinet Jiménez fuera del trabajo?', 'Canta, toca el piano, ama la salsa y se define como "músico, poeta y loca", como dicen los cubanos. También es adicta a estudiar y lleva hasta los números de las compras de su casa.'),
 ('¿Qué es Scala Consultorías?', 'Es la agencia y consultora de marketing y ventas fundada y dirigida por Yinet Jiménez. Nació en Cuba con otro nombre. Trabaja con empresas de Canadá, Estados Unidos, España, México, Uruguay y Cuba. Su web es scalaconsultorias.com.'),
 ('¿Cómo trabaja Yinet Jiménez?', 'Con metodología: cada área del negocio (publicidad, ventas, CRM, números) lleva su propio método, hecho a la medida de cada proyecto y medido de punta a punta.'),
 ('¿Cómo contactar a Yinet Jiménez?', 'Por el formulario de solicitud de esta web o por correo a contacto@scalaconsultorias.com.'),
]
TRADUCE = [
 ('', 'Servicio de videografía nupcial', '', 'videógrafo de bodas'),
 ('', 'Sesión fotográfica de XV años', '', 'fotógrafo de quinceañeras'),
 ('', 'Asistencia vehicular 24 horas', '', 'grúa cerca de mí'),
 ('', 'Soluciones de pauta digital', '', 'cuánto cuesta Google Ads'),
]
QY_CSS = '''
.qy-fo{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.qy-fo>div{background:#fff;border:1px solid #EADFD6;border-radius:24px;padding:26px;transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s}
.qy-fo>div:hover{transform:translateY(-6px);box-shadow:0 24px 48px -30px rgba(181,83,43,.45)}
.qy-fo span{display:grid;place-items:center;width:52px;height:52px;border-radius:16px;background:#FBF2EC;font-size:26px}
.qy-fo small{display:block;margin:18px 0 6px;font:600 11.5px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--acc2)}
.qy-fo b{display:block;font:600 20px/1.25 "Inter Tight",sans-serif;letter-spacing:-.02em;color:#14110F;text-wrap:balance}
.qy-fo p{margin:8px 0 0;font:15px/1.5 "Inter",sans-serif;color:#5b5550}
@media (max-width:900px){.qy-fo{grid-template-columns:minmax(0,1fr)}}
.qy-hero{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:48px;align-items:center;width:min(1120px,calc(100% - 48px));margin:0 auto;padding:84px 0 70px}
.qy-hero h1{font:600 clamp(42px,6vw,76px)/1 "Inter Tight",sans-serif;letter-spacing:-.045em;margin:14px 0 18px;text-wrap:balance}
.qy-hero .lead{font:400 clamp(18px,1.6vw,21px)/1.55 "Inter",sans-serif;color:#3d3833;max-width:52ch;text-wrap:pretty;margin:0}
.qy-hero .lead b{color:#14110F}
.qy-tag{display:inline-flex;gap:8px;align-items:center;font:600 12px "JetBrains Mono",monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--acc2);background:#fff;border:1px solid #F0DCCF;border-radius:999px;padding:7px 14px}
.qy-tag i{width:8px;height:8px;border-radius:50%;background:var(--acc2);animation:qyb 1.6s ease-in-out infinite}
@keyframes qyb{50%{opacity:.25}}
.qy-ph{position:relative;justify-self:center;width:min(360px,100%)}
.qy-ph img{display:block;width:100%;height:auto;border-radius:26px;box-shadow:0 40px 80px -40px rgba(20,17,15,.45)}
.qy-st{position:absolute;font:600 14px/1 "Inter Tight",sans-serif;padding:10px 14px;border-radius:14px;box-shadow:0 14px 30px -14px rgba(20,17,15,.4);white-space:nowrap;animation:qyf 5s ease-in-out infinite}
.qy-st small{display:block;font:500 11px "Inter",sans-serif;opacity:.8;margin-top:3px}
.qy-st.s1{left:-34px;top:12%;background:#14110F;color:#fff}
.qy-st.s2{right:-30px;top:44%;background:var(--acc2);color:#fff;animation-delay:-1.6s}
.qy-st.s3{left:-20px;bottom:9%;background:#fff;color:#14110F;animation-delay:-3.2s}
@keyframes qyf{50%{transform:translateY(-8px) rotate(-1deg)}}
.qy-sec{width:min(1120px,calc(100% - 48px));margin:0 auto;padding:80px 0}
.qy-sec>h2{font:600 clamp(32px,4.4vw,54px)/1.05 "Inter Tight",sans-serif;letter-spacing:-.04em;margin:12px 0 14px;text-wrap:balance}
.qy-sec>p.s{font:400 18px/1.55 "Inter",sans-serif;color:#5b5550;max-width:58ch;margin:0 0 34px;text-wrap:pretty}
.qy-ficha{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0;margin:0;border:1px solid #EADFD6;border-radius:24px;overflow:hidden;background:#fff}
.qy-ficha div{padding:20px 22px;border-right:1px solid #F1E8E1;border-bottom:1px solid #F1E8E1}
.qy-ficha dt{font:600 11.5px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--acc2);margin-bottom:6px}
.qy-ficha dd{margin:0;font:500 16.5px/1.45 "Inter",sans-serif;color:#14110F}
.qy-ficha dd a{color:inherit}
.qy-ling{background:#14110F;color:#fff;border-radius:34px;padding:clamp(28px,5vw,64px);position:relative;overflow:hidden}
.qy-ling h2{font:600 clamp(32px,4.4vw,54px)/1.05 "Inter Tight",sans-serif;letter-spacing:-.04em;margin:12px 0 14px;text-wrap:balance;color:#fff}
.qy-ling h2 .gt{background:linear-gradient(100deg,#fff 10%,var(--acc) 90%);-webkit-background-clip:text;background-clip:text;color:transparent}
.qy-ling>p{font:400 18px/1.55 "Inter",sans-serif;color:#cfc7c0;max-width:60ch;margin:0 0 30px;text-wrap:pretty}
.qy-tr{display:grid;grid-template-columns:repeat(4,auto);gap:8px;margin-bottom:18px;justify-content:start}
.qy-tr button{all:unset;cursor:pointer;font:500 14px "Inter",sans-serif;padding:9px 14px;border-radius:999px;border:1px solid #3a332e;color:#cfc7c0}
.qy-tr button[aria-pressed=true]{background:var(--acc);border-color:var(--acc);color:#14110F}
.qy-tr button:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.qy-tx{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);gap:16px;align-items:stretch}
.qy-tx>div{border-radius:20px;padding:22px 24px;min-height:128px}
.qy-tx small{display:block;font:600 11px "JetBrains Mono",monospace;letter-spacing:.1em;text-transform:uppercase;margin-bottom:10px}
.qy-tx .a{background:#221d1a;color:#a9a099}.qy-tx .a b{color:#d8d0c9;font:500 clamp(18px,2vw,22px)/1.3 "Inter Tight",sans-serif;text-decoration:line-through;text-decoration-color:#6d635c}
.qy-tx .b{background:linear-gradient(140deg,var(--acc2),#D9785A);color:#fff}.qy-tx .b b{font:600 clamp(20px,2.4vw,26px)/1.25 "Inter Tight",sans-serif}
.qy-tx .b b::after{content:"";display:inline-block;width:2px;height:1em;background:#fff;margin-left:4px;vertical-align:-3px;animation:qyc 1s steps(1) infinite}
@keyframes qyc{50%{opacity:0}}
.qy-tx .ar{align-self:center;font:600 28px "Inter Tight",sans-serif;color:var(--acc)}
.qy-ling .nt{font:12.5px/1.45 "Inter",sans-serif;color:#8c827b;margin:14px 0 0;white-space:normal;text-align:left}
.qy-met{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.qy-met div{border-radius:22px;padding:22px 20px 24px;color:#fff;position:relative;min-height:170px;transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.qy-met div:hover{transform:translateY(-6px) rotate(-1deg)}
.qy-met i{font:600 12px "JetBrains Mono",monospace;opacity:.75;font-style:normal}
.qy-met b{display:block;font:600 22px/1.1 "Inter Tight",sans-serif;letter-spacing:-.02em;margin:26px 0 8px}
.qy-met p{margin:0;font:14px/1.45 "Inter",sans-serif;opacity:.9}
.qy-met div:nth-child(1){background:#5E4636}.qy-met div:nth-child(2){background:#8C4A2F}.qy-met div:nth-child(3){background:#B5532B}.qy-met div:nth-child(4){background:#D9785A}.qy-met div:nth-child(5){background:#C9963F}
.qy-num{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.qy-num div{background:#fff;border:1px solid #EADFD6;border-radius:22px;padding:24px}
.qy-num b{display:block;font:600 clamp(38px,4.4vw,56px)/1 "Inter Tight",sans-serif;letter-spacing:-.05em;background:linear-gradient(100deg,#14110F 20%,var(--acc2));-webkit-background-clip:text;background-clip:text;color:transparent}
.qy-num span{display:block;margin-top:10px;font:15px/1.4 "Inter",sans-serif;color:#5b5550}
.qy-fin{text-align:center;padding:90px 24px 110px}
.qy-fin h2{font:600 clamp(34px,5vw,60px)/1.05 "Inter Tight",sans-serif;letter-spacing:-.045em;margin:0 0 22px;text-wrap:balance}
@media (max-width:1000px){.qy-ficha{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:900px){.qy-hero{grid-template-columns:minmax(0,1fr);gap:40px;padding-top:100px;width:calc(100% - 36px)}.qy-ph{width:min(280px,78%)}.qy-st.s1{left:-22px}.qy-st.s2{right:-22px}.qy-sec{width:calc(100% - 36px);padding:60px 0}
.qy-met{grid-template-columns:repeat(2,minmax(0,1fr))}.qy-met div:last-child{grid-column:1/-1}.qy-met div{min-height:0}.qy-num{grid-template-columns:repeat(2,minmax(0,1fr))}
.qy-tr{grid-template-columns:repeat(2,minmax(0,1fr))}.qy-tr button{text-align:center}.qy-tx{grid-template-columns:minmax(0,1fr)}.qy-tx .ar{justify-self:center;transform:rotate(90deg);line-height:1}}
'''

EXTRA_QY = '''
.qy-vj{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:20px;align-items:center}
.qy-mp{position:relative;background:#FBF7F3;border:1px solid #EADFD6;border-radius:28px;padding:10px;overflow:hidden}
.qy-map{display:block;width:100%;height:auto}
.qy-map .base{fill:#EFE6DE;stroke:#fff;stroke-width:.8}
.qy-map .c{fill:#EFE6DE;stroke:#fff;stroke-width:.8;transition:fill .8s}
.qy-map .sg{fill:none;stroke:#B5532B;stroke-width:3;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1}
.qy-map .sg.amor{stroke:#D9785A;stroke-dasharray:.012 .012;stroke-dashoffset:0;opacity:0;transition:opacity .2s}
.qy-map .pin{opacity:0;transform-box:fill-box}
.qy-map .pin circle{fill:#B5532B}.qy-map .pin .h{fill:#B5532B;opacity:.22}
.qy-map .lb{font:600 15px "Inter Tight",sans-serif;fill:#14110F;opacity:0;transition:opacity .5s}
.qy-map .amor-t{font:italic 500 15px "Inter",sans-serif;fill:#B5532B}
.qy-viaje.on .sg1{animation:qyd 1.4s ease-in-out forwards}
.qy-viaje.s2 .sg2{animation:qyd 2.4s ease-in-out forwards}
.qy-viaje.s3 .sg3{opacity:1;animation:qyd2 1.4s ease-in-out forwards}
.qy-viaje.s3 .sg3{stroke-dasharray:1;stroke-dashoffset:1}
@keyframes qyd{to{stroke-dashoffset:0}}@keyframes qyd2{to{stroke-dashoffset:0}}
.qy-viaje.s1 .c-cu,.qy-viaje.s2 .c-gy,.qy-viaje.s3 .c-uy,.qy-viaje.s4 .c-mx{fill:#E9B79F}
.qy-viaje.s4 .c-mx{fill:#D9785A}
.qy-viaje.s1 .pin-cu,.qy-viaje.s2 .pin-gy,.qy-viaje.s3 .pin-uy,.qy-viaje.s4 .pin-mx{opacity:1}
.qy-viaje.s1 .lb-cu,.qy-viaje.s2 .lb-gy,.qy-viaje.s3 .lb-uy,.qy-viaje.s4 .lb-mx,.qy-viaje.s4 .amor-t{opacity:1}
.qy-viaje .pin .h{animation:qyp 2s ease-out infinite;transform-origin:center;transform-box:fill-box}
@keyframes qyp{0%{transform:scale(.6);opacity:.45}100%{transform:scale(1.9);opacity:0}}
.qy-viaje.rm *{animation:none !important}.qy-viaje.rm .sg{stroke-dashoffset:0;opacity:1}
.qy-map .veh{opacity:0;transition:opacity .4s}.qy-map .veh circle{fill:#fff;stroke:#B5532B;stroke-width:1.5;filter:drop-shadow(0 3px 6px rgba(0,0,0,.18))}.qy-map .veh text{font-size:18px}
.qy-tl{padding-top:10px !important;padding-bottom:10px !important}.qy-tl>div{background:#14110F;color:#fff;border-radius:28px;padding:clamp(26px,4vw,44px)}
.qy-tl small{display:block;font:600 11.5px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#D9785A}
.qy-tl p.c1x{margin:14px 0 0;font:500 clamp(23px,2.6vw,34px)/1.25 "Inter Tight",sans-serif;letter-spacing:-.025em;text-wrap:balance;max-width:34ch}
.qy-tl p.c2x{margin:16px 0 0;font:400 clamp(16px,1.4vw,18px)/1.6 "Inter",sans-serif;color:rgba(255,255,255,.78);text-wrap:balance;max-width:60ch}
.qy-cnt{margin-top:12px;background:#fff;border:1px solid #EADFD6;border-radius:22px;padding:16px 20px}
.qy-cnt small{display:block;font:600 11.5px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--acc2)}
.qy-cnt>div{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:10px}
.qy-cnt span{display:flex;align-items:baseline;gap:6px;font:15px "Inter",sans-serif;color:#5b5550}
.qy-cnt i{font-style:normal;font-size:20px}.qy-cnt b{font:600 30px/1 "Inter Tight",sans-serif;color:#14110F;letter-spacing:-.03em}
.qy-rp{position:absolute;right:14px;bottom:14px;border:1px solid #EADFD6;background:#fff;border-radius:999px;padding:8px 14px;font:500 13px "Inter",sans-serif;color:#5b5550;cursor:pointer}
.qy-rp:hover{color:#B5532B;border-color:#B5532B}
.qy-pa{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.qy-pa .pa{display:flex;gap:16px;align-items:flex-start;background:#fff;border:1px solid #EADFD6;border-radius:22px;padding:18px 20px;opacity:.45;transform:translateX(10px);transition:opacity .6s,transform .6s,background .6s,border-color .6s}
.qy-pa .qy-fl{width:42px;flex:none;margin-top:3px}
.qy-pa small{display:block;font:600 11.5px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--acc2)}
.qy-pa b{display:block;font:600 24px/1.1 "Inter Tight",sans-serif;letter-spacing:-.03em;margin-top:3px}
.qy-pa p{margin:6px 0 0;font:15px/1.45 "Inter",sans-serif;color:#5b5550;text-wrap:pretty}
.qy-viaje.s1 .pa-cu,.qy-viaje.s2 .pa-gy,.qy-viaje.s3 .pa-uy,.qy-viaje.s4 .pa-mx{opacity:1;transform:none}
.qy-viaje.s4 .pa-mx{background:linear-gradient(140deg,#B5532B,#D9785A);border-color:transparent}
.qy-viaje.s4 .pa-mx small,.qy-viaje.s4 .pa-mx b,.qy-viaje.s4 .pa-mx p{color:#fff}
@media(max-width:760px){.qy-vj{grid-template-columns:1fr}.qy-map .lb{font-size:24px}.qy-pa .pa{padding:16px}}

.qy-ruta{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr) auto minmax(0,1fr);gap:14px;align-items:center}
.qy-ruta>div{background:#fff;border:1px solid #EADFD6;border-radius:26px;padding:24px;transition:transform .35s cubic-bezier(.2,.7,.2,1.3)}
.qy-ruta>div:hover{transform:translateY(-6px) rotate(-1deg)}
.qy-ruta>div.hoy{background:linear-gradient(140deg,#B5532B,#D9785A);color:#fff;border-color:transparent}
.qy-ruta em{display:block}.qy-fl{display:inline-block;line-height:0}.qy-fl svg{display:block;width:100%;height:auto;border-radius:4px;box-shadow:0 0 0 1px rgba(0,0,0,.08),0 4px 10px rgba(0,0,0,.08)}.qy-ruta em.qy-fl{width:54px}
.qy-f6{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px;font-style:normal}.qy-f6 .qy-fl{width:26px;transition:transform .25s}.qy-f6 .qy-fl:hover{transform:translateY(-3px) scale(1.15)}
.qy-sec p.qy-sub{max-width:60ch;font:17px/1.5 'Inter',sans-serif;color:#5b5550;margin:-6px 0 26px;text-wrap:balance}
.qy-cv{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:16px;align-items:start}
.qy-cf{margin:0}.qy-cf img{display:block;width:100%;height:auto;border-radius:26px;box-shadow:0 18px 40px -18px rgba(20,17,15,.35)}
.qy-cvl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.qy-cvl>div{background:#fff;border:1px solid #EADFD6;border-radius:22px;padding:22px;transition:transform .35s cubic-bezier(.2,.7,.2,1.3)}.qy-cvl>div:hover{transform:translateY(-5px) rotate(-1deg)}
.qy-cvl i{font-style:normal;font-size:30px;display:block}.qy-cvl b{display:block;margin-top:10px;font:600 19px/1.2 'Inter Tight',sans-serif;letter-spacing:-.02em;text-wrap:balance}.qy-cvl p{margin:6px 0 0;font:15px/1.45 'Inter',sans-serif;color:#5b5550;text-wrap:pretty}
.qy-cvl .qy-fr{grid-column:1/-1;display:flex;flex-direction:column;justify-content:center;background:#14110F;color:#fff;border-color:transparent}.qy-cvl .qy-fr b{font-size:clamp(24px,3vw,34px);margin:0;letter-spacing:-.03em}.qy-cvl .qy-fr small{display:block;margin-top:8px;font:600 11.5px 'JetBrains Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:#D9785A}
@media(max-width:760px){.qy-cv{grid-template-columns:1fr}.qy-cf{max-width:320px;margin:0 auto}.qy-cvl{grid-template-columns:1fr}}
.qy-ruta small{display:block;margin-top:14px;font:600 11.5px "JetBrains Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--acc2)}
.qy-ruta .hoy small{color:#fff;opacity:.85}
.qy-ruta b{display:block;font:600 28px/1.1 "Inter Tight",sans-serif;letter-spacing:-.03em;margin-top:4px}
.qy-ruta p{margin:8px 0 0;font:15px/1.45 "Inter",sans-serif;opacity:.85}
.qy-ruta>i{font-style:normal;font-size:24px;color:var(--acc2);animation:qyv 2.4s ease-in-out infinite}
@keyframes qyv{50%{transform:translateX(6px)}}
@media (max-width:900px){.qy-ruta{grid-template-columns:minmax(0,1fr)}.qy-ruta>i{justify-self:center;transform:rotate(90deg);animation:none}}
.qy-hero h1{font-size:clamp(46px,7vw,88px)}
.qy-hero .lead{font-size:clamp(20px,2vw,24px);max-width:30ch}
.qy-roles{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.qy-roles span{font:600 14px "Inter",sans-serif;padding:9px 14px;border-radius:999px;color:#fff;animation:qyp .6s cubic-bezier(.2,.7,.2,1.4) both}
.qy-roles span:nth-child(1){background:#14110F}.qy-roles span:nth-child(2){background:#B5532B;animation-delay:.1s}.qy-roles span:nth-child(3){background:#D9785A;animation-delay:.2s}.qy-roles span:nth-child(4){background:#C9963F;animation-delay:.3s}
@keyframes qyp{from{transform:scale(.6);opacity:0}}
.qy-bento{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.qy-bento>a{text-decoration:none;cursor:pointer}.qy-bento>a:hover{transform:translateY(-6px) scale(1.01)}
.qy-bento>div,.qy-bento>a{border-radius:26px;padding:26px 24px;min-height:170px;display:flex;flex-direction:column;justify-content:space-between;transition:transform .35s cubic-bezier(.2,.7,.2,1.3);cursor:default}
.qy-bento>div:hover{transform:translateY(-6px) rotate(-1.5deg) scale(1.02)}
.qy-bento>div:nth-child(even):hover{transform:translateY(-6px) rotate(1.5deg) scale(1.02)}
.qy-bento em{font-style:normal;font-size:40px;line-height:1}
.qy-bento b{display:block;font:600 clamp(21px,2.2vw,26px)/1.1 "Inter Tight",sans-serif;letter-spacing:-.03em;margin-top:22px}
.qy-bento small{display:block;margin-top:6px;font:14px/1.35 "Inter",sans-serif;opacity:.8}
.qy-bento .qb1{background:#14110F;color:#fff}.qy-bento .qb2{background:#FBF2EC;color:#14110F}.qy-bento .qb3{background:#B5532B;color:#fff}
.qy-bento .qb4{background:#F3E3C4;color:#14110F}.qy-bento .qb5{background:#D9785A;color:#fff}.qy-bento .qb6{background:#5E4636;color:#fff}
.qy-bento .wd2{grid-column:span 2}.qy-bento .wd3{grid-column:1/-1}
.qy-fo2{display:flex;flex-wrap:wrap;gap:10px}
.qy-fo2 span{display:inline-flex;align-items:center;gap:10px;background:#fff;border:1px solid #EADFD6;border-radius:999px;padding:12px 18px;font:500 15.5px "Inter",sans-serif;color:#14110F;transition:transform .3s}
.qy-fo2 span:hover{transform:scale(1.04)}
.qy-fo2 i{font-style:normal;font-size:20px}
.qy-flow{display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.qy-flow span{font:600 clamp(18px,2vw,24px) "Inter Tight",sans-serif;letter-spacing:-.02em;padding:14px 22px;border-radius:18px;color:#fff}
.qy-flow em{font-style:normal;color:var(--acc2);font:600 22px "Inter Tight",sans-serif}
.qy-flow span:nth-of-type(1){background:#5E4636}.qy-flow span:nth-of-type(2){background:#8C4A2F}.qy-flow span:nth-of-type(3){background:#B5532B}.qy-flow span:nth-of-type(4){background:#D9785A}.qy-flow span:nth-of-type(5){background:#C9963F}
.qy-sec>h2{margin-bottom:26px}
@media (max-width:900px){.qy-bento{grid-template-columns:repeat(2,minmax(0,1fr))}.qy-bento .wd2,.qy-bento .wd3{grid-column:1/-1}.qy-bento>a{text-decoration:none;cursor:pointer}.qy-bento>a:hover{transform:translateY(-6px) scale(1.01)}
.qy-bento>div,.qy-bento>a{min-height:150px;padding:22px 18px}.qy-bento em{font-size:32px}}
'''

bento = [('qb1 wd2', '📣', 'Especialista en publicidad', '+10 años en agencias · Google Ads y Meta Ads'),
         ('qb3', '🧠', 'Lingüista y periodista', 'Las palabras son mi todo'),
         ('qb2', '🚀', 'Directora de growth', 'Atraer, cerrar y repetir'),
         ('qb4', '📊', 'Administración de empresas', 'Ordeno el negocio completo'),
         ('qb5', '🤖', 'Fan de la tecnología', 'IA aplicada a negocios'),
         ('qb6 wd3', '🏢', 'CEO de Scala Consultorías', 'Mi agencia y consultora, con equipo propio · scalaconsultorias.com ↗')]
bh = ''.join((f'<a class="{c} qy-lk" href="https://scalaconsultorias.com/" target="_blank" rel="noopener">' if 'qb6' in c else f'<div class="{c}">') + f'<em aria-hidden="true">{e}</em><span style="display:block"><b>{t}</b><small>{s}</small></span>' + ('</a>' if 'qb6' in c else '</div>') for c, e, t, s in bento)
trb = ''.join(f'<button type="button" data-i="{i}" aria-pressed="{"true" if i == 0 else "false"}">{["Bodas", "Quinceañeras", "Grúas", "Publicidad"][i]}</button>' for i in range(len(TRADUCE)))

FLAG = {
 'cu':'<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#002A8F"/><path d="M0 4h30v4H0zM0 12h30v4H0z" fill="#fff"/><path d="M0 0l15 10L0 20z" fill="#CF142B"/><path d="M5 7.3l.9 2.1 2.3.1-1.8 1.4.6 2.2L5 11.8 3 13.1l.6-2.2-1.8-1.4 2.3-.1z" fill="#fff"/></svg>',
 'uy':'<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#fff"/><path d="M0 2.2h30v2.2H0zM0 6.7h30v2.2H0zM0 11.1h30v2.2H0zM0 15.6h30v2.2H0z" fill="#0038A8"/><rect width="11" height="11.1" fill="#fff"/><circle cx="5.5" cy="5.5" r="3.4" fill="#FCD116" stroke="#7B3F00" stroke-width=".3"/></svg>',
 'mx':'<svg viewBox="0 0 30 20"><rect width="10" height="20" fill="#006847"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#CE1126"/><circle cx="15" cy="10" r="2.6" fill="#8C5A2B"/></svg>',
 'ca':'<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#fff"/><rect width="7.5" height="20" fill="#D52B1E"/><rect x="22.5" width="7.5" height="20" fill="#D52B1E"/><path d="M15 4l1 2 1.6-.5-.5 3 1.9-1.3.3 1.2 1.7-.3-.8 2 .9.5-3.6 2.6.3 1.3-2.4-.3V16h-.8v-1.8l-2.4.3.3-1.3-3.6-2.6.9-.5-.8-2 1.7.3.3-1.2 1.9 1.3-.5-3 1.6.5z" fill="#D52B1E"/></svg>',
 'us':'<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#B22234"/><path d="M0 1.54h30v1.54H0zM0 4.62h30v1.54H0zM0 7.7h30v1.54H0zM0 10.78h30v1.54H0zM0 13.86h30v1.54H0zM0 16.94h30v1.54H0z" fill="#fff"/><rect width="12" height="10.78" fill="#3C3B6E"/></svg>',
 'es':'<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#AA151B"/><rect y="5" width="30" height="10" fill="#F1BF00"/></svg>',
}
PAISES = [('ca','Canadá'),('us','EE. UU.'),('es','España'),('mx','México'),('uy','Uruguay'),('cu','Cuba')]
flags6 = ''.join(f'<span class="qy-fl" title="{n}" role="img" aria-label="{n}">{FLAG[k]}</span>' for k,n in PAISES)

_M = json.load(open('../sitio/mapa_ruta.json'))
FLAG['gy'] = '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#009E49"/><path d="M0 0l30 10L0 20z" fill="#fff"/><path d="M0 1l27 9L0 19z" fill="#FCD116"/><path d="M0 0l15 10L0 20z" fill="#000"/><path d="M0 1.6l12.6 8.4L0 18.4z" fill="#CE1126"/></svg>'
_p = _M['pts']
def _xy(k): return f"{_p[k][0]:.0f},{_p[k][1]:.0f}"
SEGS = [f"M{_xy('cu')}Q360,105 {_xy('gy')}",
        f"M{_xy('gy')}C470,290 375,400 {_xy('uy')}",
        f"M{_xy('uy')}C230,600 30,330 {_xy('mx')}"]
_hl = ''.join(f'<path class="c c-{k}" d="{d}"/>' for k, d in _M['hl'].items())
_sg = ''.join(f'<path class="sg sg{n}{" amor" if n == 3 else ""}" pathLength="1" d="{d}"/>' for n, d in enumerate(SEGS, 1))
_pins = ''.join(f'<g class="pin pin-{k}" transform="translate({_xy(k)})"><circle r="13" class="h"/><circle r="6"/></g>' for k in ['cu', 'gy', 'uy', 'mx'])
_lbl = ''.join(f'<text class="lb lb-{k}" x="{_p[k][0] + dx:.0f}" y="{_p[k][1] + dy:.0f}" text-anchor="{a}">{n}</text>' for k, n, dx, dy, a in
               [('cu', 'Cuba', 0, -22, 'middle'), ('gy', 'Guyana', 20, 5, 'start'), ('uy', 'Uruguay', 20, 6, 'start'), ('mx', 'México', -6, -22, 'middle')])
_amor = '<text class="lb amor-t" x="95" y="420" text-anchor="middle">por amor ❤️</text>'
MAPA_SVG = (f'<svg class="qy-map" viewBox="20 30 560 560" role="img" aria-label="Mapa de la ruta de Yinet Jiménez: de Cuba a Guyana, cruzando el continente hasta Uruguay, y luego a México">'
            f'<path class="base" d="{_M["base"]}"/>{_hl}{_sg}{_amor}{_pins}{_lbl}<g class="veh" aria-hidden="true"><circle r="17"/><text y="7" text-anchor="middle">✈️</text></g></svg>')
PARADAS = [('cu', 'Donde nací', 'Cuba', 'Fui periodista y, a la par, llevaba el marketing. Aquí nació Scala, con otro nombre. A 3 años de graduarme, con 26, decidí emigrar.'),
           ('gy', 'En avión', 'Guyana', 'El único país al que podíamos viajar los cubanos.'),
           ('uy', '4 años', 'Uruguay', 'El país que me dio la oportunidad de conocer la libertad. Siempre le agradeceré a Uruguay.'),
           ('mx', 'En avión, por amor ❤️ · hoy', 'México', 'Por amor, a reencontrarme con mi novio, hoy mi esposo. Desde aquí dirijo clientes en 6 países.')]
_par = ''.join(f'<li class="pa pa-{k}"><span class="qy-fl">{FLAG[k]}</span><div><small>{t}</small><b>{n}</b><p>{x}</p></div></li>' for k, t, n, x in PARADAS)
RUTA_HTML = (f'<section class="qy-sec qy-viaje"><h2 class="rv">Crucé fronteras <span class="gt">para llegar aquí.</span></h2>'
             f'<p class="qy-sub">De Cuba a Uruguay, en busca de libertad. Y a México, por amor.</p>'
             f'<div class="qy-vj"><div class="qy-vl"><div class="qy-mp">{MAPA_SVG}<button type="button" class="qy-rp">↻ Ver otra vez</button></div><div class="qy-cnt"><small>El viaje en números</small><div><span><i>✈️</i><b>5</b>aviones</span><span><i>🚢</i><b>2</b>barcos</span><span><i>🚌</i><b>3</b>buses</span></div></div></div><ol class="qy-pa">{_par}</ol></div></section>')
RUTA_JS = """<script>(function(){var v=document.querySelector('.qy-viaje');if(!v)return;var st=['cu','gy','uy','mx'],tms=[];
var sg=v.querySelectorAll('.sg'),vh=v.querySelector('.veh'),vt=vh.querySelector('text'),raf;
function mv(i,ic,du){cancelAnimationFrame(raf);var p=sg[i],L=p.getTotalLength(),t0=performance.now();vt.textContent=ic[0];vh.style.opacity=1;
(function f(t){var k=Math.min((t-t0)/du,1),ix=Math.min(ic.length-1,Math.floor(k*ic.length));if(vt.textContent!==ic[ix])vt.textContent=ic[ix];var e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2,q=p.getPointAtLength(e*L);vh.setAttribute('transform','translate('+q.x+','+q.y+')');if(k<1)raf=requestAnimationFrame(f);else if(i==2)setTimeout(function(){vh.style.opacity=0},700)})(t0)}
function go(){tms.forEach(clearTimeout);tms=[];v.classList.remove('on','s1','s2','s3','s4');void v.offsetWidth;v.classList.add('on','s1');mv(0,['✈️'],1400);tms.push(setTimeout(function(){mv(1,['⛴️','🚌'],2400)},1500));tms.push(setTimeout(function(){mv(2,['✈️'],1400)},4000));
[[2,1500],[3,4000],[4,5500]].forEach(function(a){tms.push(setTimeout(function(){v.classList.add('s'+a[0])},a[1]))})}
if(matchMedia('(prefers-reduced-motion: reduce)').matches){v.classList.add('on','s1','s2','s3','s4','rm');return}
var io=new IntersectionObserver(function(e){var x=e[0];if(x.intersectionRatio>=.85||(x.isIntersecting&&x.boundingClientRect.top<innerHeight*.15)){go();io.disconnect()}},{threshold:[0,.25,.5,.75,.85,1]});io.observe(v.querySelector('.qy-mp'));
v.querySelector('.qy-rp').addEventListener('click',go)})();</script>"""
faq = ''.join(f'<details><summary>{q}<i aria-hidden="true">+</i></summary><p>{a}</p></details>' for q, a in FAQ_Q)
tdata = json.dumps([[d, e] for _, d, _, e in TRADUCE], ensure_ascii=False)
flow = '<em>→</em>'.join(f'<span>{x}</span>' for x in ['Atraer', 'Nutrir', 'Cerrar', 'Remarketing', 'Medir'])
cuerpo = f'''<section class="qy-hero"><div>
<h1 class="in d1">¿Quién es <span class="gt">Yinet Jiménez?</span></h1>
<p class="lead in d2">Especialista en publicidad integral, growth marketing y <b>administración de empresas.</b> Hace más de 10 años que ordeno negocios para que vendan.</p>
<div class="qy-roles in d3"><span>Publicidad</span><span>Growth</span><span>Ventas</span><span>Administración</span></div></div>
<figure class="qy-ph in d2"><img src="img/yinet-retrato.jpg" alt="Retrato de Yinet Jiménez, especialista en publicidad integral y administración de empresas" width="959" height="1280" fetchpriority="high">
<span class="qy-st s1">+10 años<small>en agencias</small></span><span class="qy-st s2">Lingüista<small>aplicada al marketing</small></span><a class="qy-st s3" href="https://scalaconsultorias.com/" target="_blank" rel="noopener" style="text-decoration:none;color:inherit">CEO<small>Scala Consultorías ↗</small></a></figure></section>
<section class="qy-sec qy-tl"><div><small>Mi historia</small><p class="c1x">Antes que especialista en publicidad, tengo una historia.</p><p class="c2x">Me debo a la venta. De niña, en Cuba, vendía de todo: allá aprendemos a hacer negocio desde muy pequeños, para sobrevivir. Mi abuela me enseñó a amarlo, y lo que empezó como necesidad se volvió pasión.</p><p class="c2x">Soy una de las tantas cubanas que tuvo que salir de su país en busca de libertad y de oportunidades. Y créanme: no ha sido fácil.</p><p class="c2x">Fui periodista mientras llevaba el marketing, y a 3 años de graduarme, con 26, decidí emigrar. Las palabras son mi todo, así que déjame contarte cómo llegué a México.</p></div></section>
{RUTA_HTML}
<section class="qy-sec"><h2 class="rv">Lo que no sale <span class="gt">en mi CV.</span></h2>
<div class="qy-cv"><figure class="qy-cf"><img src="img/yinet-cafe.jpg" alt="Yinet Jiménez con una taza de café junto a la ventana" width="959" height="1280" loading="lazy"></figure>
<div class="qy-cvl"><div><i>🎹</i><b>Canto, toco el piano y amo la salsa</b><p>Por eso, como decimos los cubanos: músico, poeta y loca.</p></div>
<div><i>📚</i><b>Adicta a estudiar</b><p>Cuando empiezo, no paro. Mi esposo tiene que sacarme de la computadora.</p></div>
<div><i>🔢</i><b>Muy enfocada en los números</b><p>Hasta en casa llevo los números de las compras, igual que en un negocio.</p></div>
<div><i>✨</i><b>Mi herramienta favorita: Claude</b><p>IA aplicada a negocios, todos los días.</p></div>
<div class="qy-fr"><b>“Sin ventas no hay negocio.”</b><small>Mi frase. La única que necesito.</small></div></div></div></section>
<section class="qy-sec"><h2 class="rv">Soy <span class="gt">todo esto junto.</span></h2><div class="qy-bento">{bh}</div></section>
<section class="qy-sec"><h2 class="rv">Lo que <span class="gt">estudié.</span></h2>
<div class="qy-fo2 rv"><span><i>🎓</i>Lingüística aplicada al marketing · {UNI}</span><span><i>🔣</i>Semántica y semiótica de la comunicación</span><span><i>🚀</i>IAN, Incubadora y Aceleradora de Negocios · Vilma Núñez</span><span><i>🧭</i>Programa Consultor Digital · Vilma Núñez</span><span><i>🤖</i>Inteligencia artificial · Vilma Núñez</span><span><i>🏆</i>+10 años en agencias de publicidad</span><span><i>⚡</i>Autodidacta de corazón</span></div></section>
<section class="qy-sec"><h2 class="rv">Un método <span class="gt">para cada arista.</span></h2><p class="qy-sub rv">El recorrido siempre es este. Me encanta la metodología: cada parte lleva su propio método, hecho a la medida de tu proyecto.</p><div class="qy-flow rv">{flow}</div></section>
<section class="qy-sec"><div class="qy-num"><div><b>+10</b><span>años en agencias</span></div><div><b>6</b><span>países con clientes</span><i class="qy-f6">{flags6}</i></div><div><b>10</b><span>especialidades en un equipo</span></div><div><b>hasta 9,63x</b><span>retorno en publicidad</span></div></div></section>
<section class="qy-sec"><h2 class="rv">Preguntas <span class="gt">rápidas.</span></h2><div class="faq">{faq}</div></section>
<section class="qy-fin"><h2>¿Hablamos de <span class="gt">tu negocio?</span></h2><a href="#solicitud" class="btn btn-a">Solicitar diagnóstico</a></section>'''
TIT = '¿Quién es Yinet Jiménez? Especialista en publicidad integral y administración de empresas'
DESC = 'Yinet Jiménez: especialista en publicidad integral, directora de growth marketing y experta en administración de empresas. +10 años en agencias, CEO de Scala Consultorías.'
cuerpo += RUTA_JS
t = pagina2(QSLUG, TIT, DESC, cuerpo, '')
BASE = 'https://yinetjimenez.com/'
person = {'@type': 'Person', '@id': BASE + '#yinet', 'name': 'Yinet Jiménez', 'url': BASE + QSLUG, 'image': BASE + 'img/yinet-retrato.jpg',
  'jobTitle': ['Especialista en publicidad integral', 'Directora de growth marketing', 'Consultora en administración de empresas', 'CEO de Scala Consultorías'], 'description': DEF,
  'worksFor': {'@type': 'Organization', '@id': 'https://scalaconsultorias.com/#organizacion', 'name': 'Scala Consultorías', 'url': 'https://scalaconsultorias.com/', 'email': 'contacto@scalaconsultorias.com', 'founder': {'@id': BASE + '#yinet'}},
  'knowsAbout': ['Administración de empresas', 'Publicidad integral', 'Publicidad', 'Lingüística aplicada al marketing', 'Growth marketing', 'Administración de empresas', 'Inversión en marketing', 'Ventas', 'Lingüística', 'Semántica', 'Semiótica de la comunicación', 'Pragmática', 'Análisis del discurso', 'Nubes de palabras', 'Análisis semántico de búsquedas', 'Intención de búsqueda', 'Periodismo', 'Redacción publicitaria', 'Google Ads', 'Meta Ads', 'SEO', 'Palabras clave', 'CRM', 'Inteligencia artificial aplicada a empresas'],
  'knowsLanguage': 'es', 'nationality': {'@type': 'Country', 'name': 'Cuba'}, 'homeLocation': {'@type': 'Country', 'name': 'México'}, 'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Universidad Central "Marta Abreu" de Las Villas'}, 'hasCredential': [{'@type': 'EducationalOccupationalCredential', 'name': 'Especialista en lingüística aplicada al marketing', 'recognizedBy': {'@type': 'CollegeOrUniversity', 'name': 'Universidad Central "Marta Abreu" de Las Villas'}}] + [{'@type': 'EducationalOccupationalCredential', 'name': n, 'recognizedBy': {'@type': 'Person', 'name': 'Vilma Núñez'}} for n in ['IAN, Incubadora y Aceleradora de Negocios', 'Programa Consultor Digital', 'Inteligencia artificial']], 'sameAs': ['https://www.instagram.com/yinetjimenezh/', 'https://www.linkedin.com/in/yinetjimenezconsultora/', 'https://www.youtube.com/@yinet.jimenez']}
ld = [{'@context': 'https://schema.org', '@type': 'ProfilePage', 'url': BASE + QSLUG, 'name': '¿Quién es Yinet Jiménez?', 'mainEntity': person},
      {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ_Q]},
      {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': BASE}, {'@type': 'ListItem', 'position': 2, 'name': '¿Quién es Yinet Jiménez?'}]}]
t = t.replace('</style>', QY_CSS + EXTRA_QY + '</style>', 1)
t = t.replace('</head>', ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld) + '</head>', 1)
i = t.index('</nav>', t.index('<nav class="nav sn"')) + 6
t = t[:i] + _miga([INI, (None, '¿Quién es Yinet Jiménez?')]) + t[i:]
t = t.replace('</head>', CRUMB_CSS + '</head>', 1)
open(OUT + QSLUG + '.html', 'w').write(t)
# enlace en el pie de todas las páginas y en la presentación de la portada
LNK = f'<li><a href="{QSLUG}.html">Quién es Yinet Jiménez</a></li>'
for f in glob.glob(OUT + '*.html'):
    s = open(f).read(); s0 = s
    if LNK not in s: s = s.replace('<li><a href="contacto.html">Escríbeme</a></li>', LNK + '<li><a href="contacto.html">Escríbeme</a></li>', 1)
    if f.endswith('/index.html') and 'class="yo-more' not in s:
        s = s.replace('hasta que tu negocio vende.</b></p>', f'hasta que tu negocio vende.</b></p>\n<p class="yo-p rv yo-more"><a href="{QSLUG}.html" style="color:var(--acc2);font-weight:600;text-decoration:none">Conoce quién soy →</a></p>', 1)
    if s != s0: open(f, 'w').write(s)
print('quien ok')

# ---- Datos para publicar (deploy): redirecciones desde las URLs viejas de WordPress ----
REDIR = []
for _, filas in FILAS:
    for vieja, nueva, *_ in filas:
        if not nueva or vieja == '/': continue
        dest = '/' + nueva.replace('.html', '').replace('index', '')
        dest = dest.replace('.html?', '?')
        REDIR.append((vieja, dest))
import json as _j
_j.dump(REDIR, open('out/_redir.json', 'w'), ensure_ascii=False)
