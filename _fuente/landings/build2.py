import os
D=os.path.dirname(os.path.abspath(__file__))
g=globals()
for f in ('base_head.py','../sitio/ajustes.py','disenos.py','../sitio/seo.py','base_tail.py','../sitio/herramientas.py','../sitio/quizzes.py','../sitio/sitio.py','../sitio/blog_editorial.py','../sitio/mercado.py','../sitio/consumo.py','../sitio/ciudades.py','../sitio/portafolio.py','../sitio/mapa.py','../sitio/quien.py','../sitio/mapa_sitio.py'):
    exec(compile(open(os.path.join(D,f)).read(),f,'exec'),g)
