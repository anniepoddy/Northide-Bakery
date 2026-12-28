# Hot bar: what stays the same and what changes

Use this when making the menu for each day.

## Every day (the same on every menu)

- Hot bar price: $10.50 per lb, mix and match
- Soup: medium 16 oz $4.50, large 32 oz $8.75
- Mains: Hunter's stew (Bigos: sauerkraut, cabbage & pork)
- Stuffed cabbage (Gołąbki), $5.50 per piece, two kinds (no "every day" label on the menu):
  - Meat & rice, in tomato sauce (z mięsem i ryżem)
  - Buckwheat & mushroom, in mushroom sauce (z kaszą i grzybami)
- Salads (the same five every day): beet (Buraczki), carrot (Surówka z marchewki),
  spring (Surówka wiosenna), coleslaw (Surówka z kapusty), sauerkraut (Kapusta kiszona)
- Pierogi, $1.95 each, flavors rotate: potato & cheese (Ruskie), sauerkraut & mushroom
  (Z kapustą i grzybami), meat (Z mięsem), spinach & cheese (Ze szpinakiem i serem), blueberry (Z jagodami)
- Blintzes (Naleśniki), $4.25 each: strawberry or sweet cheese

## Soups by day

| Day       | Soups                                                              |
|-----------|--------------------------------------------------------------------|
| Monday    | Pea (Grochówka) and pickle (Ogórkowa)                              |
| Tuesday   | Barley (Krupnik) and red beet (Barszcz czerwony)                   |
| Wednesday | Mushroom (Grzybowa) and sauerkraut (Kapuśniak)                     |
| Thursday  | Tomato (Pomidorowa) and vegetable (Jarzynowa)                      |
| Friday    | Sorrel (Szczawiowa) or chicken noodle (Rosół)                      |
| Saturday  | Dill soup with egg drop noodles (Koperkowa z lanymi kluskami)      |

Closed Sunday.

## Changes by day

The other mains and the sides come from that day's order sheet (Food from Bedford).
Use store prices on the menu, never the order sheet's cost column.
"marchewka" on the sheet is a roasted carrot side (Marchewka pieczona), separate from the carrot salad.
Deli items on the sheet (pâté, tuna salad, egg spread, twarożek) go on a separate deli menu, not the hot bar.

## Building

Add the day's mains, sides and deli items to DAYS in `src/build_hotbar.py`, then:

    cd menus/hot-bar/src && python3 -I build_hotbar.py && node hotbarpdf.js tuesday

That writes `<day>.html`, `<day>-hot-bar.pdf` and `<day>.png` in menus/hot-bar.
