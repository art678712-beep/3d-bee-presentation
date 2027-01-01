{
const N=61, STOPS=[0,9,18,27,36,60], AT=[0,.14,.32,.50,.68,1];   // frame of every view and where it sits on the scroll
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const ease=x=>x*x*(3-2*x), clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
const scenes=[...document.querySelectorAll('.track')].map(el=>{
  const id=el.dataset.tool, view=el.querySelector('.view'), cv=el.querySelector('canvas'), cx=cv.getContext('2d');
  const caps=[...el.querySelectorAll('.cap p')], tabs=[...el.querySelectorAll('.tabs button')], im=Array(N);
  const S={el,cur:0,goal:0,drawn:-1,step:-1,live:false,loading:false};
  S.load=()=>{ if(S.loading)return; S.loading=true;
    // rough set first, then the frames in between, so the turn works before everything is here
    const order=[...new Set([...STOPS,...Array.from({length:N},(_,i)=>i).filter(i=>i%4==0),...Array.from({length:N},(_,i)=>i)])]; let k=0;
    const next=()=>{ if(k>=order.length)return; const i=order[k++], m=new Image(); m.onload=()=>{im[i]=m; S.drawn=-1; kick(); next()}; m.onerror=next; m.src=`img/${id}/${String(i).padStart(2,'0')}.webp` };
    for(let j=0;j<6;j++)next() };
  S.draw=()=>{ const f=Math.round(S.cur); let b=-1; for(let d=0;d<N&&b<0;d++){ if(im[f-d])b=f-d; else if(im[f+d])b=f+d } if(b<0||b===S.drawn)return; cx.drawImage(im[b],0,0,cv.width,cv.height); S.drawn=b; view.classList.add('ready') };
  S.say=i=>{ if(i===S.step)return; S.step=i; caps.forEach(p=>p.classList.toggle('on',+p.dataset.i===i)); tabs.forEach(t=>{const on=+t.dataset.i===Math.max(1,i); t.classList.toggle('on',on); t.setAttribute('aria-pressed',on); if(on&&innerWidth<900){const w=t.parentElement; w.scrollTo({left:t.offsetLeft-(w.clientWidth-t.offsetWidth)/2,behavior:'smooth'})}}) };
  S.read=()=>{ if(calm)return; const r=el.getBoundingClientRect(), p=clamp(-r.top/(r.height-innerHeight),0,1); let k=0; while(k<AT.length-2&&p>AT[k+1])k++;
    // each view holds for a moment, then turns to the next one
    const u=clamp(((p-AT[k])/(AT[k+1]-AT[k])-.16)/.68,0,1); S.goal=STOPS[k]+(STOPS[k+1]-STOPS[k])*(k<4?ease(u):u); S.say(u>(k<4?.5:.3)?k+1:k) };
  tabs.forEach(t=>t.addEventListener('click',()=>{ const i=+t.dataset.i; S.load(); if(calm){S.cur=S.goal=STOPS[i]; S.say(i); S.draw(); return} const y=el.getBoundingClientRect().top+scrollY; scrollTo({top:y+AT[i]*(el.offsetHeight-innerHeight),behavior:'smooth'}) }));
  S.say(0); return S });
let busy=false;
const tick=()=>{ busy=false; for(const S of scenes){ if(!S.live)continue; const d=S.goal-S.cur; S.cur=Math.abs(d)<.05?S.goal:S.cur+d*.24; S.draw(); if(S.cur!==S.goal)kick() } };
const kick=()=>{ if(!busy){busy=true; requestAnimationFrame(tick)} };
const top=document.querySelector('.top'), bar=document.querySelector('.bar'), hero=document.querySelector('.hero'), end=document.querySelector('.end');
const read=()=>{ for(const S of scenes)if(S.live)S.read(); const h=hero.offsetHeight; top.classList.toggle('on',scrollY>h*.6); const e=end.getBoundingClientRect(); bar.classList.toggle('on',scrollY>h*.35&&e.top>innerHeight*.6); kick() };
const near=new IntersectionObserver(es=>es.forEach(x=>{ if(x.isIntersecting)scenes.find(s=>s.el===x.target).load() }),{rootMargin:'120% 0px'});
const seen=new IntersectionObserver(es=>es.forEach(x=>{ scenes.find(s=>s.el===x.target).live=x.isIntersecting; read() }),{rootMargin:'20% 0px'});
scenes.forEach(s=>{near.observe(s.el);seen.observe(s.el)});
addEventListener('scroll',read,{passive:true}); addEventListener('resize',read); read();
}
