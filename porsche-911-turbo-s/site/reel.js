/* Лента кадров: грузит грубо → точно, держит в памяти только соседей, рисует под любой экран */
(()=>{
const SMALL=Math.min(innerWidth,innerHeight)<700, DIR=SMALL?'s':'l';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), mix=(a,b,k)=>a+(b-a)*k, ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
class Reel{
  constructor(cv,name,o={}){
    Object.assign(this,{cv,name,o,k:KADRY[name],blob:new Map,bmp:new Map,busy:new Set,f:0,want:-1,on:false,dirty:true,extra:null});
    this.x=cv.getContext('2d',{alpha:false}); this.max=o.keep||(SMALL?16:26); this.size(); new ResizeObserver(()=>this.size()).observe(cv);
  }
  size(){ const d=Math.min(devicePixelRatio||1,SMALL?2.5:1.75), w=this.cv.clientWidth, h=this.cv.clientHeight; if(!w||!h)return; this.vw=w; this.vh=h; this.cv.width=Math.round(w*d); this.cv.height=Math.round(h*d); this.d=d; this.dirty=true; this.draw(); }
  /* пачки кадров: сначала первый кадр, потом грубо и точнее */
  async load(){ if(this.started)return; this.started=true; const z=this.k.p[DIR].length?DIR:'s', P=this.k.p[z];
    for(let n=0;n<P.length;n++){ let a=null; for(let t=0;t<4&&!a;t++){ try{ const r=await fetch(`i/p/${this.name}-${z}${n}.json`); if(!r.ok)throw 0; a=await r.json() }catch(e){ await new Promise(r=>setTimeout(r,600*(t+1))) } } if(!a)continue;
      for(let q=0;q<P[n].length;q++){ const s=atob(a[q]),u=new Uint8Array(s.length); for(let k=0;k<s.length;k++)u[k]=s.charCodeAt(k); this.blob.set(P[n][q],new Blob([u],{type:'image/webp'})); if(q%8===7) await new Promise(r=>setTimeout(r)) } if(this.on||n===0)this.decode(); } }
  gap(a,b){ let e=Math.abs(a-b); return this.o.loop?Math.min(e,this.k.n-e):e; }
  near(f,set){ let b=null,e=1e9; for(const i of set.keys()){ const g=this.gap(i,f); if(g<e){e=g;b=i} } return b; }
  async decode(){ if(this.busy.size>2)return; const f=this.f, c=[...this.blob.keys()].filter(i=>!this.bmp.has(i)&&!this.busy.has(i)).sort((a,b)=>this.gap(a,f)-this.gap(b,f))[0]; if(c===undefined)return;
    if(this.bmp.size>=this.max){ const far=[...this.bmp.keys()].sort((a,b)=>this.gap(b,f)-this.gap(a,f))[0]; if(this.gap(far,f)<=this.gap(c,f))return; this.drop(far); }
    this.busy.add(c); try{ const b=await createImageBitmap(this.blob.get(c)); this.bmp.set(c,b); this.dirty=true; if(!this.ready){this.ready=true;this.o.onready&&this.o.onready()} }catch(e){ this.blob.delete(c) } this.busy.delete(c); this.draw(); this.decode(); }
  drop(i){ const b=this.bmp.get(i); b&&b.close&&b.close(); this.bmp.delete(i); }
  sleep(){ this.on=false; for(const i of[...this.bmp.keys()]) if(i!==this.k.list[0]) this.drop(i); }
  wake(){ this.load(); this.on=true; this.decode(); }
  set(f){ if(this.o.loop) f=((f%this.k.n)+this.k.n)%this.k.n; if(Math.abs(f-this.f)<.01&&!this.dirty)return; this.f=f; this.want=f; this.dirty=true; this.decode(); this.draw(); }
  /* куда ложится кадр: на широком экране заполняет, на узком машина почти во всю ширину */
  geo(){ const W=this.k.w||16,H=this.k.h||9,{vw,vh}=this, cover=Math.max(vw/W,vh/H), i=Math.round(this.f)%this.k.n, B=this.k.box&&(this.k.box[i]||this.k.box[0]), z=this.o.zoom?this.o.zoom(this.f,vw/vh):{};
    if(vw/vh>1.3||!B){ const s=(this.o.full||H>W?cover:vw/W)*(z.k||1); let cx=z.x??.5, cy=z.y??.5; const w=W*s,h=H*s; return {x:cl(vw/2-cx*w,vw-w,0),y:h>=vh?cl(vh/2-cy*h,vh-h,0):(vh-h)*.42,w,h,full:h>=vh}; }
    const a=cl(B[0]),b=cl(B[2]), bw=mix(b-a,.92,.3), t=vw<700?.95:.9; let s=Math.min(cover,vw*t/(bw*W)); s=Math.min(cover,s*(z.k||1)); const w=W*s,h=H*s, cx=z.x??(a+b)/2, cy=(cl(B[1])+cl(B[3]))/2; let x=vw/2-cx*w; if(w>vw)x=cl(x,vw-w,0); return {x,y:vh*(this.o.cy||.43)-cy*h,w,h,full:false}; }
  put(b,g,a=1){ this.x.globalAlpha=a; this.x.drawImage(b,g.x,g.y,g.w,g.h); this.x.globalAlpha=1; }
  draw(){ if(!this.vw||!this.dirty)return; const i=this.near(this.f,this.bmp); const x=this.x; x.setTransform(this.d,0,0,this.d,0,0); x.fillStyle='#050505'; x.fillRect(0,0,this.vw,this.vh); if(i===null&&!this.extra)return; const g=this.g=this.geo();
    x.globalCompositeOperation='lighten'; const A=this.alpha??1; if(i!==null&&A>0) this.put(this.bmp.get(i),g,A); if(this.extra) for(const [b,a] of this.extra) b&&a>0&&this.put(b,g,a); if(this.mix2) for(const m of this.mix2) this.bmp.has(m)&&this.put(this.bmp.get(m),g,.6); x.globalCompositeOperation='source-over';
    if(!g.full){ const f=(y0,y1,c0,c1)=>{const q=x.createLinearGradient(0,y0,0,y1);q.addColorStop(0,c0);q.addColorStop(1,c1);x.fillStyle=q;x.fillRect(0,Math.min(y0,y1)-1,this.vw,Math.abs(y1-y0)+2)}, h=g.h, S='#050505',N='#05050500';
      if(g.y>0) f(g.y,g.y+h*.16,S,N); if(g.y+h<this.vh) f(g.y+h*.80,g.y+h,N,S); if(g.x>0){} }
    this.dirty=false; this.o.after&&this.o.after(g,this.f); }
}
window.Reel=Reel; window.U={cl,mix,ss,SMALL,DIR};
})();
