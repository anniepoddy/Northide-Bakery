# Builds bowls.html (plates menu). Render: node render.js
PRICE='10.95'
LEAF='<svg viewBox="0 0 24 24" width="13" height="13"><path d="M20 3C9 3 4 9 4 15c0 2 .6 3.6 1.4 4.8L4 21.5l1.2 1L6.6 21C8 21.7 9.5 22 11 22c7 0 10-7 9-19zM8 18c2-5 5-8 9-10-3 3-5 6-6.5 10z" fill="currentColor"/></svg>'
PLATES=[
 ('Polish Plate','Talerz polski','Sautéed kielbasa, pierogi and a stuffed cabbage roll with your choice of salad',('pick','★ Top pick')),
 ('Pierogi Sampler','Pierogi mieszane','Six assorted handmade pierogi with fried onions, sour cream and your choice of salad',None),
 ('Kielbasa & Pickle','Kiełbasa z ogórkiem','Sautéed kielbasa with onions, buttery mashed potatoes and house-made pickles',None),
 ('Cutlet Plate','Kotlet','Breaded chicken or fish cutlet, two scoops of mashed potatoes and your choice of salad',None),
 ('Protein Plate','Kurczak z ryżem','Seasoned chicken with rice, our daily roasted vegetable and a side salad',('leaf',LEAF+' Heart-healthy pick')),
 ('Build Your Own Plate','Talerz na wagę','Fill a plate with your favorites from the hot food bar. Offerings change daily.',None),
]
DESSERT=[
 ('Naleśniki','Crepes','Three crepes filled with sweet cheese or strawberry. Flavor rotates.'),
 ('Blueberry Pierogi','Pierogi z jagodami','Handmade blueberry pierogi topped with sweet cream'),
]
e=lambda s:s.replace('&','&amp;')
def note(n):
    if not n: return ''
    k,t=n; return f'<span class="note {k}">{t if k=="leaf" else e(t)}</span>'
items=''.join(f'<li><h2><span class="nm">{e(n)}{note(x)}</span></h2><p class="pl">{e(p)}</p><p class="d">{e(d)}</p></li>' for n,p,d,x in PLATES)
des=''.join(f'<div><h2>{e(n)}</h2><p class="pl">{e(p)}</p><p class="d">{e(d)}</p></div>' for n,p,d in DESSERT)
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Plates · Northside Bakery</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,400..700,50&family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="bowls.css"></head><body>
<div class="page"><div class="frame">
<header><img class="logo" src="logo-blue.png" alt="Northside Bakery"><h1>Plates</h1><p class="sub">Talerze</p>
<p class="pr"><b>${PRICE} per pound</b></p></header>
<ul>{items}</ul>
<section class="salads"><h3>Salad choices</h3><p>Beet · Carrot · Sauerkraut · Coleslaw · Spring salad</p></section>
<section class="dessert"><h3 class="sec"><span>Dessert</span><i>Deser</i></h3><div class="dg">{des}</div></section>
<footer>Northside Bakery &nbsp;·&nbsp; 149 N 8th St, Brooklyn &nbsp;·&nbsp; Mon–Fri 7–8 &nbsp;·&nbsp; Sat 9–5</footer>
</div></div></body></html>'''
open('bowls.html','w').write(html)
