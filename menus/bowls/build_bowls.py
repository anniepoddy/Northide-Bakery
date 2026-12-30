# Builds bowls.html. Render: node render.js
BOWLS=[
 ('Chicken Cutlet Bowl','Kotlet z kury','Best seller',['Breaded chicken cutlet','two scoops of mashed potatoes','your choice of salad']),
 ('Protein Bowl','Miska proteinowa','New',['Seasoned chicken breast','rice','broccoli','roasted carrots']),
 ('Kielbasa & Pickle Bowl','Kiełbasa z ogórkiem','Polish classic',['Sautéed kielbasa','buttery mashed potatoes','house-made pickles']),
 ('Pierogi Bowl','Pierogi','Best seller',['6 cheese & potato pierogi','fried onions','sour cream','your choice of salad']),
 ('Polish Bowl','Talerz polski','A taste of everything',['Sautéed kielbasa','cheese & potato pierogi','stuffed cabbage','your choice of salad']),
]
esc=lambda s:s.replace('&','&amp;')
rows=''.join(f'''<li><span class="num">{i}</span><div class="txt"><div class="nm"><h2>{esc(n)}</h2><span class="tag">{esc(t)}</span></div><p class="pl">{esc(p)}</p><p class="inc">{" · ".join(esc(x) for x in inc)}</p></div></li>''' for i,(n,p,t,inc) in enumerate(BOWLS,1))
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Bowls · Northside Bakery</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,400..700,50;1,9..144,400..700,50&family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="bowls.css"></head><body>
<div class="page"><div class="inner">
<header><img class="logo" src="logo-blue.png" alt="Northside Bakery"><div><h1>Bowls</h1><p class="sub">Miski · ready to grab and go</p></div><div class="price"><b>$10.50</b><span>per lb</span></div></header>
<ul class="bowls">{rows}</ul>\n<p class="salads"><b>Salad choices</b> Beet · Carrot · Sauerkraut · Coleslaw · Spring</p>
</div><footer><span>Northside Bakery · 149 N 8th St, Brooklyn</span><span>Smacznego!</span></footer></div></body></html>'''
open('bowls.html','w').write(html)
