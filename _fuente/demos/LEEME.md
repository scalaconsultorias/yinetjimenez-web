# Demos de propuesta (yinetjimenez.com/demos)

- Cada demo vive en `demos/<slug>/` (publicado) y su fuente en `_fuente/demos/<slug>/` (no se publica).
- Plantilla modelo: `_fuente/demos/xival/index.tpl.html` (propuesta Scala arriba + tienda tipo IKEA abajo, notas al tocar, ventanas de servicio con ejemplo).
- Construir: `python3 _fuente/demos/construir.py <slug>`
- Portal con código: `demos/index.html` (mapa SHA-256 del código en mayúsculas -> `"<slug>/?demo=1"`).
- `robots.txt` bloquea `/demos/` y cada demo lleva `noindex`.
