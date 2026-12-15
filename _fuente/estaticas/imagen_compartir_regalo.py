import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1200,'height':630},device_scale_factor=1)
        async def ruta(r):
            u=r.request.url
            if u.startswith('file:') and '/yinetjimenez-web/img/' not in u: return await r.continue_()
            await r.abort()
        await pg.route('**/*',ruta)
        await pg.goto('file:///home/claude/yinetjimenez-web/regalo-crm-clinica.html')
        await pg.add_style_tag(content='@font-face{font-family:"Inter Tight";font-weight:600;src:url(file:///tmp/fnt/inter-tight-latin-600-normal.woff2)}@font-face{font-family:"JetBrains Mono";font-weight:500;src:url(file:///tmp/fnt/jetbrains-mono-latin-500-normal.woff2)}.rg-saltar,.rg-tip,.rg-son,.rg-yt{display:none!important}.rg-flota{animation:none!important}.rg-escena{margin-top:-6px!important;width:340px!important}.rg-caja{transform:none!important}.rg-intro{gap:0}')
        await pg.evaluate("document.querySelector('.rg-intro h1').innerHTML='Tienes un <span>regalo.</span>';document.querySelector('.rg-pill').innerHTML='<i></i>Navidad 2026 · Scala Consultorías'")
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path='/home/claude/yinetjimenez-web/img/regalo-crm/compartir-regalo.jpg',type='jpeg',quality=88)
        await b.close()
asyncio.run(main())
