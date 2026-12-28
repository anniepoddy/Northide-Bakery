# Builds ../cake-sign.html. Render with: node signpdf.js
CHEESE=[('Cracow','Krakowski'),('Vienna','Wiedeński'),('Creamy','Kremowy'),('Poppy seed','Z makiem'),('Cherry','Z wiśnią'),('Peach','Z brzoskwinią'),('Marble','Marmurkowy'),('Danish','Duński'),('Plain','Z pudrem'),('With jello','Z galaretką'),('Chilled','Na zimno'),('New York','Chocolate-covered')]
LAYER=[('Triple chocolate','Potrójny czekoladowy sen'),('Marcello',''),('Spartak',''),('Black & white','Metrowiec'),('Mountain','Karpatka'),('Tiramisu',''),('Mocha','Kawowe'),('3-Bit caramel','3-Bit'),('Poppy seed','Makowe przekładane'),('Royal','Królewskie'),('Honey','Miodowe'),('Honey layer','Grysikowe'),('Gingerbread','Piernikowe'),('Snickers',''),('Almond fantasy','Fantazja migdałowa'),('Carrot','Marchewkowe')]
esc=lambda s:s.replace('&','&amp;')
rows=lambda L:''.join(f'<li><span class="n">{esc(a)}</span><span class="pl">{esc(b)}</span></li>' for a,b in L)
col=lambda imgs,h,pl,L:f'<section class="card"><div class="trio"><img class="l" src="photos/{imgs[0]}" alt=""><img class="r" src="photos/{imgs[2]}" alt=""><img class="c" src="photos/{imgs[1]}" alt=""></div><h2>{h}</h2><p class="sec-pl">{pl}</p><ul class="inl">{rows(L)}</ul></section>'
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Cheesecakes &amp; layer cakes: whole, half or slice</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,400..700,50;1,9..144,400..700,50&family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="src/plates.css"><link rel="stylesheet" href="src/sign.css"></head><body>
<div class="page"><div class="inner">
<img class="logo-c" src="../../images/logo/logo-red.png" alt="Northside Bakery">
<div class="band"><p class="eyebrow">Cut fresh to order</p><div class="opts"><div><b>Whole</b><span>Cały</span></div><i></i><div><b>Half</b><span>Połówka</span></div><i></i><div><b>Slice</b><span>Kawałek</span></div></div></div>
<div class="two">
{col(('cherry-cheesecake.webp','vienna-cheesecake.webp','peach-cheesecake.webp'),'Cheesecakes','Serniki',CHEESE)}
{col(('triple-chocolate.webp','honey-layer.webp','tiramisu.webp'),'Layer cakes','Torty i ciasta',LAYER)}
</div>
</div><footer><span>Northside Bakery · 149 N 8th St, Brooklyn</span><span>Smacznego!</span></footer></div></body></html>'''
open('../cake-sign.html','w').write(html)
