import asyncio,re,os,glob,subprocess,sys
from playwright.async_api import async_playwright
O="/home/claude/dagalab-repo"
pages=["/"]+sorted("/"+os.path.relpath(os.path.dirname(f),O)+"/" for f in glob.glob(O+"/*/**/index.html",recursive=True))
async def main():
    srv=subprocess.Popen([sys.executable,"-m","http.server","8765","-d",O],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    await asyncio.sleep(1)
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for u in pages:
            for w in (1280,390):
                pg=await b.new_page(viewport={"width":w,"height":800}); bad=set(); errs=[]
                await pg.route("**/*",lambda r: r.continue_() if "localhost" in r.request.url else r.abort())
                pg.on("response",lambda r: bad.add(r.url.split("8765")[1]) if r.status>=400 and "8765" in r.url else None)
                pg.on("pageerror",lambda e: errs.append(str(e)[:80]))
                await pg.goto("http://localhost:8765"+u,wait_until="domcontentloaded")
                await pg.wait_for_timeout(600)
                await pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
                await pg.wait_for_timeout(900)
                H=await pg.evaluate('document.body.scrollHeight')
                for y in range(0,H,400):
                    await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(90)
                await pg.wait_for_timeout(1200)
                await pg.evaluate('window.scrollTo(0,0)')
                wid=await pg.evaluate("document.documentElement.scrollWidth")
                hrefs=await pg.evaluate("[...document.querySelectorAll('a[href],img[src]')].map(e=>e.getAttribute('href')||e.getAttribute('src'))")
                broken={h for h in hrefs if h and h.startswith('/') and not os.path.exists(O+h.split('#')[0].split('?')[0])}
                old=sorted({h for h in hrefs if h and 'dagarin.es' in h})
                if w==1280: print(u,"viejos:",old)
                if bad or broken or errs or wid>w+1: print(u,w,"ancho",wid,"404:",sorted(bad|broken),errs[:3])
                if u!="/": await pg.screenshot(path=f"/home/claude/sitegen/{u.strip('/').replace('/','_')}-{w}.png",full_page=True)
                await pg.close()
        await b.close()
    srv.terminate()
asyncio.run(main())
