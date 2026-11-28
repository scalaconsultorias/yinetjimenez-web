# Velocidad, paso final de deploy_prep (después del SEO):
# 1) Fotos en WebP (misma foto, 3-4 veces más liviana) + versión de 800 px para celular (srcset).
#    og:image y JSON-LD siguen en JPG (las redes sociales lo prefieren).
# 2) CSS sin usar fuera de cada página: cada página trae los estilos de TODO el sitio (~140 KB);
#    se quitan las reglas cuyas clases/ids no aparecen en esa página (ni en su HTML ni en su JavaScript).
#    Criterio conservador: ante la duda, la regla se queda.
import os, re
from PIL import Image

CALIDAD = 80
CHICA = 800  # ancho de la versión para celular

def fotos_webp(dimg):
    """Crea x.webp (y x-800.webp si es ancha) junto a cada JPG/PNG. Devuelve {nombre: (ancho, tiene_chica)}."""
    info = {}
    for f in os.listdir(dimg):
        base, ext = os.path.splitext(f)
        if ext.lower() not in ('.jpg', '.jpeg', '.png') or f.startswith('favicon'): continue
        src = os.path.join(dimg, f)
        im = Image.open(src)
        if im.mode not in ('RGB', 'RGBA'): im = im.convert('RGBA' if 'transparency' in im.info or im.mode in ('P', 'LA') else 'RGB')
        w, h = im.size
        dst = os.path.join(dimg, base + '.webp')
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
            im.save(dst, 'WEBP', quality=CALIDAD, method=6)
        chica = w > CHICA * 1.25
        if chica:
            dch = os.path.join(dimg, f'{base}-{CHICA}.webp')
            if not os.path.exists(dch) or os.path.getmtime(dch) < os.path.getmtime(src):
                im.resize((CHICA, round(h * CHICA / w)), Image.LANCZOS).save(dch, 'WEBP', quality=CALIDAD, method=6)
        # si por algún motivo el WebP pesa más que el original, no se usa
        if os.path.getsize(dst) >= os.path.getsize(src): continue
        info[f] = (w, chica)
    return info

def _img_tag(m, info):
    tag = m.group(0)
    s = re.search(r'\ssrc="/img/([^"?#]+)"', tag)
    if not s or s.group(1) not in info or 'srcset=' in tag: return tag
    f = s.group(1); base = os.path.splitext(f)[0]; w, chica = info[f]
    tag = tag.replace(s.group(0), f' src="/img/{base}.webp"', 1)
    if chica:
        tag = tag[:-1].rstrip('/').rstrip() + f' srcset="/img/{base}-{CHICA}.webp {CHICA}w, /img/{base}.webp {w}w" sizes="(max-width: 700px) 100vw, {min(w, 1200)}px">'
    return tag

def _css_url(m, info):
    f = m.group(2)
    return f'url({m.group(1)}/img/{os.path.splitext(f)[0]}.webp{m.group(1)})' if f in info else m.group(0)

# ---------------- CSS ----------------
def _split_top(s, sep=','):
    out, d, cur = [], 0, ''
    for ch in s:
        if ch in '([': d += 1
        elif ch in ')]': d -= 1
        if ch == sep and d == 0: out.append(cur); cur = ''
        else: cur += ch
    out.append(cur); return out

def _bloques(css):
    """Divide CSS en [(prelude, cuerpo)] de primer nivel; cuerpo None para sentencias sueltas (@import ...;)."""
    i, n, out = 0, len(css), []
    while i < n:
        j = i
        while j < n and css[j] not in '{;': j += 1
        if j >= n: break
        pre = css[i:j].strip()
        if css[j] == ';': out.append((pre, None)); i = j + 1; continue
        d, k = 1, j + 1
        while k < n and d:
            if css[k] == '{': d += 1
            elif css[k] == '}': d -= 1
            k += 1
        out.append((pre, css[j + 1:k - 1])); i = k
    return out

_FUNC = re.compile(r':(?:not|is|where|has|nth-[a-z-]+|host|host-context|lang|dir)\((?:[^()]|\([^()]*\))*\)')
def _sirve(sel, tokens):
    s = _FUNC.sub('', sel)
    s = re.sub(r'\[[^\]]*\]', '', s)
    s = re.sub(r'::?[a-zA-Z-]+(\([^)]*\))?', '', s)
    for nombre in re.findall(r'[.#](-?[_a-zA-Z][\w-]*)', s):
        if nombre not in tokens: return False
    return True

def _purgar(css, tokens):
    out = []
    for pre, cuerpo in _bloques(css):
        if cuerpo is None: out.append(pre + ';'); continue
        if pre.startswith('@'):
            kw = pre.split()[0].lower()
            if kw in ('@media', '@supports', '@container', '@layer', '@document'):
                dentro = _purgar(cuerpo, tokens)
                if dentro.strip(): out.append(pre + '{' + dentro + '}')
            else:
                out.append(pre + '{' + cuerpo + '}')  # @keyframes, @font-face, @property, @page...
            continue
        sels = [x for x in _split_top(pre) if x.strip() and _sirve(x, tokens)]
        if sels: out.append(','.join(x.strip() for x in sels) + '{' + cuerpo + '}')
    return ''.join(out)

def purgar_css(h):
    estilos = list(re.finditer(r'(<style[^>]*>)(.*?)(</style>)', h, re.S))
    if not estilos: return h
    resto = re.sub(r'<style[^>]*>.*?</style>', ' ', h, flags=re.S)
    tokens = set(re.findall(r'[\w-]+', resto))
    partes, k = [], 0
    for m in estilos:
        css = re.sub(r'/\*.*?\*/', '', m.group(2), flags=re.S)
        partes.append(h[k:m.start()] + m.group(1) + _purgar(css, tokens) + m.group(3)); k = m.end()
    return ''.join(partes) + h[k:]

def optimizar(dst):
    info = fotos_webp(os.path.join(dst, 'img'))
    antes = despues = 0
    for f in os.listdir(dst):
        if not f.endswith('.html') or f.startswith('google'): continue
        p = os.path.join(dst, f); h = open(p, encoding='utf-8').read(); antes += len(h)
        h = re.sub(r'<img\b[^>]*>', lambda m: _img_tag(m, info), h)
        h = re.sub(r'url\((["\']?)/?img/([^)"\']+)\1\)', lambda m: _css_url(m, info), h)
        h = purgar_css(h)
        despues += len(h)
        open(p, 'w', encoding='utf-8').write(h)
    print(f'optimizar: {len(info)} fotos en WebP, HTML {antes // 1024} KB -> {despues // 1024} KB')

if __name__ == '__main__':
    import sys; optimizar(sys.argv[1])
