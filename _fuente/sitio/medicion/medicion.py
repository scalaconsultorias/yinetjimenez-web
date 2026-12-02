# Medición de la web (Google Analytics 4 y, si hay, Google Ads).
# Uso: python3 _fuente/sitio/medicion/medicion.py            -> parchea los HTML de la raíz del repo
#      deploy_prep.py también llama a aplicar() en cada página.
# Los ID se cambian SOLO aquí.
import os, re, sys

GA4 = 'G-XXXXXXXXXX'      # ID de medición de Google Analytics 4 (Administrar > Flujos de datos)
ADS = ''                  # opcional: 'AW-123456789' (etiqueta de Google Ads)
ADS_LEAD = ''             # opcional: etiqueta de la conversión de formulario, p. ej. 'AbCdEfGh123'

INI, FIN = '<!--medicion-->', '<!--/medicion-->'

# Eventos: formulario enviado (generate_lead, solo si /enviar.php respondió ok), clics a correo,
# teléfono, WhatsApp y redes. Scroll, clics salientes y búsquedas los mide GA4 solo (medición mejorada).
EVENTOS = r'''(function(){var w=window,P=w.parent!==w?w.parent:null;
function g(){var f=w.gtag||(P&&P.gtag);if(f)f.apply(null,arguments)}
var F=w.fetch;if(F&&!w.__medF){w.__medF=1;w.fetch=function(u,o){var p=F.apply(this,arguments);
if(String(u).indexOf('enviar.php')>-1){var t='formulario';try{t=JSON.parse(o.body).tipo||t}catch(e){}
p.then(function(r){r.clone().json().then(function(j){if(j&&j.ok){g('event','generate_lead',{form_type:t,page_path:(P||w).location.pathname});%ADS%}}).catch(function(){})}).catch(function(){})}
return p}}
if(P)return;document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.href,n=null;
if(/^mailto:/.test(h))n='clic_correo';else if(/^tel:/.test(h))n='clic_telefono';else if(/wa\.me|whatsapp/.test(h))n='clic_whatsapp';
else if(/instagram\.com|linkedin\.com|youtube\.com|facebook\.com|tiktok\.com/.test(h))n='clic_red_social';
if(n)g('event',n,{link_url:h,page_path:location.pathname})},true)})();'''


def bloque(solo_eventos=False):
    ads_conv = f"g('event','conversion',{{send_to:'{ADS}/{ADS_LEAD}'}});" if ADS and ADS_LEAD else ''
    ev = '<script>' + EVENTOS.replace('%ADS%', ads_conv) + '</script>'
    if solo_eventos:  # calculadoras dentro de un iframe: avisan a la página que las contiene
        return INI + ev + FIN
    cfg = f"gtag('config','{GA4}');" + (f"gtag('config','{ADS}');" if ADS else '')
    return (INI + f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4}"></script>'
            f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());{cfg}</script>"
            + ev + FIN)


def aplicar(h, solo_eventos=False):
    h = re.sub(re.escape(INI) + '.*?' + re.escape(FIN), '', h, flags=re.S)
    b = bloque(solo_eventos)
    m = re.search(r'<head[^>]*>', h, re.I)
    if not m:
        return h
    # justo después de <meta charset> si está al principio; si no, al abrir <head>
    c = re.search(r'<meta charset[^>]*>', h[m.end():m.end() + 400], re.I)
    k = m.end() + c.end() if c else m.end()
    return h[:k] + b + h[k:]


def pagina_medible(nombre):
    return nombre.endswith('.html') and not nombre.startswith('google')


if __name__ == '__main__':
    if GA4.startswith('G-XXX'):
        sys.exit('Falta el ID de GA4 en medicion.py')
    raiz = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', '..', '..')
    n = 0
    for f in sorted(os.listdir(raiz)):
        if not pagina_medible(f):
            continue
        p = os.path.join(raiz, f)
        h = open(p, encoding='utf-8').read()
        nuevo = aplicar(h, solo_eventos=f.startswith('herramienta-'))
        if nuevo != h:
            open(p, 'w', encoding='utf-8').write(nuevo); n += 1
    print('páginas con medición:', n)
