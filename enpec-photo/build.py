"""Writes index.html and FOTO.md. All texts live here. A photo saved as img/NN.jpg (or .webp/.png) takes its place by itself. Specs are SAMPLE values."""
import html,os,re
H=os.path.dirname(os.path.abspath(__file__))
PH=[('+37368645545','+373 68 645 545'),('+37367895433','+373 67 895 433'),('+37378654398','+373 78 654 398')]
e=lambda t:re.sub(r'(\d) (?=(mm|cm|cc|V|Ah|min|Nm|rpm|kg|litres|degrees|\d{3})\b)','\\1&nbsp;',html.escape(t))
ICON='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M6.6 3h3l1.5 4.2-2 1.6a13 13 0 0 0 6.1 6.1l1.6-2 4.2 1.5v3a2.6 2.6 0 0 1-2.8 2.6A15.2 15.2 0 0 1 4 5.8 2.6 2.6 0 0 1 6.6 3z" fill="currentColor"/></svg>'
CALL=f'<a class="call" href="tel:{PH[0][0]}">{ICON}Call us</a>'
NUM=f'<a class="num" href="tel:{PH[0][0]}">{PH[0][1]}</a>'
LIST=[]
def find(n): return next((f'img/{n}.{x}' for x in('webp','jpg','jpeg','png') if os.path.exists(f'{H}/img/{n}.{x}')),None)
def photo(alt,need,cls='',lazy=True):
    """a picture, or its numbered place until the picture comes"""
    n=f'{len(LIST)+2:02d}'; LIST.append((n,need)); f=find(n)
    if f:
        t=find(n+'-tall'); i=f'<img src="{f}" alt="{html.escape(alt)}"{" loading=lazy" if lazy else ""}>'
        if t: i=f'<picture><source media="(max-width:899px)" srcset="{t}">{i}</picture>'
        return f'<div class="ph {cls}">{i}</div>'
    return f'<div class="ph empty {cls}" lang="ru"><p><b>Фото {int(n)}</b><span>{need}</span></p></div>'
T=[
 dict(id='driver',name='Screwdriver',ru='шуруповёрт',lead='Cordless impact driver. Drives long screws into solid timber.',
  views=[('Side','About 160 mm long without the bit. It fits between joists.'),('Front','Takes any 1/4 inch hex bit. You change it without a key.'),('Top','Look down the line of the screw.'),('Back','The battery slides off the back of the base.'),('Close','Press the trigger lightly to start. Press fully to drive.')],close='патрон и курок крупно',
  work='закручивает длинный саморез в брус, видны руки',use=['Decking and roof battens','Timber frames','Kitchen units','Fences and gates'],
  kit=[('2 batteries','18 V, 2.0 Ah. Use one while the other charges'),('Charger','Full battery in 30 min'),('8 bits','50 mm: PH, PZ and TX'),('Magnetic holder','Keeps the screw on the bit'),('Belt clip','Fits left or right')],
  sep=[('4.0 Ah battery','Twice the work per charge'),('Torx set','10 bits, TX10 to TX40'),('Nut drivers','8, 10 and 13 mm')],bat=('18 V','2.0 Ah','30 min'),
  spec=[('Torque','180 Nm'),('Speed','0 to 2 800 rpm'),('Impacts','0 to 3 600 per min'),('Bit holder','1/4 inch hex'),('Motor','Brushless'),('Length','160 mm'),('Weight with battery','1.4 kg')],ask='Not sure it fits your job? Tell us what you are building.'),
 dict(id='saw',name='Circular saw',ru='циркулярная пила',lead='Cuts boards, sheets and rafters up to 57 mm thick.',
  views=[('Side','165 mm blade. The lower guard closes by itself after the cut.'),('Front','Set the angle from 0 to 50 degrees.'),('Top','A long flat base keeps the cut straight.'),('Back','The battery sits behind the handle.'),('Close','24 teeth for fast cuts in timber.')],close='диск и шкала угла крупно',
  work='пилит доску на козлах, видны руки и опилки',use=['Rafters and joists','Plywood and OSB','Floor boards','Door trims'],
  kit=[('2 batteries','18 V, 4.0 Ah. Use one while the other charges'),('Charger','Full battery in 60 min'),('Blade, 24 teeth','On the saw. Fast cuts'),('Blade, 48 teeth','Clean edges'),('Side fence','For long straight strips'),('Dust adapter','Connects to a vacuum'),('Hex key','For changing the blade')],
  sep=[('5.0 Ah battery','A quarter more cuts per charge'),('Metal blade','40 teeth, for profiles and studs'),('Guide rail','For full sheets')],bat=('18 V','4.0 Ah','60 min'),
  spec=[('Blade','165 mm, 20 mm bore'),('Cut at 90°','57 mm'),('Cut at 45°','40 mm'),('Speed','5 000 rpm'),('Angle','0 to 50°'),('Motor','Brushless'),('Weight with battery','3.4 kg')],ask='Cutting something thicker? Call and tell us the size.'),
 dict(id='drill',name='Drill',ru='дрель',lead='Makes holes in wood, metal and brick. Drives screws as well.',
  views=[('Side','The grip sits under the motor, so the drill stays balanced.'),('Front','Keyless chuck. Takes bits from 1.5 to 13 mm.'),('Top','20 torque steps. Low for small screws, high for big ones.'),('Back','Push from behind when you drill brick.'),('Close','Turn the chuck by hand to lock the bit.')],close='патрон и кольцо с цифрами крупно',
  work='сверлит кирпичную стену, видны руки',use=['Anchors in brick','Holes in steel','Pilot holes in timber','Shelves, rails and brackets'],
  kit=[('2 batteries','18 V, 4.0 Ah. Use one while the other charges'),('Charger','Full battery in 60 min'),('Side handle','Second hand for big holes'),('Depth rod','Every hole the same depth'),('8 drill bits','4 for metal, 4 for brick')],
  sep=[('5.0 Ah battery','A quarter more holes per charge'),('Flat wood bits','16, 22 and 30 mm'),('Hole saw','68 mm, for sockets')],bat=('18 V','4.0 Ah','60 min'),
  spec=[('Torque','60 Nm'),('Speed','0 to 500 / 0 to 1 900 rpm'),('Impacts','28 500 per min'),('Chuck','1.5 to 13 mm'),('Largest hole','Wood 38, steel 13, brick 13 mm'),('Length','210 mm'),('Weight with battery','1.9 kg')],ask='Drilling concrete every day? Ask us about the rotary hammer.')]
MORE=[('Petrol chainsaw','бензопила',['45 cc','40 cm bar']),('Angle grinder','болгарка',['125 mm disc','9 000 rpm']),('Rotary hammer','перфоратор',['SDS-plus','24 mm in concrete']),('Jigsaw','лобзик',['135 mm in wood','Tilts to 45°']),('Impact wrench','гайковёрт',['400 Nm','1/2 inch square']),('Sander','шлифмашина',['125 mm pad','Dust bag']),('Construction vacuum','строительный пылесос',['Wet and dry','30 litres'])]
RU={'Side':'сбоку','Front':'спереди','Top':'сверху','Back':'сзади'}
rows=lambda k:''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a,b in k)
def tool(t):
    i,n=t['id'],e(t['name']); ru=t['ru'].capitalize()
    work=photo(f"{t['name']} at work",f"{ru} в работе: {t['work']}",'wide')
    got=[(a,c,photo(f"{t['name']}, {a.lower()} view",f"{ru}, "+(t["close"] if a=="Close" else RU[a]))) for a,c in t['views']]
    got=[g for g in got if 'empty' not in g[2]] or got   # a view without a picture waits off the page
    vs=''.join(f'<li id="{i}-{k}">{p}<p>{e(c)}</p></li>' for k,(a,c,p) in enumerate(got))
    tabs=''.join(f'<button type="button" data-k="{k}" aria-pressed="{str(k==0).lower()}">{a}</button>' for k,(a,_,_) in enumerate(got))
    case=photo(f"Open case with the {t['name'].lower()} and its kit",f"{ru}: открытый кейс сверху, все предметы комплекта на местах",'case')
    return f'''
<section class="tool" id="{i}" aria-labelledby="{i}-h">
  <div class="wrap head"><h2 id="{i}-h">{n}</h2><p>{e(t['lead'])}</p></div>
  {work}
  <div class="wrap">
    <div class="turn"><h3>{'From every side' if len(got)==5 else 'Take a closer look'}</h3><ul class="views" tabindex="0" aria-label="{n}: views">{vs}</ul><div class="tabs" role="group" aria-label="{n}: choose a view">{tabs}</div></div>
    <div class="kit">{case}<div><h3>In the case <i>Sample kit</i></h3><ul class="rows">{rows(t['kit'])}</ul><h3>Sold separately</h3><ul class="rows">{rows(t['sep'])}</ul></div></div>
    <div class="facts"><div><h3>Battery <i>Sample</i></h3><dl class="bat">{''.join(f'<div><dt>{a}</dt><dd>{e(b)}</dd></div>' for a,b in zip(('Voltage','Capacity','Full charge'),t['bat']))}</dl><h3>Good for</h3><ul class="use">{''.join(f'<li>{e(u)}</li>' for u in t['use'])}</ul></div>
      <div><h3>Specs <i>Sample</i></h3><table><tbody>{''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a,b in t['spec'])}</tbody></table></div></div>
    <div class="ask"><p>{e(t['ask'])}</p><div>{CALL}{NUM}</div></div>
  </div>
</section>'''
hw,ht,hs=find('01-wide'),find('01-tall') or find('01-wide'),find('01-short')
SHORT=f'<source media="(max-width:899px) and (min-aspect-ratio:1/2)" srcset="{hs}">' if hs else ''
HERO=f'<picture>{SHORT}<source media="(max-width:899px)" srcset="{ht}"><img src="{hw}" alt="Black Enpec cordless drill" fetchpriority="high"></picture><div class="gap"></div>' if hw else '<div class="slot" lang="ru"><b>Место для фото 1</b><span>Фото ляжет на весь экран. В рамке будет сама дрель.</span></div>'
SET=photo('Three Enpec tools on a workbench','Шуруповёрт, пила и дрель вместе на верстаке, широкий кадр','wide')
BODY=''.join(tool(t) for t in T)
CARDS=''.join(f'<li>{photo("Enpec "+n.lower(),ru.capitalize()+" целиком, светлый фон","sq")}<h3>{e(n)}</h3><p>{"<br>".join(map(e,s))}</p></li>' for n,ru,s in MORE)
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Enpec power tools</title>
<meta name="description" content="Enpec sells power tools for builders: screwdrivers, circular saws, drills and seven more. See what is in every case, then call us.">
<link rel="preload" href="fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="logo" href="#top" aria-label="Enpec, to the top">Enpec</a>
<nav aria-label="Tools"><a href="#driver">Screwdriver</a><a href="#saw">Circular saw</a><a href="#drill">Drill</a><a href="#more">All tools</a></nav>
{NUM}</header>
<main id="main">
<section class="hero" id="top">{HERO}
  <div class="in"><h1>Power tools for builders</h1><p>Drills, saws and screwdrivers. Batteries and charger are in the case.</p>{CALL}</div>
</section>
<section class="set" aria-labelledby="set-h"><div class="wrap head"><h2 id="set-h">Three tools for most jobs</h2><p>Drive, cut and drill. Each one comes in its own case, ready to work.</p></div>{SET}
  <ul class="wrap jump">{''.join(f'<li><a href="#{t["id"]}"><b>{e(t["name"])}</b><span>{e(t["lead"])}</span></a></li>' for t in T)}</ul></section>
{BODY}
<section class="more" id="more" aria-labelledby="more-h"><div class="wrap"><div class="head"><h2 id="more-h">Seven more tools</h2><p>Five of them run on the same 18&nbsp;V battery as the drill. <i>Sample specs</i></p></div><ul class="grid">{CARDS}</ul></div></section>
<section class="trust" aria-labelledby="trust-h"><div class="wrap"><div class="head"><h2 id="trust-h">Warranty, service, delivery</h2><p>Call us and ask about any of the three before you buy.</p></div>
  <dl><div><dt>Warranty</dt><dd>How long it lasts and what it covers.</dd><dd class="todo">Enpec adds the term here</dd></div><div><dt>Service</dt><dd>Where the tool is repaired and how long it takes.</dd><dd class="todo">Enpec adds the address here</dd></div><div><dt>Delivery</dt><dd>Which countries, how many days, what it costs.</dd><dd class="todo">Enpec adds countries here</dd></div></dl></div></section>
<section class="end" id="call" aria-labelledby="end-h"><div class="wrap"><h2 id="end-h">Want more? Call us</h2><p>Tell us what you are building. We will say which tool fits and what it costs.</p><ul>{''.join(f'<li><a href="tel:{a}">{ICON}{b}</a></li>' for a,b in PH)}</ul></div></section>
</main>
<footer class="wrap"><span class="logo">Enpec</span><p>Sample site. Photos, specs and kits are examples until Enpec confirms them.</p></footer>
<aside class="bar" aria-label="Call Enpec">{CALL}</aside>
<script src="site.js"></script>
</body>
</html>'''
open(f'{H}/index.html','w').write(page)
open(f'{H}/FOTO.md','w').write('# Какие фото нужны\n\nОдин и тот же чёрный инструмент на всех кадрах, светлый ровный фон, мягкая тень, без чужих логотипов. Ширина от 2000 px. Файл назвать номером: `02.jpg`.\n\n- **01-wide**: дрель целиком сбоку, широкий кадр, дрель справа, слева пусто\n- **01-tall**: та же дрель, высокий кадр для телефона, дрель сверху, снизу пусто\n'+''.join(f'- **{n}**: {t}{" (сейчас стоит образец)" if find(n) else ""}\n' for n,t in LIST))
print(sum(not find(n) for n,_ in LIST),'photos still missing')
