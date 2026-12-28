# Builds ../cake-sign.html. Render with: node signpdf.js
CHEESE=[('Cracow','Krakowski'),('Vienna','Wiedeński'),('Creamy','Kremowy'),('Poppy seed','Z makiem'),('Cherry','Z wiśnią'),('Peach','Z brzoskwinią'),('Marble','Marmurkowy'),('Danish','Duński'),('Plain','Z pudrem'),('With jello','Z galaretką'),('Chilled','Na zimno'),('New York','Chocolate-covered')]
LAYER=[('Triple chocolate','Potrójny czekoladowy sen'),('Marcello','Marcello'),('Spartak','Spartak'),('Black & white','Metrowiec'),('Mountain','Karpatka'),('Tiramisu','Tiramisu'),('Mocha','Kawowe'),('3-Bit caramel','3-Bit'),('Poppy seed','Makowe przekładane'),('Royal','Królewskie'),('Honey','Miodowe'),('Honey layer','Grysikowe'),('Gingerbread','Piernikowe'),('Snickers','Snickers'),('Almond fantasy','Fantazja migdałowa'),('Carrot','Marchewkowe')]
from PIL import Image
AR={f:(lambda im:im.size[0]/im.size[1])(Image.open(f'../photos/{f}.png')) for f in ['marble-cheesecake','vienna-cheesecake','plain-cheesecake','spartak','triple-chocolate','metrowiec']}
D='../../images/doodles/'
BAND=[('whisk',-8),('egg',6),('babka',-4),('wheat',9),('rolling-pin',-6),('makowiec',5),('egg',-9),('board',4),('whisk',8),('seeds',0)]
band=''.join(f'<img src="{D}{n}.svg" alt="" style="transform:rotate({r}deg)">' for n,r in BAND)
TOP=[('wheat',-10),('rolling-pin',8),('whisk',-6)]
top=''.join(f'<img src="{D}{n}.svg" alt="" style="transform:rotate({r}deg)">' for n,r in TOP)
esc=lambda s:s.replace('&','&amp;')
rows=lambda L:''.join(f'<li><span class="n">{esc(a)}</span><span class="pl">{esc(b)}</span></li>' for a,b in L)
col=lambda imgs,h,pl,L:f'<section><div class="trio">{"".join(f'<img src="photos/{i}.png" alt="" style="flex:{AR[i]:.3f} 1 0">' for i in imgs)}</div><h2>{h} <small>{pl}</small></h2><ul class="inl">{rows(L)}</ul></section>'
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Cheesecakes &amp; layer cakes: whole, half or slice</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,400..700,50;1,9..144,400..700,50&family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="src/plates.css"><link rel="stylesheet" href="src/sign.css"></head><body>
<div class="page"><div class="inner">
<header class="top"><img class="logo" src="../../images/logo/logo-red.png" alt="Northside Bakery"><div><h1>Cakes</h1><p class="sub">Ciasta</p></div><div class="topdood">{top}</div></header>
<div class="buy"><ul><li><b>Whole</b><span>Całe</span></li><li class="dot">·</li><li><b>Half</b><span>Połowa</span></li><li class="dot">·</li><li><b>By the slice</b><span>Na kawałki</span></li></ul></div>
<div class="two">
{col(('marble-cheesecake','vienna-cheesecake','plain-cheesecake'),'Cheesecakes','Serniki',CHEESE)}
{col(('spartak','triple-chocolate','metrowiec'),'Layer cakes','Torty i ciasta',LAYER)}
</div>
<div class="dband">{band}</div>
</div><footer><span>Northside Bakery · 149 N 8th St, Brooklyn</span><span>Smacznego!</span></footer></div></body></html>'''
open('../cake-sign.html','w').write(html)
