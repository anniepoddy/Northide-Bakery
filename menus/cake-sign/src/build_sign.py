# Builds ../cake-sign.html. Render with: node signpdf.js
CHEESE=[('Cracow cheesecake','Sernik krakowski'),('Vienna cheesecake','Sernik wiedeński'),('Creamy cheesecake','Sernik kremowy'),('Poppy seed cheesecake','Sernik z makiem'),('Cherry cheesecake','Sernik z wiśnią'),('Peach cheesecake','Sernik z brzoskwinią'),('Marble cheesecake','Sernik marmurkowy'),('Danish cheesecake','Sernik duński'),('Plain cheesecake','Sernik z pudrem'),('Cheesecake with jello','Sernik z galaretką'),('Chilled cheesecake','Sernik na zimno'),('New York cheesecake','Chocolate-covered')]
LAYER=[('Triple chocolate cake','Potrójny czekoladowy sen'),('Marcello cake','Ciasto Marcello'),('Spartak layer cake','Spartak'),('Black & white cake','Metrowiec'),('Mountain cake','Karpatka'),('Tiramisu','Tiramisu'),('Mocha cake','Ciasto kawowe'),('3-Bit caramel cake','Ciasto 3-Bit'),('Poppy seed layer cake','Makowe przekładane'),('Royal layer cake','Ciasto królewskie'),('Honey cake','Ciasto miodowe'),('Honey layer cake','Ciasto grysikowe'),('Gingerbread layer cake','Ciasto piernikowe'),('Snickers cake','Ciasto Snickers'),('Almond fantasy','Fantazja migdałowa'),('Carrot cake','Ciasto marchewkowe')]
esc=lambda s:s.replace('&','&amp;')
rows=lambda L:''.join(f'<li><span class="n">{esc(a)}</span><span class="pl">{esc(b)}</span></li>' for a,b in L)
# icons: a square sheet cake, top view
def icon(kind):
    full='<rect x="4" y="4" width="72" height="72" rx="4" fill="#F3E6CF"/>'
    if kind=='whole': body=full
    elif kind=='half': body='<rect x="4" y="4" width="72" height="72" rx="4" fill="none" stroke="#F3E6CF" stroke-width="2" stroke-dasharray="5 5" opacity=".6"/><rect x="4" y="4" width="36" height="72" rx="4" fill="#F3E6CF"/>'
    else: body='<rect x="4" y="4" width="72" height="72" rx="4" fill="none" stroke="#F3E6CF" stroke-width="2" stroke-dasharray="5 5" opacity=".6"/><rect x="4" y="4" width="24" height="36" rx="3" fill="#F3E6CF"/>'
    return f'<svg viewBox="0 0 80 80" width="78" height="78">{body}</svg>'
OPTS=[('whole','Whole','Cały','For the holiday table'),('half','Half','Połówka','For a smaller crowd'),('slice','Slice','Kawałek','Just for you')]
opts=''.join(f'<div class="opt">{icon(k)}<h3>{e}</h3><p class="pl">{p}</p><p class="d">{d}</p></div>' for k,e,p,d in OPTS)
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Cheesecake &amp; layer cake: whole, half or slice</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,400..700,50;1,9..144,400..700,50&family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="src/plates.css"><link rel="stylesheet" href="src/sign.css"></head><body>
<div class="page"><div class="inner">
<header class="top"><img class="logo" src="../../images/logo/logo-red.png" alt="Northside Bakery"><div><h1>Cheesecake &amp; layer cake</h1><p class="sub">Serniki i torty · Polish home baking</p></div></header>
<div class="hero"><p class="kick">Buy it your way</p><div class="opts">{opts}</div><p class="ask">Ask at the counter. We cut it fresh and wrap it for you.</p></div>
<div class="two">
<section><h2>Cheesecakes <small>Serniki</small></h2><ul class="inl">{rows(CHEESE)}</ul><p class="foot">Selection changes daily.<br>Ask what’s in the case today.</p></section>
<section><h2>Layer cakes <small>Torty i ciasta</small></h2><ul class="inl">{rows(LAYER)}</ul></section>
</div>
</div><footer><span>Northside Bakery · 149 N 8th St, Brooklyn</span><span>Smacznego!</span></footer></div></body></html>'''
open('../cake-sign.html','w').write(html)
