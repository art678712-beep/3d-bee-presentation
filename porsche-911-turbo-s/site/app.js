(()=>{
const {cl,mix,ss,SMALL,DIR}=U, $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)], CALM=matchMedia('(prefers-reduced-motion:reduce)').matches;
const Q=new URLSearchParams(location.search), LS={get(k){try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}}, LANG=[Q.get('lang'),LS.get('911-lang'),'en'].find(l=>['en','ru','ro'].includes(l)), T=TXT[LANG], C=CFG, S=C.SPEC;
const LOC={en:'en-GB',ru:'ru-RU',ro:'ro-RO'}[LANG], num=(v,d)=>new Intl.NumberFormat(LOC,{minimumFractionDigits:d??0,maximumFractionDigits:d??2,useGrouping:LANG==='en'||v>9999}).format(v);
const V={front:num(S.front),rear:num(S.rear),l:num(S.ccm/1000,1),v100:num(S.v100,1),v200:num(S.v200,1),top:S.top,ps:S.ps,kw:S.kw,nm:S.nm,tg:C.TG,how:T.how[+matchMedia('(hover:hover)').matches]};
const nb=s=>s.replace(/(?<=^|[\s(«])([А-Яа-яЁёA-Za-zăâîșț]{1,2}) (?=\S)/g,'$1\u00a0').replace(/(\d) (?=км|km|мм|mm|кВт|kW|Нм|Nm|л\.|PS|CP|сек|sec|год)/g,'$1\u00a0'), fill=(s,o)=>nb(s.replace(/\{(\w+)\}/g,(m,k)=>(o&&o[k])??V[k]??m)), get=k=>k.split('.').reduce((a,b)=>a&&a[b],T);

/* --- тексты --- */
document.documentElement.lang=LANG; document.title=T.title; $('meta[name=description]').content=T.desc;
$$('[data-t]').forEach(e=>e.textContent=fill(get(e.dataset.t)||''));
const IDS=['overview','exterior','engineering','performance','interior','configure','purchase'];
for(const n of['#nav','#nav2']) $(n).innerHTML=IDS.map((d,i)=>`<a href="#${d}">${T.nav[i]}</a>`).join('');
$('#burger').setAttribute('aria-label',T.menu); $('#c-srez').setAttribute('aria-label',T.e4.join(' ')); $('#c-road').setAttribute('aria-label',fill(T.ph)); $('#c-dver').setAttribute('aria-label',T.i2[0]);
$('#nums').innerHTML=T.pn.map(([a,b])=>`<div><dt>${fill(a)}</dt><dd>${fill(b)}</dd></div>`).join('');
$('#src').textContent=T.src+': Porsche AG'; $('#src').href=C.SOURCE; $('#nosent').textContent=fill(T.nosent); $('#art').href=C.CONTACT; $('#hint').textContent=matchMedia('(hover:hover)').matches?T.drag:T.scroll;
$$('.lang').forEach(e=>e.innerHTML=['en','ru','ro'].map(l=>`<a href="index.html?lang=${l}" data-l="${l}" ${l===LANG?'aria-current="true"':''} lang="${l}">${{en:'English',ru:'Русский',ro:'Română'}[l]}</a>`).join(''));
if(Q.get('lang')) LS.set('911-lang',LANG); document.addEventListener('click',e=>{const a=e.target.closest('[data-l]'); if(a)LS.set('911-lang',a.dataset.l)});
const VI={fara:'d1',koleso:'d2',vozduh:'d3',krylo:'d4',korma:'d5',shov:'g1',pdk:'g2',siden:'g3',salon:'g4'};
$$('img[data-i]').forEach(im=>{ const n=im.dataset.i; im.loading='lazy'; im.decoding='async'; im.width=1600; im.height=1000; im.alt=T[VI[n]][0]; im.srcset=`i/st/${n}-s.webp 960w, i/st/${n}.webp 1760w`; im.sizes='(max-width:820px) 130vw, 70vw'; im.src=`i/st/${n}.webp`; });

/* --- выбор машины --- */
const OPT={c:C.COLORS,r:C.WHEELS,b:C.BRAKES,l:C.LEATHER}, KEY=Object.keys(OPT), has=(k,v)=>OPT[k].some(o=>o[0]===v), HM=/^#([a-z]+)(?:-([a-z]+)-([a-z]+)-([a-z]+))?-(\d{4})$/.exec(location.hash)||[], kept=LS.get('my911');
const st={v:'front',y:+HM[5]||(kept&&kept.y)||C.YEARS[0]+3}; KEY.forEach((k,i)=>st[k]=has(k,HM[i+1])?HM[i+1]:kept&&has(k,kept[k])?kept[k]:OPT[k][0][0]);
const COL=OPT.c.map(o=>o[0]), nm=(k,v=st[k])=>T.opt4[k][v], full=()=>nb([nm('c'),nm('r').toLowerCase(),nm('b').toLowerCase(),nm('l').toLowerCase()].join(', '));
const FR=self!==top, link=()=>(FR&&C.LINK?C.LINK:location.origin+location.pathname+(Q.get('lang')?`?lang=${LANG}`:''))+hash();
/* машина собирается из слоёв: кузов нужного цвета, сверху колёса и салон */
const bank=new Map, load1=u=>{ if(!bank.has(u)) bank.set(u,new Promise((ok,no)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=()=>{bank.delete(u);no(Error(u))};i.src=u})); return bank.get(u) };
const parts=v=>v==='in'?[]:[...(st.r!==C.WHEELS[0][0]||st.b!==C.BRAKES[0][0]?[`${v}-a-${st.r}-${st.b}`,`${v}-b-${st.r}-${st.b}`]:[]),...(st.l!==C.LEATHER[0][0]?[`${v}-c-${st.l}`]:[])];
const base=(v,s)=>v==='in'?`i/cvet/in-${st.l}${s?'-s':''}.webp`:`i/cvet/${v}-${st.c}${s?'-s':''}.webp`;
async function shot(v,W=SMALL?1000:1600){ const P=parts(v), im=await Promise.all([load1(base(v,W<1200)),...P.map(p=>load1(`i/cvet/${p}.webp`))]), c=document.createElement('canvas'); c.width=W; c.height=Math.round(W*9/16); const x=c.getContext('2d'); x.drawImage(im[0],0,0,c.width,c.height); P.forEach((p,i)=>{const [X,Y,w,h]=KADRY.okna[p]; x.drawImage(im[i+1],X*c.width,Y*c.height,w*c.width,h*c.height)}); return c }
const urls=new Map; async function shotUrl(v){ const P=parts(v); if(!P.length)return base(v,SMALL); const k=[v,st.c,...P].join(); if(!urls.has(k)){ const c=await shot(v), b=await new Promise(r=>c.toBlob(r,'image/webp',.9)); urls.set(k,URL.createObjectURL(b)) } return urls.get(k) }
function swap(box,src){ const a=$('.a',box),b=$('.b2',box); if(box.dataset.src===src)return; box.dataset.src=src; if(!a.getAttribute('src')){a.src=src;return}
  const im=new Image; im.src=src; (im.decode?im.decode():Promise.resolve()).catch(()=>{}).then(()=>{ if(box.dataset.src!==src)return; box.classList.remove('go'); if(b.getAttribute('src')&&box._mid)a.src=b.src; b.src=src; b.offsetWidth; box._mid=true; box.classList.add('go'); clearTimeout(box._t); box._t=setTimeout(()=>{ if(box.dataset.src!==src)return; a.src=src; (a.decode?a.decode():Promise.resolve()).catch(()=>{}).then(()=>{ if(box.dataset.src===src){box.classList.remove('go');box._mid=false} }) },CALM?20:1000); }); }
const seen={}, PORT=innerWidth/innerHeight<.8, day=$$('#day .sc');
let cat='c';
async function paint(){ $$('.sw').forEach(el=>$$('button',el).forEach(b=>{const o=b.dataset.v===st[b.dataset.k];b.setAttribute('aria-checked',o);b.tabIndex=o?0:-1})); $('#cname').textContent=nm(cat); $('#gr-p').textContent=fill(T.day[0][1],{col:LANG==='ro'?nm('c').toLowerCase():nm('c')}); $('#m-name').textContent='911 Turbo S'; $('#m-cfg').textContent=full(); $('#m-price').textContent=C.PRICE||T.price;
  if(window.V3) V3.set(st);
  if(seen.dream) for(const d of day){ const n=d.dataset.s, u=`i/mech/${n}${PORT?'p':''}-${n==='ruk'?st.l:st.c}.webp`, im=d.firstChild; if(im.dataset.u!==u){ im.dataset.u=u; im.src=u } }
  const v=st.v, key=JSON.stringify(st); if(seen.configure) shotUrl(v).then(u=>{ if(key===JSON.stringify(st)){ $('#stage').classList.toggle('rear',v==='rear'); $('#stage').classList.toggle('ins',v==='in'); swap($('#stage'),u) } }).catch(()=>{}); if(seen.purchase) shotUrl('front').then(u=>$('#mine').src=u).catch(()=>{}); }
function sw(el,k){ el.setAttribute('role','radiogroup'); el.setAttribute('aria-label',T.cat[KEY.indexOf(k)]); el.dataset.k=k; el.innerHTML=OPT[k].map(([v,c])=>`<button type="button" role="radio" data-k="${k}" data-v="${v}" style="--c:${c}" aria-label="${T.opt4[k][v]}"></button>`).join(''); }
function swOn(el){ el.addEventListener('click',e=>{const b=e.target.closest('button'); if(b){st[b.dataset.k]=b.dataset.v;paint();keepHash()}}); arrows(el,b=>b.click()); }
function arrows(el,f){ el.addEventListener('keydown',e=>{const d={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key]; if(!d)return; e.preventDefault(); const B=$$('button',el),i=(B.indexOf(document.activeElement)+d+B.length)%B.length; B[i].focus(); f(B[i]); }); }
const hash=()=>'#'+KEY.map(k=>st[k]).join('-')+'-'+st.y; let touched=false; const keepHash=()=>{touched=true; try{history.replaceState(null,'',hash())}catch(e){}};
sw($('#sw'),'c'); swOn($('#sw')); sw($('#fr-c'),'c'); swOn($('#fr-c'));
function seg(el,names,cur,f){ el.innerHTML=names.map((n,i)=>`<button type="button" role="radio" aria-checked="${i===cur}" tabindex="${i===cur?0:-1}">${n}</button>`).join(''); const pick=i=>{$$('button',el).forEach((b,j)=>{b.setAttribute('aria-checked',i===j);b.tabIndex=i===j?0:-1}); f(i)}; el.addEventListener('click',e=>{const i=$$('button',el).indexOf(e.target.closest('button')); if(i>=0)pick(i)}); arrows(el,b=>b.click()); return pick; }
$('#views').innerHTML=T.v.map((n,i)=>`<button type="button" ${i<3?`aria-pressed="${!i}"`:'data-free'}>${n}</button>`).join('');
const VW=['front','rear','in'], view=v=>{ st.v=v; $$('button',$('#views')).slice(0,3).forEach((b,j)=>b.setAttribute('aria-pressed',VW[j]===v)); paint() };
$('#views').addEventListener('click',e=>{const i=$$('button',$('#views')).indexOf(e.target.closest('button')); if(i>=0&&i<3)view(VW[i])});
const pickCat=seg($('#cat'),T.cat,0,i=>{ cat=KEY[i]; sw($('#sw'),cat); if(cat==='l'&&st.v!=='in')view('in'); else if(cat!=='l'&&st.v==='in')view('front'); else paint() });

/* --- ленты --- */
const krug=new Reel($('#c-krug'),'krug',{loop:true,cy:.44,onready:null}), srez=new Reel($('#c-srez'),'srez',{cy:.40,zoom:zoomCut,after:pins}), dver=new Reel($('#c-dver'),PORT&&KADRY.dverp?'dverp':'dver',{full:true,cy:.42,zoom:(f,a)=>a>1.3?{}:{k:1}}), road=new Reel($('#c-road'),PORT&&KADRY.dorogap?'dorogap':'doroga',{loop:true,full:true,keep:40,cy:.47});
function zoomCut(f,a){ if(a>1.3) return {}; const k=ss(30,44,f)*(1-ss(56,64,f)), P=KADRY.srez.pts, i=Math.round(cl(f,0,69)); return k>0?{k:1+k*.95,x:mix(.46,mix(P.engine[i][0],P.pdk[i][0],.12),k)}:{}; }
const PN={front:[17,30],pdk:[32,40],engine:[42,55.5]}, PL={front:[120,-20],shaft:[86,-50],pdk:[150,-50],engine:[150,-40]};
$('#pins').innerHTML=Object.keys(PN).map(k=>`<span data-k="${k}" style="--l:${PL[k][0]};--k:${PL[k][1]}"><b>${T.pin[k]}</b></span>`).join('');
function pins(g,f){ let lit=null; for(const e of $('#pins').children){ const k=e.dataset.k,[a,b]=PN[k],i=cl(f,0,69),i0=Math.floor(i),i1=Math.min(69,i0+1),P=KADRY.srez.pts[k],q=i-i0; const x=g.x+mix(P[i0][0],P[i1][0],q)*g.w,y=g.y+mix(P[i0][1],P[i1][1],q)*g.h; e.classList.toggle('on',f>=a&&f<=b&&x>16&&x<srez.vw-16); const lt=Math.max(104,srez.vh*(srez.vw<700?.135:.145)), on=e.classList.contains('on'); if(on)lit=[x,y]; e.style.setProperty('--l',Math.max(50,y-lt)); e.style.transform=`translate(${x}px,${y}px)`; if(srez.vw<700){ const w=e.firstChild.offsetWidth; e.style.setProperty('--k',-100*cl((w/2-Math.min(0,x-w/2-16)*-1+Math.max(0,x+w/2-srez.vw+16))/w)); } } const sp=$('#spot'); sp.classList.toggle('on',!!lit); if(lit){sp.style.setProperty('--x',lit[0]+'px');sp.style.setProperty('--y',lit[1]+'px')} }

/* вступление: ночная дорога, дальше чернота и студия */
let introDone=true; const kino=$('#kino'), kv=$('#kv'), KP=PORT?'p':''; kv.poster=`i/kino/noch${KP}.webp`; if(!CALM) kv.innerHTML=`<source src="i/kino/noch${KP}.webm" type="video/webm"><source src="i/kino/noch${KP}.mp4" type="video/mp4">`;
const roll=on=>{ if(CALM)return; if(on){ if(kv.paused){ const p=kv.play(); p&&p.catch(()=>{}) } } else if(!kv.paused) kv.pause() }; kv.muted=true; kv.load(); addEventListener('pointerdown',()=>kino._on&&roll(true),{once:true});
function film(p){ const a=1-ss(.035,.085,p), on=a>0; if(kino._a!==a){ kino._a=a; kino.style.opacity=a; kino.style.visibility=on?'':'hidden'; kv.style.transform=CALM?'':`scale(${1+.10*ss(0,.09,p)})` } if(kino._on!==on){kino._on=on;roll(on)} const k=ss(.085,.145,p); if(krug.alpha!==k){krug.alpha=k;krug.dirty=true;krug.draw()} ck.style.pointerEvents=on?'none':'' }

/* --- прокрутка --- */
const films=[{el:$('#overview'),r:krug,map:p=>(film(p),120*ss2(cl((p-.12)/.84)))},{el:$('#engineering'),r:srez,map:p=>69*cl((p-.02)/.92)},{el:$('#interior'),r:dver,map:p=>35*cl((p-.04)/.84)},{el:$('#dream'),r:{wake(){},sleep(){},set:dayAt},map:p=>p}];
const CUT=[[.20,.27],[.46,.53],[.71,.79]]; function dayAt(p){ day.forEach((d,i)=>{ const o=i?ss(...CUT[i-1],p):1, z=i<3?ss(...CUT[i],p):0, vis=o>0&&z<1; if(d._o!==o||d._z!==z){ d._o=o; d._z=z; d.style.opacity=o; d.style.visibility=vis?'':'hidden' } if(vis&&!CALM){ const a=i?CUT[i-1][0]:0,b=i<3?CUT[i][1]:1; d.firstChild.style.transform=`scale(${((PORT&&i!==2?1.24:1)*(1.09-.09*cl((p-a)/(b-a)))).toFixed(4)})` } }) }
function ss2(x){return mix(x,x*x*(3-2*x),.35)}
films.forEach(f=>{f.p=f.t=0;f.caps=$$('[data-w]',f.el).map(e=>[e,...e.dataset.w.split(',').map(Number)])});
let spin=0,spinV=0,held=false,vh=innerHeight,tops=[];
const measure=()=>{vh=innerHeight; films.forEach(f=>{f.top=f.el.getBoundingClientRect().top+scrollY;f.h=f.el.offsetHeight}); tops=IDS.map(d=>$('#'+d).getBoundingClientRect().top+scrollY)};
new ResizeObserver(measure).observe(document.body); addEventListener('resize',measure); measure();
const io=new IntersectionObserver(es=>es.forEach(e=>{const f=films.find(f=>f.el===e.target); if(f){f.on=e.isIntersecting; e.isIntersecting?f.r.wake():f.r.sleep(); if(e.isIntersecting&&e.target.id==='dream'&&!seen.dream){seen.dream=1;paint()} if(f.r===krug&&!f.on)roll(false),kino._on=null} else if(e.target.id==='performance'){e.isIntersecting?road.wake():(road.sleep(),release())} else if(e.isIntersecting&&!seen[e.target.id]){seen[e.target.id]=1;paint()} }),{rootMargin:'120% 0px'});
[...films.map(f=>f.el),$('#performance'),$('#configure'),$('#purchase')].forEach(e=>io.observe(e)); krug.wake();
const lnE=$('#line'), phs=$$('.ph'); const vis=new Set; new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting?vis.add(e.target):vis.delete(e.target))).observe; const io2=new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting?vis.add(e.target):vis.delete(e.target))); phs.forEach(p=>io2.observe(p));
let last=0,cur=-1,solid=false;
function tick(t){ const dt=Math.min(.05,(t-last)/1000||.016); last=t; const y=scrollY;
  for(const f of films){ if(!f.on)continue; f.t=cl((y-f.top)/(f.h-vh)); const d=f.t-f.p; f.p=CALM?f.t:f.p+d*(1-Math.exp(-dt*9)); if(Math.abs(d)<.00004)f.p=f.t;
    let fr=f.map(f.p); if(f.r===krug){ if(!held){ spin+=spinV*dt; spinV*=Math.exp(-dt*3); if(Math.abs(f.t-f.last||0)>.0005&&Math.abs(spin)>.01){ spin=spin-Math.round(spin/120)*120; spin*=Math.exp(-dt*5) } } f.last=f.t; fr+=spin }
    f.r.set(fr); for(const [e,a,b] of f.caps){ const o=f.p>=a&&f.p<=b; if(e._o!==o){e._o=o;e.classList.toggle('on',o)} } }
  if(!CALM) for(const p of vis){ const r=p.getBoundingClientRect(); p.style.setProperty('--v',cl((vh-r.top)/(vh*.95)).toFixed(3)) }
  if(!CALM){ const r=lnE.getBoundingClientRect(); if(r.top<vh&&r.bottom>0) lnE.style.setProperty('--x',cl((vh-r.top)/(vh+r.height)).toFixed(4)) }
  const k=IDS.length-1-[...tops].reverse().findIndex(v=>y+vh*.4>=v); if(k!==cur&&k<IDS.length){cur=k;$$('#nav a').forEach((a,i)=>{a.classList.toggle('on',i===k); i===k?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')})}
  const all=document.documentElement.scrollHeight-vh; const sol=y>30&&!films.some(f=>f.t>0&&f.t<1&&f.on)&&cur!==3; if(sol!==solid){solid=sol;$('#bar').classList.toggle('solid',sol)} $('#prog').style.setProperty('--s',cl(y/all)); $('#chat').classList.toggle('on',y>vh*1.2&&y+vh<(tops[6]||1e9)+vh*.3&&cur!==5&&cur!==3&&cur!==1&&cur!==2&&!(cur===4&&films[2].t>=1)&&!free.classList.contains('on'));
  drive(dt); requestAnimationFrame(tick); }

/* пальцем или мышью */
const ck=$('#c-krug'); let px=0,py=0,pt=0,lock=0;
ck.addEventListener('pointerdown',e=>{ if(e.button)return; px=e.clientX;py=e.clientY;pt=e.timeStamp;lock=e.pointerType==='mouse'?1:0;held=true;spinV=0; if(lock){ck.setPointerCapture(e.pointerId);ck.classList.add('drag')} });
ck.addEventListener('pointermove',e=>{ if(!held)return; const dx=e.clientX-px; if(!lock){ if(Math.abs(dx)>7&&Math.abs(dx)>Math.abs(e.clientY-py)){lock=1;try{ck.setPointerCapture(e.pointerId)}catch(_){}}else return } const k=-dx/innerWidth*(SMALL?62:58), dt=Math.max(8,e.timeStamp-pt)/1000; spin+=k; spinV=mix(spinV,k/dt,.4); px=e.clientX; pt=e.timeStamp; introDone=true });
const up=()=>{held=false;ck.classList.remove('drag'); if(performance.now()-pt>90)spinV=0; spinV=cl(spinV,-160,160)}; ['pointerup','pointercancel','lostpointercapture'].forEach(n=>ck.addEventListener(n,up));

/* --- педаль: часы настоящие, скорость идёт через официальные точки --- */
const PT=[[0,0],[S.v100,100],[S.v160,160],[S.v200,200]], M=PT.map((p,i)=>{ if(!i)return 100/S.v100*1.18; if(i===3)return 40/(S.v200-S.v160)*.86; const a=(p[1]-PT[i-1][1])/(p[0]-PT[i-1][0]),b=(PT[i+1][1]-p[1])/(PT[i+1][0]-p[0]); return 2*a*b/(a+b) });
const kmh=t=>{ if(t>=S.v200)return 200; const i=t<S.v100?0:t<S.v160?1:2,[a,b]=[PT[i],PT[i+1]],h=b[0]-a[0],u=(t-a[0])/h; return (1+2*u)*(1-u)**2*a[1]+u*(1-u)**2*h*M[i]+u*u*(3-2*u)*b[1]+u*u*(u-1)*h*M[i+1] };
const ped=$('#pedal'); let go=false,gt=0,sp=0,rf=0,fin=false;
const press=()=>{ if(go)return; go=true; if(fin||sp<3){gt=0;fin=false;$('#dr-p').textContent=T.pp} else { let a=0,b=S.v200; for(let i=0;i<24;i++){const m=(a+b)/2; kmh(m)<sp?a=m:b=m} gt=a } ped.classList.add('down'); $('span',ped).textContent=T.pedal2; navigator.vibrate&&navigator.vibrate(12) };
function release(){ if(!go)return; go=false; ped.classList.remove('down'); $('span',ped).textContent=fin?T.again:T.pedal }
ped.addEventListener('pointerdown',e=>{e.preventDefault();ped.setPointerCapture(e.pointerId);press()}); ['pointerup','pointercancel'].forEach(n=>ped.addEventListener(n,release)); ped.addEventListener('contextmenu',e=>e.preventDefault()); ped.addEventListener('keydown',e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();press()}}); ped.addEventListener('keyup',release); ped.addEventListener('blur',release);
let shown=''; function drive(dt){ if(!road.on)return; if(go&&!fin){ gt+=dt; sp=kmh(gt); if(gt>=S.v200){gt=S.v200;sp=200;fin=true;$('#dr-p').textContent=fill(T.pdone);$('span',ped).textContent=T.again;navigator.vibrate&&navigator.vibrate([20,40,20])} } else if(!go&&sp>0) sp=Math.max(0,sp-dt*(sp*.55+16));
  if(sp>0&&!CALM){ const ms=sp/3.6; rf+=ms*dt/(24/36); road.mix2=sp>35?[(Math.round(rf)+35)%36,...(sp>110?[(Math.round(rf)+34)%36]:[])]:null; road.set(rf) } else if(road.mix2){road.mix2=null;road.dirty=true;road.set(rf)} else road.set(rf);
  const s=Math.round(sp)+'|'+gt.toFixed(1); if(s!==shown){shown=s; $('#spd').textContent=Math.round(sp); $('#clk').textContent=num(gt,1); $('#trk').style.transform=`scaleX(${cl(sp/200)})`; $$('.track u').forEach((u,i)=>u.classList.toggle('on',sp>=[100,160,200][i]-.5)); $('i',ped).style.transform=`scaleX(${go||fin?cl(gt/S.v200):0})`;
    road.cv.style.transform=CALM?'':`scale(${(1+.05*sp/200).toFixed(4)})` } }

/* --- переходы --- */
const goTo=id=>{ shut(); const e=$('#'+id), y=e.getBoundingClientRect().top+scrollY+(films.some(f=>f.el===e)&&id!=='overview'?vh*.12:0); scrollTo({top:y,behavior:CALM||Math.abs(y-scrollY)>vh*4?'auto':'smooth'}); };
document.addEventListener('click',e=>{ const g=e.target.closest('[data-go]'), a=e.target.closest('a[href^="#"]'); if(g){goTo(g.dataset.go)} else if(a){e.preventDefault();goTo(a.getAttribute('href').slice(1)||'overview')} else if(e.target.closest('[data-save]')) goal(); else if(e.target.closest('[data-shut]')) shut(); else if(e.target.closest('[data-freeoff]')) freeOff(); else if(e.target.closest('[data-free]')) freeOn(); });

/* --- шторки: идут за пальцем, уходят туда, откуда пришли --- */
let sheet=null,from=null; const veil=$('#veil');
function open(id){ shut(true); sheet=$(id); from=document.activeElement; sheet.hidden=false; sheet.offsetWidth; sheet.classList.add('on'); veil.classList.add('on'); document.body.classList.add('lock'); sheet.tabIndex=-1; sheet.focus({preventScroll:true}); if(id==='#sheet-menu')$('#burger').setAttribute('aria-expanded','true') }
function shut(fast){ if(!sheet)return; const s=sheet; sheet=null; s.style.removeProperty('--dy'); s.classList.remove('on','held'); veil.classList.remove('on'); document.body.classList.remove('lock'); $('#burger').setAttribute('aria-expanded','false'); setTimeout(()=>{if(sheet!==s)s.hidden=true},fast===true?0:480); from&&from.focus&&from.focus({preventScroll:true}) }
veil.addEventListener('click',shut); $('#burger').addEventListener('click',()=>sheet?shut():open('#sheet-menu'));
addEventListener('keydown',e=>{ if(e.key==='Escape'){sheet?shut():freeOff()} if(e.key==='Tab'&&(sheet||free.classList.contains('on'))){ const F=$$('a,button,input',sheet||free).filter(x=>x.offsetParent&&x.tabIndex>=0),i=F.indexOf(document.activeElement); if(e.shiftKey&&i<=0){e.preventDefault();F[F.length-1].focus()}else if(!e.shiftKey&&i===F.length-1){e.preventDefault();F[0].focus()} } });
$$('.sheet').forEach(s=>{ let y0=null,v=0,ly=0,lt=0; s.addEventListener('touchstart',e=>{ if(s.scrollTop>0||e.target.type==='range')return; y0=ly=e.touches[0].clientY; lt=e.timeStamp; v=0 },{passive:true}); s.addEventListener('touchmove',e=>{ if(y0===null)return; const y=e.touches[0].clientY,d=y-y0; v=(y-ly)/Math.max(1,e.timeStamp-lt); ly=y;lt=e.timeStamp; if(d>0||s.classList.contains('held')){ s.classList.add('held'); s.style.setProperty('--dy',(d>0?d:d*.15)+'px'); e.cancelable&&e.preventDefault() } },{passive:false}); s.addEventListener('touchend',()=>{ if(y0===null)return; const d=ly-y0; y0=null; s.classList.remove('held'); d>s.offsetHeight*.3||v>.5&&d>20?shut():s.style.setProperty('--dy','0px') }) });
const toast=$('#toast'); let tt; function say(m,btn,f){ toast.textContent=m; if(btn){const b=document.createElement('button');b.type='button';b.textContent=btn;b.onclick=()=>{toast.classList.remove('on');f()};toast.append(b)} toast.classList.add('on'); clearTimeout(tt); tt=setTimeout(()=>toast.classList.remove('on'),btn?7000:2400) }
async function copy(s,m){ try{await navigator.clipboard.writeText(s)}catch(e){ const a=document.createElement('textarea');a.value=s;a.style.cssText='position:fixed;opacity:0';(sheet||document.body).append(a);a.select();try{document.execCommand('copy')}catch(_){}a.remove() } say(m) }
$('#share').onclick=$('#share2').onclick=()=>copy(link(),T.copied);

/* --- цель: обои на телефон --- */
const yr=$('#year'); yr.min=C.YEARS[0]; yr.max=C.YEARS[1]; const wc=$('#wall').getContext('2d'); let wim=null,wsrc='';
async function wall(){ $('#wall').hidden=false; $('#wimg').hidden=$('#hold').hidden=true; const src=`i/mech/garagep-${st.c}.webp`; if(wsrc!==src){ let im; try{im=await load1(src)}catch(e){return} if(src!==`i/mech/garagep-${st.c}.webp`)return; wim=im;wsrc=src }
  await Promise.all([document.fonts.load('600 80px Ar'),document.fonts.load('500 60px It',T.wall)]).catch(()=>{});
  const x=wc,W=1080,Hh=1920; x.fillStyle='#050505'; x.fillRect(0,0,W,Hh); x.drawImage(wim,0,0,W,Hh);
  const G=(y0,y1,a,b)=>{const g=x.createLinearGradient(0,y0,0,y1);g.addColorStop(0,a);g.addColorStop(1,b);x.fillStyle=g;x.fillRect(0,Math.min(y0,y1),W,Math.abs(y1-y0))}; G(1240,1920,'#05050500','#050505e8');
  x.textAlign='center'; x.fillStyle='#f5f5f5'; try{x.letterSpacing='-2px'}catch(e){} x.font='500 62px It'; x.fillText(T.wall,W/2,1530); x.font='600 150px Ar'; try{x.fontStretch='expanded'}catch(e){} x.fillText(st.y,W/2,1690); }
yr.value=st.y; const yv=()=>{st.y=+yr.value;$('#yv').textContent=st.y}; yv(); yr.addEventListener('input',()=>{yv();wall()}); yr.addEventListener('change',store);
function store(){ LS.set('my911',{c:st.c,r:st.r,b:st.b,l:st.l,y:st.y}); keepHash() }
function goal(){ store(); open('#sheet-goal'); wall() }
$('#dl').onclick=async()=>{ store(); await wall(); $('#wall').toBlob(b=>{ show($('#wimg'),b); $('#wall').hidden=true; $('#hold').hidden=false; give(b,`911-turbo-s-${st.y}.png`) }) };
function show(im,b){ const u=im.src; im.src=URL.createObjectURL(b); im.hidden=false; u&&URL.revokeObjectURL(u) }
function give(b,n){ const f=new File([b],n,{type:'image/png'}); let sh=false; try{sh=SMALL&&navigator.canShare&&navigator.canShare({files:[f]})}catch(e){} if(sh) navigator.share({files:[f]}).catch(()=>{}); else save(b,n) }
let dls=null; try{ window.claude&&claude.use&&claude.use('downloads').then(d=>dls=d).catch(()=>{}) }catch(e){}
function save(b,n){ if(dls){ dls.save({filename:n,data:b}).catch(()=>{}); return } const a=document.createElement('a'); a.href=URL.createObjectURL(b); a.download=n; a.click(); setTimeout(()=>URL.revokeObjectURL(a.href),4000) }
if(kept&&COL.includes(kept.c)) setTimeout(()=>say(fill(T.back,{col:LANG==='ro'?T.opt4.c[kept.c].toLowerCase():T.opt4.c[kept.c],y:kept.y}),T.open,()=>goTo('dream')),CALM?300:4200);

/* --- характеристики файлом --- */
const specs=()=>[[T.st[0],num(S.ccm)+(LANG==='ru'?' см³':' cm³')],[T.st[1],fill(T.pn[0][0])+` / ${S.kw} kW`],[T.st[2],fill(T.pn[1][0])],[T.st[3],num(S.v100,1)+' '+T.sec],[T.st[4],num(S.v160,1)+' '+T.sec],[T.st[5],num(S.v200,1)+' '+T.sec],[T.st[6],`${S.top} ${T.kmh}`],[T.st[7],(LANG==='en'?S.fuel:S.fuel.replace('.',','))+(LANG==='ru'?' л/100 км':' l/100 km')],[T.st[8],T.pdkn],[T.st[9],T.awd]];
async function sheetPic(withSpecs){ await Promise.all([document.fonts.load('600 80px Ar'),document.fonts.load('500 40px It',T.st[1])]).catch(()=>{}); const v=st.v==='rear'?'rear':'front', W=1600, H=withSpecs?2120:1180, c=document.createElement('canvas'); c.width=W; c.height=H; const x=c.getContext('2d'); x.fillStyle='#050505'; x.fillRect(0,0,W,H); try{ x.drawImage(await shot(v,1600),0,0) }catch(e){}
  const g=x.createLinearGradient(0,760,0,900); g.addColorStop(0,'#05050500'); g.addColorStop(1,'#050505'); x.fillStyle=g; x.fillRect(0,760,W,140);
  x.fillStyle='#f5f5f5'; x.font='600 96px Ar'; try{x.fontStretch='expanded'}catch(e){} x.fillText('911 Turbo S',90,980); try{x.fontStretch='normal'}catch(e){} x.fillStyle='#bfc3c8'; x.font='400 34px It'; x.fillText(full(),90,1045);
  if(withSpecs) specs().forEach(([a,b],i)=>{const y=1190+i*76; x.fillStyle='#24272c'; x.fillRect(90,y+24,1420,1); x.textAlign='left'; x.fillStyle='#bfc3c8'; x.font='400 34px It'; x.fillText(a,90,y); x.textAlign='right'; x.fillStyle='#f5f5f5'; x.font='550 34px It'; x.fillText(b,1510,y); x.textAlign='left'});
  x.fillStyle='#96999f'; x.font='400 24px It'; if(withSpecs)x.fillText(T.psrc,90,H-90); x.fillText(T.uno,90,H-50);
  c.toBlob(b=>{ show($('#simg'),b); $('#simg').alt='911 Turbo S, '+full(); open('#sheet-pic'); give(b,withSpecs?'911-turbo-s-specs.png':'my-911-turbo-s.png') }) }
$('#spec').onclick=()=>sheetPic(true); $('#pict').onclick=()=>sheetPic(false);

/* --- звук мотора: кнопка есть только когда есть настоящая запись с разрешением --- */
if(C.SOUND&&C.SOUND.file){ const au=new Audio; au.preload='none'; au.src=C.SOUND.file; $('#snd').hidden=false; $('#eng-c').textContent=C.SOUND.credit||''; const lab=()=>$('#eng').textContent=au.paused?T.eng:T.eng2; $('#eng').onclick=()=>{ au.paused?au.play().catch(()=>{}):(au.pause(),au.currentTime=0) }; ['play','pause','ended'].forEach(n=>au.addEventListener(n,lab)); new IntersectionObserver(e=>{ if(!e[0].isIntersecting)au.pause() }).observe($('#performance').nextElementSibling) }

/* --- заявка --- */
let want=0,way=0; const pickWant=seg($('#want'),T.want,0,i=>want=i); seg($('#ways'),T.ways,0,i=>way=i); const F=$('#form'); let body='';
F.addEventListener('submit',e=>{ e.preventDefault(); const d=Object.fromEntries(new FormData(F)), bad=(n,m)=>{const el=F.elements[n]; el.setAttribute('aria-invalid','true'); el.focus(); $('#err').textContent=m}; $$('[aria-invalid]',F).forEach(x=>x.removeAttribute('aria-invalid')); $('#err').textContent='';
  if(!d.name.trim())return bad('name',T.eName); if(d.email&&!/^\S+@\S+\.\S+$/.test(d.email))return bad('email',T.eMail); if(d.phone.replace(/\D/g,'').length<6&&!d.email)return bad('phone',T.ePhone);
  body=[T.hello[want],`911 Turbo S: ${full()}`,link(),`${T.name}: ${d.name.trim()}`,d.phone&&`${T.phone}: ${d.phone}`,d.email&&`${T.mail}: ${d.email}`,`${T.by}: ${T.ways[way]}`,d.msg.trim()&&`${T.msg}: ${d.msg.trim()}`].filter(Boolean).join('\n');
  const a=$('#tg'); a.href=`https://t.me/${C.TG}?text=${encodeURIComponent(body)}`; $('#after').hidden=false; a.click(); $('#after').scrollIntoView({block:'nearest',behavior:'smooth'}) });
F.addEventListener('input',e=>{ if(e.target.getAttribute('aria-invalid')){e.target.removeAttribute('aria-invalid');$('#err').textContent=''} }); $('#copyt').onclick=()=>copy(body,T.copyd);

/* --- свободный осмотр: живая 3D, если есть; иначе те же кадры --- */
const free=$('#free'); let fback=null;
async function freeOn(){ fback=document.activeElement; free.hidden=false; free.offsetWidth; free.classList.add('on'); document.body.classList.add('lock'); $('[data-freeoff]').focus({preventScroll:true}); $('#load').hidden=false; $('#load').textContent=T.loading;
  try{ if(!window.V3) await import('./viewer.js'); await V3.start($('#c3d'),{set:st,calm:CALM,small:SMALL,load:p=>$('#load').textContent=`${T.loading} ${Math.round(p*100)}%`}); $('#load').hidden=true }catch(e){ console.info('3D:',e&&e.message); freeOff(); say(T.no3d) } }
function freeOff(){ if(!free.classList.contains('on'))return; free.classList.remove('on'); document.body.classList.remove('lock'); window.V3&&V3.stop(); setTimeout(()=>free.hidden=true,400); fback&&fback.focus({preventScroll:true}) }
let door=false; const inn=seg($('#fr-v'),[T.outside,T.inside],0,i=>{ $('#fr-d').hidden=$('#fr-c').hidden=!!i; if(i){door=false;$('#fr-d').textContent=T.door} window.V3&&V3.view(i?'in':'out')}); $('#fr-d').onclick=()=>{door=!door;$('#fr-d').textContent=door?T.door2:T.door;window.V3&&V3.door(door)};

paint(); requestAnimationFrame(tick);
if(has('c',HM[1])) setTimeout(()=>{measure();goTo('configure')},200); else if(IDS.includes(location.hash.slice(1))) setTimeout(()=>{measure();goTo(location.hash.slice(1))},200);
window.APP={st,goTo,films,krug,srez,dver,road};
})();
