# Monday hot bar menu: menus/hot-bar/monday.html
import html; E=html.escape
MAINS=[('Chicken cutlet','Kotlet z kury'),('Fish cutlet','Filet z ryby smażony'),('Roasted chicken legs','Udka pieczone'),
 ('Chinese-style chicken','Kurczak po chińsku'),('Chicken with broccoli','Kurczak z brokułami'),('Pork loin in gravy','Schab w sosie'),
 ("Hunter's stew",'Bigos · sauerkraut, cabbage & pork')]
SIDES=[('Mashed potatoes','Ziemniaki puree'),('Vegetable rice','Ryż z warzywami'),('Broccoli','Brokuły')]
SALADS=[('Beet salad','Buraczki'),('Carrot salad','Surówka z marchewki'),('Spring salad','Surówka wiosenna'),('Coleslaw','Surówka z kapusty'),('Sauerkraut salad','Kapusta kiszona')]
SOUPS=[('Pea soup','Grochówka'),('Pickle soup','Ogórkowa')]
def li(a,b): return f'<li><span class="n">{E(a)}</span><span class="pl">{E(b)}</span></li>'
def pli(a,b,p): return f'<li><div class="row"><span class="n">{E(a)}</span><span class="pr">{p}</span></div><span class="pl">{E(b)}</span></li>'
photos=''.join(f'<img src="{k}.jpg" alt="">' for k in ['cutlet-plate','chicken-broccoli','golabki','soup'])
body=f'''<div class="page"><div class="inner">
<header class="top"><img class="logo" src="../../images/logo/logo-red.png" alt="Northside Bakery"><div><p class="day">Monday</p><h1>Hot bar</h1><p class="sub">Obiady na poniedziałek · Polish home cooking</p></div><div class="perlb"><b>$10.50</b><span>per lb</span><em>mix &amp; match</em></div></header>
<div class="two">
<div>
<section><h2>Mains <small>Dania główne</small></h2><p class="note">Mix and match. We weigh it at the register.</p><ul>{''.join(li(*m) for m in MAINS)}</ul></section>
<section><h2>Stuffed cabbage <small>Every day</small></h2><p class="plh">Gołąbki</p><ul>
{li('Meat','In tomato sauce · Z mięsem')}
{li('Buckwheat & mushroom','In mushroom sauce · Z kaszą i grzybami')}
</ul></section>
<section><h2>Blintzes <small>Naleśniki · 4.25 each</small></h2><ul>{li('Strawberry or sweet cheese','Z truskawkami lub z serem na słodko')}</ul></section>
</div>
<div>
<section><h2>Soup of the day <small>Zupa dnia</small></h2><div class="soupprice"><span>Small <b>4.25</b></span><span>Large <b>7.95</b></span></div><ul>{''.join(li(*m) for m in SOUPS)}</ul></section>
<section><h2>Salads <small>Surówki</small></h2><p class="note">The same five, every day.</p><ul class="g2">{''.join(li(*x) for x in SALADS)}</ul></section>
<section><h2>Sides <small>Dodatki</small></h2><ul class="g2">{''.join(li(*x) for x in SIDES)}</ul></section>
<section><h2>Pierogi <small>1.95 each</small></h2><p class="note">Flavors rotate. Ask what's out today.</p><ul class="inl">
{li('Potato & cheese','Ruskie')}{li('Sauerkraut & mushroom','Z kapustą i grzybami')}{li('Meat','Z mięsem')}{li('Spinach','Ze szpinakiem')}
</ul></section>
</div></div>
</div><footer><span>Northside Bakery · 149 N 8th St, Brooklyn</span><span>While it lasts · Smacznego!</span></footer></div>'''
css=open('plates.css').read()+open('hotbar.css').read()
open('/home/user/Northide-Bakery/menus/hot-bar/monday.html','w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Monday hot bar · Northside Bakery</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,400..700,50;1,9..144,400..700,50&family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{body}</body></html>''')
