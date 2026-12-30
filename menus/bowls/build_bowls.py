# Builds bowls.html. Render: node render.js
BOWLS=[
 ('Protein Bowl','Miska proteinowa','High protein',['Seasoned chicken breast','rice','broccoli','roasted carrots']),
 ('Cutlet Bowl','Kotlet z kury','Polish classic',['Breaded chicken cutlet','mashed potatoes','cucumber salad']),
 ('Kielbasa Bowl','Kiełbasa z bigosem',"Hunter's favorite",['Kielbasa with onions',"hunter's stew (bigos)",'mashed potatoes']),
 ('Pierogi Bowl','Pierogi','Fan favorite',['6 pierogi','fried onions','sour cream','beet salad']),
 ('Garden Bowl','Miska jarska','Vegetarian',['Buckwheat & mushroom cabbage roll','spinach & cheese pierogi','carrot salad','coleslaw']),
]
esc=lambda s:s.replace('&','&amp;')
rows=''.join(f'''<li><span class="num">{i}</span><div class="txt"><div class="nm"><h2>{esc(n)}</h2><span class="tag">{esc(t)}</span></div><p class="pl">{esc(p)}</p><p class="inc">{" · ".join(esc(x) for x in inc)}</p></div></li>''' for i,(n,p,t,inc) in enumerate(BOWLS,1))
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Bowls · Northside Bakery</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,400..700,50;1,9..144,400..700,50&family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="bowls.css"></head><body>
<div class="page"><div class="inner">
<header><img class="logo" src="logo-blue.png" alt="Northside Bakery"><div><h1>Bowls</h1><p class="sub">Miski · ready to grab and go</p></div><div class="price"><b>$10.50</b><span>per lb</span></div></header>
<ul class="bowls">{rows}</ul>
</div><footer><span>Northside Bakery · 149 N 8th St, Brooklyn</span><span>Smacznego!</span></footer></div></body></html>'''
open('bowls.html','w').write(html)
