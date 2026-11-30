import asyncio,json,sys
from playwright.async_api import async_playwright
T=['scorp','zomb','cobra','rbB','ghost','shell','kcrab','tank','gtank','glizard','gzomb','boss','bossC','bossT','bossZ','bossG']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page()
    await pg.goto('file://"+sys.argv[1]+"');await pg.wait_for_timeout(1500)
    r=await pg.evaluate("""(T)=>{const out=[];for(const t of T)for(const dv of [0,1,2]){const P=__P();P.diff=dv;__m('desert');__MAP().heat=0;start(0,false);const S=__S(),p=S.p;S.g.block=0;S.en.length=0;S.spawnT=1e9;__spa(t,p.x+30,p.y);const e=S.en[0];e.x=p.x+e.r;e.y=p.y;e.hp=1e12;
        const mx=p.max;p.hp=mx;p.inv=0;e.s=1;e.st=0.0001;e.chg=0;e.tel=0;e.chT=99;e.fc=99;e.sw=99;const h0=p.hp;__U(1/60);const got=h0-p.hp;
        const arm=Math.max(.25,1-.08*S.pas.armor-S.ch.armor-S.g.armor/100);out.push({t,dv,dmg:e.dmg,maxHP:mx,cap:mx*.4,got,arm});P.diff=0}return out}""",T)
    print(json.dumps(r))
    await b.close()
asyncio.run(main())
