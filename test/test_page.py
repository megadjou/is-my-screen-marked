"""Real-browser tests. Needs: pip install playwright numpy pillow; playwright install chromium
Run: python3 test/test_page.py     (CHROME=/path/to/chrome to use your own)"""
import asyncio,io,os,sys,pathlib,numpy as np
from PIL import Image
from playwright.async_api import async_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent; URL=(ROOT/'index.html').as_uri(); bad=0
LAYER="position:fixed;inset:0;z-index:99;pointer-events:none;"
def text(op,s='A.TESTER 25-12 '): return f"<div class=ov style='{LAYER}opacity:{op};font:700 34px sans-serif;color:#000;line-height:90px;overflow:hidden'>{s*260}</div>"
def check(n,got,want):
    global bad; ok=got in want if isinstance(want,tuple) else got==want; bad+=not ok; print('ok  ' if ok else 'FAIL',n,'->',got,'' if ok else f'(wanted {want})')
arr=lambda b:np.array(Image.open(io.BytesIO(b)).convert('RGB'))
def png(a): f=io.BytesIO(); Image.fromarray(a.astype(np.uint8)).save(f,'PNG'); return f.getvalue()
async def shot(pg,ov=''):
    await pg.evaluate("document.querySelector('#card').style.display='block';ISMS.drawCard()")
    if ov: await pg.evaluate("o=>document.body.insertAdjacentHTML('beforeend',o)",ov)
    b=await pg.screenshot(); await pg.evaluate("document.querySelector('#card').style.display='none';document.querySelectorAll('.ov').forEach(e=>e.remove())"); return b
async def give(pg,b,name='s.png',mime='image/png'):
    await pg.evaluate("ISMS.state.last=null;ISMS.state.repeat=null"); await pg.set_input_files('#file',dict(name=name,mimeType=mime,buffer=b)); 
    for _ in range(600):
        if await pg.evaluate("!!ISMS.state.last"): break
        await asyncio.sleep(.05)
    return await pg.evaluate("ISMS.state.last.kind")
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    async def page(w=1280,h=800,s=1):
        c=await b.new_context(viewport=dict(width=w,height=h),device_scale_factor=s); g=await c.new_page(); g.on('pageerror',lambda e:check('page error',str(e),'none')); await g.goto(URL); return g
    for s in (1,1.25,1.5,2):
        g=await page(s=s)
        check(f'{s}x clean',await give(g,await shot(g)),'clean')
        check(f'{s}x name at 1%',await give(g,await shot(g,text(.01))),'mark')
        check(f'{s}x name at 0.4%',await give(g,await shot(g,text(.004))),'mark')
        check(f'{s}x night mode',await give(g,await shot(g,f"<div class=ov style='{LAYER}background:rgba(255,140,0,.12)'></div>")),'clean')
        check(f'{s}x pointer',await give(g,await shot(g,"<div class=ov style='position:fixed;left:400px;top:80px;width:12px;height:18px;z-index:99;background:#000'></div>")),'local')
    g=await page(); base=arr(await shot(g)); rng=np.random.default_rng(1)
    dots=base.astype(int); y,x=rng.integers(0,800,400),rng.integers(0,1280,400); dots[y,x,2]+=np.where(dots[y,x,2]>127,-1,1); check('400 single pixels, one step',await give(g,png(dots)),'mark')
    two=np.full((1080,1280+1920,3),70); two[:1080,1280:]=rng.integers(0,255,(1080,1920,3)); two[140:940,:1280]=base; check('two monitors, clean',await give(g,png(two)),'clean')
    two[140:940,:1280]=arr(await shot(g,text(.01))); check('two monitors, marked',await give(g,png(two)),'mark')
    noise=lambda s:np.clip(base.astype(int)+np.random.default_rng(s).integers(-1,2,base.shape),0,255)
    await g.reload(); await shot(g); await give(g,png(noise(1))); await give(g,png(noise(2))); check('random noise, two shots',await g.inner_text('#result h2'),'Probably just noise')
    m=await shot(g,text(.01)); await give(g,m); await give(g,m); check('mark, two shots',await g.inner_text('#result h2'),'Something is there, and it’s the same both times')
    for q in (95,75,40):
        f=io.BytesIO(); Image.fromarray(base).save(f,'JPEG',quality=q); check(f'JPG quality {q}',await give(g,f.getvalue(),'s.jpg','image/jpeg'),'lossy')
    check('some other picture',await give(g,png(rng.integers(0,255,(800,1280,3)))),'notcard'); check('plain white',await give(g,png(np.full((800,1280,3),255))),'notcard'); check('part of the screen',await give(g,png(base[:400])),'small')
    check('card shrunk then padded',await give(g,png(np.pad(np.array(Image.fromarray(base).resize((1100,688))),((60,60),(100,100),(0,0))))),('notcard','lossy'))
    await g.reload(); await g.fill('#name','Ada Lovelace'); await g.click('#demo'); check('demo',await g.inner_text('#result h2'),'There it is'); check('demo finds name and code',await g.evaluate('ISMS.state.demo.join()'),'mark,mark')
    net=await g.evaluate("fetch('https://example.com').then(()=>'sent',()=>'blocked')"); check('page cannot send anything',net,'blocked')
    g=await page(393,852,3); check('phone size, status bar',await give(g,png(np.vstack([np.full((150,1179,3),250),arr(await shot(g,text(.01)))]))),'mark')
    await b.close()
  print('\nall good' if not bad else f'\n{bad} failed'); sys.exit(bool(bad))
asyncio.run(main())
