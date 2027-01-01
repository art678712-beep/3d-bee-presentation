// views: swipe or tap, the tabs follow
document.querySelectorAll('.turn').forEach(t=>{
  const list=t.querySelector('.views'),li=[...list.children],tabs=[...t.querySelectorAll('.tabs button')];let now=0;
  const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,mark=k=>{if(k===now)return;now=k;tabs.forEach((b,i)=>b.setAttribute('aria-pressed',i===k));const w=tabs[0].parentElement,b=tabs[k];w.scrollTo({left:b.offsetLeft-(w.clientWidth-b.offsetWidth)/2,behavior:calm?'auto':'smooth'})};
  let held=0;
  tabs.forEach((b,k)=>b.addEventListener('click',()=>{held=Date.now()+700;mark(k);list.scrollTo({left:li[k].offsetLeft-li[0].offsetLeft,behavior:calm?'auto':'smooth'})}));
  list.addEventListener('scroll',()=>{if(Date.now()<held)return;const x=list.scrollLeft,end=x+list.clientWidth>=list.scrollWidth-4;let k=0,d=1e9;li.forEach((l,i)=>{const q=Math.abs(l.offsetLeft-li[0].offsetLeft-x);if(q<d){d=q;k=i}});mark(end?li.length-1:k)},{passive:true});
});
// phone: the bar is there when no other call button or number is on the screen
const bar=document.querySelector('.bar'),seen=new Set(),io=new IntersectionObserver(es=>{es.forEach(x=>x.isIntersecting?seen.add(x.target):seen.delete(x.target));bar.classList.toggle('on',!seen.size)},{threshold:.5});
document.querySelectorAll('main .call,.end li').forEach(x=>io.observe(x));
