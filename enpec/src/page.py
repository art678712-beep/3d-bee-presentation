"""Writes ../index.html. All texts and numbers live here. Specs are SAMPLE values: replace with Enpec data sheets."""
import html, os
PHONES=[('+37368645545','+373 68 645 545'),('+37367895433','+373 67 895 433'),('+37378654398','+373 78 654 398')]
ICON='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M6.6 3h3l1.5 4.2-2 1.6a13 13 0 0 0 6.1 6.1l1.6-2 4.2 1.5v3a2.6 2.6 0 0 1-2.8 2.6A15.2 15.2 0 0 1 4 5.8 2.6 2.6 0 0 1 6.6 3z" fill="currentColor"/></svg>'
call=lambda cls='':f'<a class="call {cls}" href="tel:{PHONES[0][0]}">{ICON}<span>Call us</span></a>'
T=[
 dict(id='driver',name='Screwdriver',full='Impact screwdriver, 18 V',lead='Drives long screws into solid timber. The bit stays in the screw.',
  st=[('Front','Pull the collar, swap the bit, let go. No key needed.'),('Side','About 160 mm long without the bit. It fits between joists.'),('Top','Narrow body. You see the screw, not the tool.'),('Back','Rubber on the back and grip. Lay it down and it stays put.'),('In the case','The case is cut to shape. If something is missing, you see blue.')],
  zoom=[('chuck','Quick bit holder','Takes any 1/4 inch hex bit.'),('light','Work light','Shines on the screw when you pull the trigger.'),('grip','Speed trigger','Press lightly to start the screw. Press fully to drive it.')],
  use=['Decking and roof battens','Timber frames','Kitchen units','Drywall on metal studs'],
  kit=[('battery2','2 batteries','18 V, 2.0 Ah. One works, one charges'),('charger','Charger','Full battery in 30 min'),('pbits','8 bits','50 mm: PH, PZ and TX'),('holder','Magnetic holder','Keeps the screw on the bit'),('clip','Belt clip','Fits left or right')],
  sep=[('battery4','4.0 Ah battery','Twice the work per charge'),('torx','Torx set','10 bits, TX10 to TX40'),('nuts','Nut drivers','8, 10 and 13 mm')],
  bat=('18 V','2.0 Ah','30 min'),
  spec=[('Torque','180 Nm'),('Speed','0 to 2 800 rpm'),('Impacts','0 to 3 600 per min'),('Bit holder','1/4 inch hex'),('Motor','Brushless'),('Length','160 mm'),('Weight with battery','1.4 kg')],ask='Not sure it fits your job? Tell us the screw and the wood.'),
 dict(id='saw',name='Circular saw',full='Circular saw, 18 V, 165 mm',lead='Cuts boards, sheets and rafters up to 57 mm thick.',
  st=[('Front','The angle scale faces you. Set it from 0 to 50 degrees.'),('Side','165 mm blade. The lower guard closes by itself after the cut.'),('Top','A long flat base keeps the cut straight.'),('Back','The battery sits behind the handle, away from the dust.'),('In the case','A second blade is in the case, so you can start with clean cuts too.')],
  zoom=[('blade','Blade and guard','24 teeth for fast cuts in timber.'),('bevel','Angle scale','Turn the knob, set the angle, lock it.'),('grip','Rubber handle','A lock button stops the saw from starting by accident.')],
  use=['Rafters and beams','Plywood and OSB','Floor boards','Door trims'],
  kit=[('battery4','2 batteries','18 V, 4.0 Ah. One works, one charges'),('charger','Charger','Full battery in 60 min'),('blade24','Blade, 24 teeth','On the saw. Fast cuts'),('blade48','Blade, 48 teeth','Clean edges'),('fence','Side fence','For long straight strips'),('nozzle','Dust adapter','Connects to a vacuum'),('hexkey','Hex key','For changing the blade')],
  sep=[('battery5','5.0 Ah battery','A quarter more cuts per charge'),('bladem','Metal blade','40 teeth, for profiles and studs'),('rail','Guide rail','For full sheets')],
  bat=('18 V','4.0 Ah','60 min'),
  spec=[('Blade','165 mm, 20 mm bore'),('Cut at 90°','57 mm'),('Cut at 45°','40 mm'),('Speed','5 000 rpm'),('Angle','0 to 50°'),('Motor','Brushless'),('Weight with battery','3.4 kg')],ask='Cutting something thicker? Call and tell us the size.'),
 dict(id='drill',name='Drill',full='Hammer drill, 18 V',lead='Makes holes in wood, metal and brick. Drives screws as well.',
  st=[('Front','Keyless chuck. Takes bits from 1.5 to 13 mm.'),('Side','The grip sits under the motor, so the tool does not pull forward.'),('Top','20 torque steps. The number you set is on top.'),('Back','Closed rubber back. Put your weight behind it in brick.'),('In the case','Bits for metal and brick are already inside.')],
  zoom=[('chuck','Chuck and torque ring','Turn by hand. Low number for small screws, high for big ones.'),('battery','Charge lights','Four lights show how much is left.'),('grip','Speed trigger','Start the hole slowly, then press fully.')],
  use=['Anchors in brick','Holes in steel','Pilot holes in timber','Shelves, rails and brackets'],
  kit=[('battery4','2 batteries','18 V, 4.0 Ah. One works, one charges'),('charger','Charger','Full battery in 60 min'),('side','Side handle','Second hand for big holes'),('rod','Depth rod','Every hole the same depth'),('bits','8 drill bits','4 for metal, 4 for brick')],
  sep=[('battery5','5.0 Ah battery','A quarter more holes per charge'),('spade','Flat wood bits','16, 22 and 30 mm'),('holesaw','Hole saw','68 mm, for sockets')],
  bat=('18 V','4.0 Ah','60 min'),
  spec=[('Torque','60 Nm'),('Speed','0 to 500 / 0 to 1 900 rpm'),('Impacts','28 500 per min'),('Chuck','1.5 to 13 mm'),('Largest hole','Wood 38, steel 13, brick 13 mm'),('Length','210 mm'),('Weight with battery','1.9 kg')],ask='Drilling concrete every day? Ask us about the rotary hammer.'),
]
MORE=[('chainsaw','Petrol chainsaw',['45 cc','40 cm bar'],'w'),('grinder','Angle grinder',['125 mm disc','9 000 rpm'],''),('hammer','Rotary hammer',['SDS-plus','24 mm in concrete'],''),
 ('jigsaw','Jigsaw',['135 mm in wood','Tilts to 45°'],''),('wrench','Impact wrench',['400 Nm','1/2 inch square'],''),('sander','Sander',['125 mm pad','Dust bag'],''),('vacuum','Construction vacuum',['Wet and dry','30 litres'],'')]
import re
def e(t): return re.sub(r'(\d) (?=(mm|cm|cc|V|Ah|min|Nm|rpm|kg|litres|degrees|\d{3})\b)','\\1&nbsp;',html.escape(t))
def item(i,n,d): return f'<li><img src="img/item-{i}.webp" width="420" height="420" alt="" loading="lazy"><b>{e(n)}</b><span>{e(d)}</span></li>'
def tool(t,k):
    n=e(t['name']); steps=''.join(f'<p data-i="{i+1}">{e(x)}</p>' for i,(_,x) in enumerate(t['st']))
    tabs=''.join(f'<button type="button" data-i="{i+1}">{e(x)}</button>' for i,(x,_) in enumerate(t['st']))
    return f'''
<section class="tool{' flip' if k%2 else ''}" id="{t['id']}" aria-labelledby="{t['id']}-h">
  <div class="track" data-tool="{t['id']}"><div class="scene">
    <div class="view"><img src="img/{t['id']}/00.webp" width="860" height="860" alt="{e(t['full'])}, three-quarter view"{' loading="lazy"' if k else ''}><canvas width="860" height="860" aria-hidden="true"></canvas></div>
    <div class="say"><h2 id="{t['id']}-h">{n}</h2><div class="cap" aria-live="polite"><p data-i="0" class="on">{e(t['lead'])}</p>{steps}</div>
      <div class="tabs" role="group" aria-label="{n}: choose a view">{tabs}</div></div>
  </div></div>
  <div class="wrap">
    <ul class="zoom" tabindex="0" aria-label="{n}: details">{''.join(f'<li><img src="img/close-{t["id"]}-{a}.webp" width="900" height="675" alt="{e(b)}" loading="lazy"><b>{e(b)}</b><span>{e(c)}</span></li>' for a,b,c in t['zoom'])}</ul>
    <div class="box"><div class="head"><h3>In the case with the {n.lower()}</h3><p>Open it and start working. <i>Sample kit</i></p></div><ul class="items">{''.join(item(*i) for i in t['kit'])}</ul></div>
    <div class="box sep"><div class="head"><h3>Sold separately</h3><p>Add only what your job needs.</p></div><ul class="items">{''.join(item(*i) for i in t['sep'])}</ul></div>
    <div class="facts">
      <div class="use"><h3>Good for</h3><ul>{''.join(f'<li>{e(u)}</li>' for u in t['use'])}</ul>
        <h3>Battery <i>Sample</i></h3><dl class="bat"><div><dt>Voltage</dt><dd>{e(t['bat'][0])}</dd></div><div><dt>Capacity</dt><dd>{e(t['bat'][1])}</dd></div><div><dt>Full charge</dt><dd>{e(t['bat'][2])}</dd></div></dl></div>
      <div class="spec"><h3>Specs <i>Sample</i></h3><table><tbody>{''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a,b in t['spec'])}</tbody></table></div>
    </div>
    <div class="ask"><p>{e(t['ask'])}</p><div>{call()}<a class="num" href="tel:{PHONES[0][0]}">{PHONES[0][1]}</a></div></div>
  </div>
</section>'''
nums=lambda c:f'<ul class="{c}">'+''.join(f'<li><a href="tel:{a}">{b}</a></li>' for a,b in PHONES)+'</ul>'
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Enpec power tools</title>
<meta name="claude:search" content="Website of Enpec, a seller of power tools for small building crews in Europe. Scroll to turn a screwdriver, a circular saw and a drill and see what is in each case, then compare seven more tools and call. Light workshop look with one blue accent.">
<meta name="description" content="Enpec sells power tools for builders: screwdrivers, circular saws, drills and seven more. See every side and every item in the case, then call us.">
<link rel="preload" href="fonts/sofia.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="img/icon.png">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="logo" href="#top" aria-label="Enpec, to the top">Enpec</a>
<nav aria-label="Tools"><a href="#driver">Screwdriver</a><a href="#saw">Circular saw</a><a href="#drill">Drill</a><a href="#more">All tools</a></nav>
<a class="num" href="tel:{PHONES[0][0]}">{PHONES[0][1]}</a></header>
<main id="main">
<section class="hero" id="top">
  <picture><source media="(max-aspect-ratio: 9/10)" srcset="img/hero-p.webp" width="1080" height="2000"><img src="img/hero-w.webp" width="1920" height="1080" alt="Blue Enpec cordless drill standing on a plywood bench in morning light" fetchpriority="high"></picture>
  <div class="in"><h1>Power tools for builders</h1><p>Batteries, charger and bits come in the case. You open it and work.</p><div class="go">{call()}{nums('row')}</div></div>
</section>
{''.join(tool(t,k) for k,t in enumerate(T))}
<section class="more wrap" id="more" aria-labelledby="more-h">
  <div class="head"><h2 id="more-h">Seven more tools</h2><p>Five of them run on the same 18&nbsp;V battery as the drill. <i>Sample specs</i></p></div>
  <ul class="grid">{''.join(f'<li class="{w}"><img src="img/card-{i}.webp" width="700" height="700" alt="Enpec {n.lower()}" loading="lazy"><h3>{e(n)}</h3><p>{"<br>".join(e(x) for x in s)}</p></li>' for i,n,s,w in MORE)}</ul>
</section>
<section class="trust" aria-labelledby="trust-h"><div class="wrap">
  <h2 id="trust-h">Ask before you pay</h2>
  <p class="sub">You have seen every side and every item in the case. These three answers you get on the phone.</p>
  <dl>
    <div><dt>Warranty</dt><dd>How long it lasts and what it covers.</dd><dd class="slot">Enpec adds the term here</dd></div>
    <div><dt>Service</dt><dd>Where the tool is repaired and how long it takes.</dd><dd class="slot">Enpec adds the address here</dd></div>
    <div><dt>Delivery</dt><dd>Which countries, how many days, what it costs.</dd><dd class="slot">Enpec adds countries and prices here</dd></div>
  </dl></div>
</section>
<section class="end" id="call" aria-labelledby="end-h"><div class="wrap"><h2 id="end-h">Want more? Call us</h2><p>Say what you build. We will tell you which tool fits and what it costs.</p>{nums('big')}</div></section>
</main>
<footer class="wrap"><span class="logo">Enpec</span><p>Sample site. The tools are 3D pictures and the specs are examples until Enpec confirms them.</p></footer>
<aside class="bar" aria-label="Call Enpec">{call()}</aside>
<script src="js/site.js"></script>
</body>
</html>'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../index.html'),'w').write(page)
