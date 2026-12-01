import os
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); URL='file://'+ROOT+'/index.full.html'
def E(*a): print('::error::'+' '.join(str(x) for x in a)[:900])
with sync_playwright() as p:
    b=p.chromium.launch(); E('chromium',b.version)
    for mode in ('viva','noviva'):
        ctx=b.new_context(viewport={'width':1024,'height':800}); pg=ctx.new_page(); dl=[]
        pg.on('dialog',lambda d:(dl.append(d.message),d.accept()))
        pg.add_init_script("try{if(localStorage.getItem('zzWelcomeAt')===null)localStorage.setItem('zzWelcomeAt',String(Date.now()))}catch(e){}")
        if mode=='noviva': pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.getElementById('zz-viva');s&&s.remove()})")
        pg.goto(URL+'#/05'); pg.wait_for_function("()=>window.Annot&&Annot.isReady()"); pg.wait_for_timeout(300)
        cid=pg.evaluate("()=>{const c=[...document.querySelectorAll('article.card')].filter(c=>c.offsetParent)[0];c.querySelector('header').click();return c.id}")
        pg.wait_for_function("id=>document.querySelector('#'+id+' .ans').clientWidth>0", arg=cid); pg.wait_for_timeout(200)
        pg.evaluate("()=>Annot._debug.setOn(true)"); sel='#%s .ans'%cid
        info="s=>{const a=document.querySelector(s).getBoundingClientRect();return JSON.stringify([scrollY,Math.round(a.top),Math.round(a.bottom),document.elementsFromPoint(innerWidth/2,innerHeight/2).slice(0,4).map(x=>x.tagName+'.'+String(x.className).slice(0,30)+'#'+x.id)])}"
        E(mode,cid,'before',pg.evaluate(info,sel))
        pg.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",sel); pg.wait_for_timeout(150)
        E(mode,'after scroll',pg.evaluate(info,sel))
        pg.click('#an-bar [data-a=ws]'); pg.wait_for_timeout(800)
        E(mode,'ws count',pg.locator(sel+' > .an-ws').count(),'any ws',pg.evaluate("()=>[...document.querySelectorAll('.an-ws')].map(e=>(e.closest('article')||{}).id+':'+e.getBoundingClientRect().height)"),'dialogs',dl,pg.evaluate(info,sel))
        ctx.close()
    b.close()
