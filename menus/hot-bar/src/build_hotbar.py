# Hot bar menus, one page per day: python3 -I build_hotbar.py  ->  menus/hot-bar/<day>.html
# Only MAINS, SIDES and DELI change by day (from that day's order sheet). See ../schedule.md.
import html, os; E=html.escape
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(HERE)
BIGOS=("Hunter's stew",'Bigos · sauerkraut, cabbage & pork')
SALADS=[('Beet salad','Buraczki'),('Carrot salad','Surówka z marchewki'),('Spring salad','Surówka wiosenna'),('Coleslaw','Surówka z kapusty'),('Sauerkraut salad','Kapusta kiszona')]
SOUPS={'monday':[('Pea soup','Grochówka'),('Pickle soup','Ogórkowa')],
 'tuesday':[('Barley soup','Krupnik'),('Red beet soup','Barszcz czerwony')],
 'wednesday':[('Mushroom soup','Grzybowa'),('Sauerkraut soup','Kapuśniak')],
 'thursday':[('Tomato soup','Pomidorowa'),('Vegetable soup','Jarzynowa')],
 'friday':[('Sorrel soup','Szczawiowa'),('Chicken noodle soup','Rosół')],
 'saturday':[('Dill soup with egg drop noodles','Koperkowa z lanymi kluskami')]}
PL={'monday':'poniedziałek','tuesday':'wtorek','wednesday':'środę','thursday':'czwartek','friday':'piątek','saturday':'sobotę'}
DAYS={
 'monday':dict(
  mains=[('Chicken cutlet','Kotlet z kury'),('Fish cutlet','Filet z ryby smażony'),('Roasted chicken legs','Udka pieczone'),
   ('Chinese-style chicken','Kurczak po chińsku'),('Creamy chicken with broccoli','Kurczak z brokułami w sosie śmietanowym'),('Pork loin in gravy','Schab w sosie')],
  sides=[('Mashed potatoes','Ziemniaki puree'),('Vegetable rice','Ryż z warzywami'),('Broccoli','Brokuły')], deli=[]),
 'tuesday':dict(compact=True,
  mains=[('Slow-cooked pork','Karkówka'),('Pork patty','Kotlet mielony'),('Chicken breast with spinach','Pierś ze szpinakiem'),
   ('Chicken cutlet','Kotlet z kury'),('Roasted chicken legs','Udka pieczone'),('Fish cutlet','Filet z ryby smażony')],
  sides=[('Potato dumplings','Kopytka'),('Mashed potatoes','Ziemniaki puree'),('Red potatoes','Ziemniaki czerwone'),('Roasted carrots','Marchewka pieczona'),('Broccoli','Brokuły')],
  deli=[]),
 'monday-dec-28':dict(base='monday',date='December 28',compact=True,blintz_right=True,
  golabki=[('Meat & rice','In tomato sauce · Z mięsem i ryżem')],
  pierogi_skip=['Spinach & cheese'],
  mains=[('Chicken cutlet','Kotlet z kury'),('Fish cutlet','Filet z ryby smażony'),('Roasted chicken legs','Udka pieczone'),
   ('Chicken with vegetables','Kurczak z warzywami'),('Creamy chicken with broccoli','Kurczak z brokułami w sosie śmietanowym'),('Pork loin in gravy','Schab w sosie'),('Beef stew','Gulasz wołowy'),
   ('Meatballs in tomato sauce','Pulpety w sosie pomidorowym'),('Kielbasa','Kiełbasa')],
  sides=[('Mashed potatoes','Ziemniaki puree'),('Vegetable rice','Ryż z warzywami'),('Broccoli','Brokuły')], deli=[]),
 'wednesday-dec-30':dict(base='wednesday',date='December 30',compact=True,tight=True,
  golabki=[('Meat & rice','In tomato sauce · Z mięsem i ryżem')],
  mains=[('Chicken cutlet','Kotlet z kury'),('Fish cutlet','Filet z ryby smażony'),('Polish meat patty','Kotlet mielony'),
   ('Chicken roll in spinach sauce','Roladka z kurczaka w sosie szpinakowym'),('Creamy chicken pasta with vegetables','Makaron z kurczakiem i warzywami'),('Chicken breast','Pierś z kurczaka'),('Beef stew','Gulasz wołowy'),
   ('Kielbasa with onions','Kiełbasa z cebulą'),('Kielbasa stew with vegetables','Gulasz z kiełbasą i warzywami')],
  extras=[('Meat pastries','Paszteciki z mięsem'),('Croquettes','Krokiety')],
  sides=[('Mashed potatoes','Ziemniaki puree'),('Rice','Ryż'),('Broccoli','Brokuły')], deli=[]),
}
BLZ=None
PIEROGI=[('Potato & cheese','Ruskie'),('Sauerkraut & mushroom','Z kapustą i grzybami'),('Meat','Z mięsem'),('Spinach & cheese','Ze szpinakiem i serem'),('Blueberry','Z jagodami')]
GOLABKI=[('Meat & rice','In tomato sauce · Z mięsem i ryżem'),('Buckwheat & mushroom','In mushroom sauce · Z kaszą i grzybami')]
def li(a,b): return f'<li><span class="n">{E(a)}</span><span class="pl">{E(b)}</span></li>'
def build(key,d):
    day=d.get('base',key); date=d.get('date','')
    deli=('<p class="deli"><b>From the deli, by the pound:</b> '+' · '.join(f'{E(a)} <i>{E(b)}</i>' for a,b in d['deli'])+'</p>') if d['deli'] else ''
    global BLZ
    BLZ=f"""<section><h2>Blintzes <small>Naleśniki · 4.25 each</small></h2><ul>{li('Strawberry or sweet cheese','Z truskawkami lub z serem na słodko')}</ul></section>"""
    body=f'''<div class="page{' compact' if d.get('compact') else ''}{' tight' if d.get('tight') else ''}"><div class="inner">
<header class="top"><img class="logo" src="../../images/logo/logo-red.png" alt="Northside Bakery"><div><p class="day">{day.title()}{(" · "+date) if date else ""}</p><h1>Hot bar</h1><p class="sub">Obiady na {PL[day]} · Polish home cooking</p></div><div class="perlb"><b>$10.95</b><span>per lb</span><em>build a plate</em></div></header>
<div class="two">
<div>
<section><h2>Mains <small>Dania główne</small></h2><p class="note">Build a plate by the pound. Pierogi, pastries, gołąbki and blintzes are sold by the piece.</p><ul>{''.join(li(*m) for m in d['mains']+[BIGOS])}</ul></section>
<section><h2>Stuffed cabbage <small>5.50 each</small></h2><p class="plh">Gołąbki</p><ul>
{''.join(li(*x) for x in d.get('golabki',GOLABKI))}
</ul></section>
{'' if d.get('blintz_right') else BLZ}
</div>
<div>
<section><h2>Soup of the day <small>Zupa dnia</small></h2><div class="soupprice"><span>Medium 16 oz <b>4.50</b></span><span>Large 32 oz <b>8.75</b></span></div><ul class="g2">{''.join(li(*m) for m in SOUPS[day])}</ul></section>
<section><h2>Salads <small>Surówki</small></h2><ul class="g2">{''.join(li(*x) for x in d.get('salads',SALADS))}</ul></section>
<section><h2>Sides <small>Dodatki</small></h2><ul class="g2">{''.join(li(*x) for x in d['sides'])}</ul>{deli}</section>
<section><h2>Pierogi <small>1.95 each</small></h2><ul class="inl">
{''.join(li(*x) for x in PIEROGI if x[0] not in d.get('pierogi_skip',[]))}
</ul></section>
{(f'<section><h2>Savory pastries <small>by the piece</small></h2><ul class="inl">'+''.join(li(*x) for x in d['extras'])+'</ul></section>') if d.get('extras') else ''}
{BLZ if d.get('blintz_right') else ''}
</div></div>
</div><footer><span>Northside Bakery · 149 N 8th St, Brooklyn</span><span>While it lasts · Smacznego!</span></footer></div>'''
    css=open(os.path.join(HERE,'plates.css')).read()+open(os.path.join(HERE,'hotbar.css')).read()
    open(os.path.join(OUT,key+'.html'),'w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{day.title()} hot bar · Northside Bakery</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,400..700,50;1,9..144,400..700,50&family=EB+Garamond:ital,wght@0,400..800;1,400..800&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{body}</body></html>''')
for day,d in DAYS.items(): build(day,d)
