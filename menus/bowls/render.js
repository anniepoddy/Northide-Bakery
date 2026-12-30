const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:816,height:1056}, deviceScaleFactor:2 });
  await p.goto('file://'+__dirname+'/bowls.html',{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready);
  console.log(await p.evaluate(()=>{const pg=document.querySelector('.page');const f=pg.querySelector('footer').getBoundingClientRect().top;const bot=Math.max(...[...pg.querySelectorAll('.frame > :not(footer) *')].map(e=>e.getBoundingClientRect().bottom));return 'contentBottom='+Math.round(bot)+' footerTop='+Math.round(f)}));
  await p.pdf({ path:__dirname+'/plates-menu.pdf', format:'Letter', printBackground:true, preferCSSPageSize:true });
  await (await p.$('.page')).screenshot({ path:__dirname+'/plates-menu.png' });
  await b.close();
})();
