# Copia landings/out a deploy/ lista para Hostinger (Apache): URLs sin .html, canónicas, sitemap, robots, .htaccess con 301 desde WordPress
import os, re, shutil, json, datetime
SRC='landings/out'; DST='deploy'; BASE='https://yinetjimenez.com'
if os.path.exists(DST):
    for f in os.listdir(DST):
        if f=='.git': continue
        p=os.path.join(DST,f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
else: os.makedirs(DST)
shutil.copytree(SRC+'/img', DST+'/img')
NOINDEX={'mapa.html','gracias.html','newsletter-gracias.html','inicio.html','eventia.html'}
pages=sorted(f for f in os.listdir(SRC) if f.endswith('.html') and f!='mapa.html' and not f.startswith('herramienta-'))
for _f in os.listdir(SRC):
    if _f.startswith('herramienta-'): shutil.copy(os.path.join(SRC,_f), os.path.join(DST,_f))  # calculadoras: van tal cual (noindex), se muestran dentro de los posts  # mapa.html = revisión interna viejo→nuevo, no se publica
import sys; sys.path.insert(0,'sitio/seo_final'); import seo_pass
ENVIO_JS=open('sitio/envio/envio.js',encoding='utf-8').read()
shutil.copy('sitio/envio/enviar.php', DST+'/enviar.php')
shutil.copy('sitio/envio/enviar-scala.php', DST+'/enviar-scala.php')  # formularios de scalaconsultorias.com (Cloudflare)
shutil.copy('sitio/favicon/favicon.ico', DST+'/favicon.ico'); shutil.copy('sitio/favicon/favicon.svg', DST+'/favicon.svg')
shutil.copy('sitio/google03cc6525c56789e5.html', DST+'/google03cc6525c56789e5.html')  # verificación de Search Console: no borrar
shutil.copy('sitio/4b90c54b0956465dc7defdb93d3169b0.txt', DST+'/4b90c54b0956465dc7defdb93d3169b0.txt')  # clave IndexNow (Bing, Yandex...): no borrar
for _n in ('32','48','180','192','512'): shutil.copy(f'sitio/favicon/fav{_n}.png', DST+f'/img/favicon-{_n}.png')
shutil.copy('sitio/favicon/logo-yinet-jimenez.png', DST+'/img/logo-yinet-jimenez.png')  # logo de los datos estructurados (512x512, fondo sólido)
# Avisos push (OneSignal, app "Yinet Jiménez"). El SDK se carga después de "load" para no frenar la página.
open(DST+'/OneSignalSDKWorker.js','w').write('importScripts("https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.sw.js");\n')
PUSH='<script>window.OneSignalDeferred=window.OneSignalDeferred||[];OneSignalDeferred.push(async function(OneSignal){await OneSignal.init({appId:"9c6f9a02-9481-4119-ba5f-86aea4116b60"});try{OneSignal.User.addTag("origen",location.pathname)}catch(e){}});addEventListener("load",function(){setTimeout(function(){var s=document.createElement("script");s.src="https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js";s.defer=1;document.head.appendChild(s)},1500)});</script>'
FAV='<link rel="icon" href="/favicon.ico?v=3" sizes="48x48"><link rel="icon" href="/favicon.svg?v=3" type="image/svg+xml"><link rel="icon" type="image/png" sizes="48x48" href="/img/favicon-48.png?v=3"><link rel="icon" type="image/png" sizes="192x192" href="/img/favicon-192.png?v=3"><link rel="apple-touch-icon" sizes="180x180" href="/img/favicon-180.png?v=3"><meta name="theme-color" content="#14110F">'
def clean(slug):
    if slug=='index': return '/'
    if slug.startswith('portafolio-'): return '/portafolio/'+slug[11:]  # fichas dentro de /portafolio/ (pedido de Yinet, 12-dic-2026)
    return '/'+slug
PF_LINK=re.compile(r'(href="|yinetjimenez\.com)/portafolio-([a-z0-9\-]+)(?=["#?<])')
for f in pages:
    h=open(os.path.join(SRC,f),encoding='utf-8').read()
    slug=f[:-5]
    if '</head>' not in h: h=h.replace('</title>','</title></head>',1)  # p. ej. eventia.html no cierra <head>
    # título, descripción y demás metadatos que quedaron dentro de <body> (portada) -> a <head>
    _he=h.find('</head>'); _ti=h.find('<title>')
    if _he!=-1 and _ti>_he:
        _st=h.find('<style',_ti); _st=_st if _st!=-1 else len(h)
        _blk=h[_he:_st]; _tags=re.findall(r'<title>.*?</title>|<meta [^>]*>|<link [^>]*>',_blk,re.S)
        for _t in _tags: _blk=_blk.replace(_t,'',1)
        h=h[:_he]+''.join(_tags)+_blk+h[_st:]
    # enlaces internos a URLs limpias
    h=re.sub(r'href="(?!https?:|#|mailto:|tel:|/)([a-z0-9\-]+)\.html([?#][^"]*)?"', lambda m: f'href="{clean(m.group(1))}{m.group(2) or ""}"', h)
    h=re.sub(r'(src|href)="img/', r'\1="/img/', h)
    canon = BASE+'/' if slug in ('index','inicio') else BASE+clean(slug)
    extra=FAV+f'<link rel="canonical" href="{canon}">'
    if f in NOINDEX: extra+='<meta name="robots" content="noindex,follow">'
    h=h.replace('</head>', extra+'</head>',1)
    h=h.replace('<p class="fine">Toma 2 minutos. Tus datos son confidenciales.</p>','<p class="fine">Toma 2 minutos. Tus datos son confidenciales: lee el <a href="/politica-de-privacidad" style="color:inherit;text-decoration:underline">aviso de privacidad</a>.</p>')
    if '<form' in h:
        k=h.rindex('</body>'); h=h[:k]+ENVIO_JS+h[k:]
    h=h.replace('2026 Yinet Jiménez · CEO de Scala Consultorías. Todos los derechos reservados.','2026 Yinet Jiménez · CEO de <a href="https://scalaconsultorias.com/" style="color:inherit;text-decoration:underline;text-underline-offset:3px">Scala Consultorías</a>. Todos los derechos reservados.')
    k=h.rfind('</body>'); h=h+PUSH if k==-1 else h[:k]+PUSH+h[k:]
    h=seo_pass.aplicar(h, slug, canon, f in NOINDEX)
    h=PF_LINK.sub(r'\1/portafolio/\2', h)
    open(os.path.join(DST,f),'w',encoding='utf-8').write(h)
# sitemap
hoy=datetime.date.today().isoformat()
urls=[BASE+'/' if p=='index.html' else BASE+clean(p[:-5]) for p in pages if p not in NOINDEX]
open(DST+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{hoy}</lastmod></url>\n' for u in urls)+'</urlset>\n')
open(DST+'/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
# .htaccess
red=json.load(open(SRC+'/_redir.json'))
L=['# Web nueva de yinetjimenez.com (generada; no editar a mano)','Options -MultiViews','DirectoryIndex index.html','RewriteEngine On','','# Carpetas internas que no deben verse','RewriteRule ^(_fuente|\.git|\.github)(/|$) - [F,L]','RewriteRule ^README\.md$ - [F,L]','',
   '# https, sin www y cualquier otro dominio (yinetjimenez.mx) -> yinetjimenez.com','RewriteCond %{HTTPS} off [OR]','RewriteCond %{HTTP_HOST} !^yinetjimenez\\.com$ [NC]','RewriteRule ^ https://yinetjimenez.com%{REQUEST_URI} [L,R=301]','',
   '# URLs viejas de WordPress -> paginas nuevas (301)']
for vieja,dest in red:
    if dest.strip('/')==vieja.strip('/'): continue  # misma URL: la cubre la regla de barra final
    pat='^'+re.escape(vieja.strip('/')).replace('\\-','-')+'/?$'
    if '?' in dest:
        path,q=dest.split('?',1); L.append(f'RewriteRule {pat} {path}?{q} [L,R=301]')
    else: L.append(f'RewriteRule {pat} {dest} [L,R=301,QSD]')
L+=['RewriteRule ^masterclass/?$ / [L,R=301]','RewriteRule ^styles/?$ / [L,R=301]','RewriteRule ^feed/?$ /blog [L,R=301]','',
    '# Barra final -> sin barra (URLs viejas de WordPress con la misma ruta)','RewriteCond %{REQUEST_FILENAME} !-d','RewriteRule ^(.+)/$ /$1 [L,R=301]','',
    '# Fichas del portafolio: /portafolio-x -> /portafolio/x (301) y /portafolio/x sirve portafolio-x.html','RewriteCond %{THE_REQUEST} \\s/portafolio-([a-z0-9\\-]+)(\\.html)?[\\s?/]','RewriteRule ^ /portafolio/%1 [L,R=301]','RewriteCond %{DOCUMENT_ROOT}/portafolio-$1.html -f','RewriteRule ^portafolio/([a-z0-9\\-]+)/?$ portafolio-$1.html [L]','',
    '# /pagina.html -> /pagina','RewriteCond %{REQUEST_URI} !^/google[0-9a-f]+\\.html$','RewriteCond %{THE_REQUEST} \\s/([^.\\s?]+)\\.html[\\s?]','RewriteRule ^ /%1 [L,R=301]','RewriteRule ^index$ / [L,R=301]','',
    '# /pagina -> pagina.html','RewriteCond %{REQUEST_FILENAME} !-f','RewriteCond %{REQUEST_FILENAME} !-d','RewriteCond %{DOCUMENT_ROOT}/$1.html -f','RewriteRule ^([a-z0-9\\-]+)/?$ $1.html [L]','',
    'ErrorDocument 404 /404.html','',
    '<IfModule mod_expires.c>','ExpiresActive On','ExpiresByType image/jpeg "access plus 1 year"','ExpiresByType image/png "access plus 1 year"','ExpiresByType image/webp "access plus 1 year"','ExpiresByType text/html "access plus 0 seconds"','</IfModule>',
    '<IfModule mod_deflate.c>','AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/xml','</IfModule>']
open(DST+'/.htaccess','w').write('\n'.join(L)+'\n')
# 404
idx=open(DST+'/index.html',encoding='utf-8').read()
n0=idx.index('<nav'); n1=idx.index('</nav>')+6; s0=idx.rindex('<section',0,n0); f0=idx.index('<footer')
caja='<div style="min-height:60vh;display:grid;place-items:center;text-align:center;padding:80px 24px"><div><h1 style="font:600 clamp(40px,6vw,72px)/1 \'Inter Tight\',sans-serif;letter-spacing:-.04em;margin:0 0 16px">Esta página no existe.</h1><p style="font:18px/1.5 Inter,sans-serif;color:#5b5550">Pero tu negocio sí. <a href="/" style="color:#B5532B">Vuelve al inicio</a>.</p></div></div>'
p404=idx[:s0]+'<section class="scr">'+idx[n0:n1]+caja+'</section>\n'+idx[f0:]
p404=re.sub(r'<script type="application/ld\+json">.*?</script>','',p404,flags=re.S)
p404=re.sub(r'<title>.*?</title>','<title>Página no encontrada | Yinet Jiménez</title>',p404,count=1,flags=re.S)
p404=p404.replace('</head>','<meta name="robots" content="noindex"></head>',1)
open(DST+'/404.html','w',encoding='utf-8').write(p404)
import optimizar; optimizar.optimizar(DST)  # WebP y CSS sin usar (sitio/seo_final/optimizar.py), siempre al final
print(len(pages),'paginas',len(urls),'en sitemap',len(red),'redirecciones')
