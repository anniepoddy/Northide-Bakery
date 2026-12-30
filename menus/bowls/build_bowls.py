# Builds bowls.html. Render: node render.js
PRICE='10.95'
BOWLS=[
 ('Chicken Cutlet','Kotlet z kurczaka','cutlet-b.jpg','center 85%','Breaded chicken cutlet, two scoops of mashed potatoes and your choice of salad.'),
 ('Protein','Kurczak z ryżem','protein.jpg','center 40%','Seasoned chicken breast with rice, broccoli and roasted carrots.'),
 ('Kielbasa & Pickle','Kiełbasa z ogórkiem','kielbasa.jpg','center 45%','Sautéed kielbasa with onions, buttery mashed potatoes and house-made pickles.'),
 ('Pierogi','Pierogi ruskie','pierogi-a.jpg','center','Six cheese & potato pierogi with fried onions, sour cream and your choice of salad.'),
 ('Polish','Talerz polski','polish.jpg','center','Sautéed kielbasa, cheese & potato pierogi and stuffed cabbage, with your choice of salad.'),
]
e=lambda s:s.replace('&','&amp;')
cards=''.join(f'''<article><div class="ph" style="background-image:url(photos/{f});background-position:{pos}"></div><h2>{e(n)}</h2><p class="pl">{e(p)}</p><p class="d">{e(d)}</p></article>''' for n,p,f,pos,d in BOWLS)
info=f'''<article class="info"><h3>How it works</h3><p class="d">Every bowl is packed fresh from our hot food bar and priced by weight, ${PRICE} per pound.</p><h3>Salad choices</h3><p class="d">Beet · Carrot · Sauerkraut<br>Coleslaw · Spring salad</p></article>'''
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Bowls · Northside Bakery</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,400..700,50&family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="bowls.css"></head><body>
<div class="page"><header><img class="logo" src="logo-blue.png" alt="Northside Bakery"><div class="t"><h1>Bowls</h1><p class="sub">Miski · Polish home cooking to go</p></div><p class="pr">${PRICE}<small>per pound</small></p></header>
<main>{cards}{info}</main>
<footer><span>Northside Bakery</span><span>149 N 8th St, Brooklyn</span><span>Mon–Fri 7–8 · Sat 9–5</span></footer></div></body></html>'''
open('bowls.html','w').write(html)
