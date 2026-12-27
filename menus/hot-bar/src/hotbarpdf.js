const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:816,height:1056}, deviceScaleFactor:2 });
  const D='/home/user/Northide-Bakery/menus/hot-bar/';
  await p.goto('file://'+D+'monday.html',{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
  console.log(await p.evaluate(()=>[...document.querySelectorAll('.page')].map((pg,i)=>{const f=pg.querySelector('footer').getBoundingClientRect().top; const els=[...pg.querySelectorAll('.inner *')]; const bot=Math.max(...els.map(e=>e.getBoundingClientRect().bottom)); return `p${i+1}: contentBottom=${Math.round(bot-pg.getBoundingClientRect().top)} footerTop=${Math.round(f-pg.getBoundingClientRect().top)}`}).join('\n')));
  await p.pdf({ path:D+'monday-hot-bar.pdf', format:'Letter', printBackground:true, preferCSSPageSize:true });
  const pages = await p.$$('.page');
  for (let i=0;i<pages.length;i++) await pages[i].screenshot({ path:D+`monday-page-${i+1}.png` });
  await b.close();
})();
