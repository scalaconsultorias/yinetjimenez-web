# yinetjimenez.com

Web de Yinet Jiménez (Scala Consultorías). Sitio estático en HTML, listo para Hostinger (Apache).

- La raíz del repositorio **es** la web: se publica tal cual en `public_html`.
- `.htaccess`: https sin www, URLs limpias (`/contacto` sirve `contacto.html`), 301 desde las direcciones viejas de WordPress y página 404.
- `sitemap.xml` y `robots.txt` para Google.
- `_fuente/`: generador en Python (bloqueado en el servidor). Para regenerar:
  1. `cd _fuente/landings && python3 build2.py` (copia antes `img/` de la raíz a `_fuente/landings/out/img/` y `_fuente/estaticas/eventia.html` a `_fuente/landings/out/`).
  2. `cd _fuente && python3 deploy_prep.py` y copia `deploy/` a la raíz.

No editar a mano los `.html` de la raíz: se sobrescriben al regenerar.

Después de regenerar, correr `python3 _fuente/sitio/menu_fijo_pie.py` (menú siempre fijo y pie sencillo en todas las páginas).

Después, correr `python3 _fuente/sitio/favicon_logo.py` (favicon «y.» en todas las páginas y logo en los datos estructurados).
