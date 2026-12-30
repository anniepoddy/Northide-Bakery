# Builds bowls.html. Render: node render.js
PRICE='10.95'
BOWLS=[
 ('Cutlet Bowl','Kotlet','Breaded chicken or fish cutlet, two scoops of mashed potatoes and your choice of salad'),
 ('Protein Bowl','Kurczak z ryżem','Seasoned chicken breast with rice, broccoli and roasted carrots'),
 ('Kielbasa & Pickle Bowl','Kiełbasa z ogórkiem','Sautéed kielbasa with onions, buttery mashed potatoes and house-made pickles'),
 ('Pierogi Sampler','Pierogi mieszane','Six assorted handmade pierogi with fried onions, sour cream and your choice of salad'),
 ('Polish Bowl','Talerz polski','Sautéed kielbasa, pierogi and a stuffed cabbage roll with your choice of salad'),
]
e=lambda s:s.replace('&','&amp;')
items=''.join(f'<li><h2>{e(n)}</h2><p class="pl">{e(p)}</p><p class="d">{e(d)}</p></li>' for n,p,d in BOWLS)
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Bowls · Northside Bakery</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,400..700,50&family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="bowls.css"></head><body>
<div class="page"><div class="frame">
<header><img class="logo" src="logo-blue.png" alt="Northside Bakery"><h1>Bowls</h1><p class="sub">Miski</p>
<p class="pr"><span>Packed fresh from our hot food bar</span><b>${PRICE} per pound</b></p></header>
<ul>{items}</ul>
<section class="salads"><h3>Salad choices</h3><p>Beet · Carrot · Sauerkraut · Coleslaw · Spring salad</p></section>
<footer>Northside Bakery &nbsp;·&nbsp; 149 N 8th St, Brooklyn &nbsp;·&nbsp; Mon–Fri 7–8 &nbsp;·&nbsp; Sat 9–5</footer>
</div></div></body></html>'''
open('bowls.html','w').write(html)
