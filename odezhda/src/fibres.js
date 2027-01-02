// Волокна собраны кодом по снимкам микроскопа. Размеры в миллиметрах.
import * as T from 'three';

export function rng(seed){let s=seed|0||1;return()=>{s=(s*16807)%2147483647;return(s&2147483647)/2147483647}}
const TAU=Math.PI*2;
// плавный шум по одной оси
export function noise1(seed){const r=rng(seed*7919+13),v=Array.from({length:256},()=>r()*2-1);return x=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return v[i&255]*(1-u)+v[(i+1)&255]*u}}

// Форма каждого волокна: (длина s в диаметрах, угол a) -> [радиус по ширине, сдвиг поворота, рельеф]
// возвращает точку сечения (x,y) в долях радиуса
export const SHAPES={
  // плоская скрученная ленточка: стенки сложились, посередине желобок
  cotton(seed){const n=noise1(seed),m=noise1(seed+3),k=noise1(seed+5),f=noise1(seed+9);
    const tw=s=>s*.62+1.15*n(s*.22)+.9*Math.sin(s*.33+seed);
    return(s,a)=>{const w=1.22+.16*m(s*.45),th=.40+.10*k(s*.6);
      const c=Math.cos(a),q=Math.sin(a);
      // утолщённые края и впадина вдоль середины: в сечении боб
      const gr=Math.exp(-(((c-.12*n(s*.3))/.30)**2)),lip=.86+.42*Math.pow(Math.abs(c),2)-(q>0?.62:.25)*gr;
      let x=w*c,y=th*q*lip-.16*(1-c*c);
      const r=1+.022*f(s*5+a*2.3)+.014*Math.sin(s*9+a*3);
      const t=tw(s),C=Math.cos(t),S=Math.sin(t);x*=r;y*=r;return[x*C-y*S,x*S+y*C]}},
  // палочка с гранями и узелками, как бамбук
  linen(seed){const r=rng(seed+21),nodes=[];let p=-60;while(p<60){p+=2.6+r()*3.4;nodes.push([p,.10+r()*.12,.10+r()*.10,r()*.9-.45])}
    const f=noise1(seed+2),g=noise1(seed+8);
    return(s,a)=>{let R=.93+.035*Math.cos(a*5+.6)+.02*Math.cos(a*3+2)+.03*g(s*.25);
      for(const[c,h,w,sl]of nodes){const d=(s-c-sl*Math.sin(a+c))/w;if(Math.abs(d)<4)R+=h*Math.exp(-d*d)-h*.42*Math.exp(-((Math.abs(d)-1.9)**2)*1.6)}
      R+=.012*Math.sin(a*17+f(s*.5)*2)+.008*Math.sin(a*29+s*.3);
      return[R*Math.cos(a),R*Math.sin(a)]}},
  // чешуйки, как черепица
  wool(seed){const e1=noise1(seed+4),e2=noise1(seed+6),h=noise1(seed+11);
    return(s,a)=>{const ed=.34*Math.sin(a+seed)+.20*Math.sin(2*a+1.7*Math.sin(s*.9))+.16*Math.sin(3*a+seed*2)+.05*Math.sin(7*a);
      const u=(s+ed)/.86+.35*e1(s*.35),i=Math.floor(u),v=u-i;
      const lift=.062+.03*h(i*1.7+Math.cos(a)*.6);
      // ступенька: чешуйка полого поднимается и обрывается
      const e=Math.max(0,Math.min(1,(1-v)/.13));let R=.93+(lift+.035)*Math.pow(v,1.25)*e*e*(3-2*e);
      R+=.008*Math.sin(a*13+i*2.1)+.012*e2(s*.8);
      const el=1.06;return[R*Math.cos(a)*el,R*Math.sin(a)/el]}},
  // гладкая нить, в разрезе почти треугольник
  silk(seed){const n=noise1(seed+5),m=noise1(seed+7);
    return(s,a)=>{const t=.28*n(s*.12)+seed;const b=a-t;
      const tri=.93+.145*Math.cos(3*b)+.022*Math.cos(6*b)+.03*Math.cos(2*b+1);
      const R=tri*(1+.035*m(s*.22))+.004*Math.sin(b*23+n(s*.6));
      return[R*Math.cos(a),R*Math.sin(a)]}},
  // ровная нить с продольными бороздками: край сечения зубчатый
  viscose(seed){const r=rng(seed+33),L=[];for(let i=0;i<9;i++)L.push([(i+.15+r()*.7)/9*TAU,.10+r()*.13,.17+r()*.12]);const n=noise1(seed+9),m=noise1(seed+1);
    return(s,a)=>{const b=a+.16*n(s*.10)+.05*s;let R=1.03;
      for(const[c,h,w]of L){let d=b-c;d-=TAU*Math.round(d/TAU);d/=w;R-=h*Math.exp(-d*d)*(1+.25*m(s*.25+c*3))}
      R+=.006*Math.sin(b*41+n(s*.4)*3);
      return[R*Math.cos(a)*1.08,R*Math.sin(a)*.95]}},
  // гладкий ровный цилиндр
  polyester(seed){const r=rng(seed+77),sp=Array.from({length:60},()=>[r()*40-20,r()*TAU,.05+r()*.07,.012+r()*.02]);
    return(s,a)=>{let R=.97;for(const[c,b,w,h]of sp){let d=a-b;d-=TAU*Math.round(d/TAU);const q=((s-c)**2+d*d)/(w*w);if(q<9)R+=h*Math.exp(-q)}
      return[R*Math.cos(a),R*Math.sin(a)]}},
};
// изгиб оси волокна, в радиусах
export function axis(kind,seed){const n=noise1(seed+40),m=noise1(seed+41);
  const A={cotton:[.9,.16],linen:[.25,.08],wool:[1.7,.16],silk:[.35,.06],viscose:[.3,.06],polyester:[.22,.05]}[kind];
  return s=>kind==='wool'?[A[0]*Math.sin(s*.17+seed),A[0]*.5*Math.cos(s*.17+seed)]:[A[0]*n(s*A[1]),A[0]*m(s*A[1])]}

// Одно волокно крупно: len в диаметрах, r радиус в мм. Ось x.
export function heroGeometry(kind,{r=.009,len=17,ns=520,na=44,seed=3,sink=99}={}){
  const f=SHAPES[kind](seed),ax0=axis(kind,seed),ax=q=>{const e=ax0(q),b=Math.max(0,Math.abs(q)-sink);return[e[0],e[1]-b*b*.10]},P=new Float32Array(ns*(na+1)*3),TN=new Float32Array(ns*(na+1)*3),U=new Float32Array(ns*(na+1)*2),I=[];
  for(let i=0;i<ns;i++){const s=(i/(ns-1)-.5)*len,c=ax(s),d=ax(s+.05),tx=.1,ty=d[0]-c[0],tz=d[1]-c[1],L=Math.hypot(tx,ty,tz);
    for(let j=0;j<=na;j++){const a=(j%na)/na*TAU,q=f(s,a),k=(i*(na+1)+j)*3;
      P[k]=s*2*r;P[k+1]=(q[0]+c[0]-ax(0)[0])*r;P[k+2]=(q[1]+c[1]-ax(0)[1])*r;TN[k]=tx/L;TN[k+1]=ty/L;TN[k+2]=tz/L;
      U[(i*(na+1)+j)*2]=s;U[(i*(na+1)+j)*2+1]=j/na;
      if(i<ns-1&&j<na){const p=i*(na+1)+j,e=p+na+1;I.push(p,p+1,e,p+1,e+1,e)}}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('aT',new T.BufferAttribute(TN,3));g.setAttribute('uv',new T.BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();
  // шов по кругу: одинаковые нормали на первой и последней точке
  const N=g.attributes.normal;for(let i=0;i<ns;i++){const a=i*(na+1),b=a+na,x=N.getX(a)+N.getX(b),y=N.getY(a)+N.getY(b),z=N.getZ(a)+N.getZ(b),l=Math.hypot(x,y,z)||1;N.setXYZ(a,x/l,y/l,z/l);N.setXYZ(b,x/l,y/l,z/l)}
  // впадины темнее
  const O=new Float32Array(ns*(na+1));for(let i=0;i<ns;i++){for(let j=0;j<=na;j++){const k=i*(na+1)+j,c=ax((i/(ns-1)-.5)*len),c0=ax(0);const y=P[k*3+1]/r-c[0]+c0[0],z=P[k*3+2]/r-c[1]+c0[1],R=Math.hypot(y,z);
    O[k]=kind==='cotton'?.62+.38*Math.min(1,R/1.05):kind==='viscose'?Math.min(1,.34+.66*Math.max(0,(R-.76)/.24)):kind==='wool'?Math.min(1,.55+.45*Math.max(0,(R-.9)/.1)):1}}
  g.setAttribute('aO',new T.BufferAttribute(O,1));return g}

// Петля трикотажа: лицевая сторона футболки. t: один период = одна петля.
export const KNIT={w:.68,c:.49,R:.092,d:.085,h:.445,a:1.42};
export function loopAt(t,K=KNIT){return[K.w/TAU*(t+K.a*Math.sin(2*t)),K.h*Math.cos(t),-K.d*Math.cos(2*t)]}

// Пучок волокон, из которых скручена нить, вдоль одной петли
export function bundleGeometry(kind,{n=84,ns=64,na=7,t0=Math.PI/2,span=Math.PI*2+1.7,tm=Math.PI,r=.009,seed=5,loose=1,R=KNIT.R,shell=0}={}){
  const R0=rng(seed),P=[],N=[],TT=[],O=[],I=[],U=[];let base=0;
  const c=new T.Vector3(),c2=new T.Vector3(),t=new T.Vector3(),b=new T.Vector3(),m=new T.Vector3(),z=new T.Vector3(0,0,1);
  const C=(u,o)=>{const q=loopAt(u);return o.set(q[0],q[1],q[2])};
  for(let q=0;q<n;q++){const rho=shell?R*(.97+.10*R0()):Math.sqrt((q+.5)/n)*(R-r*.6),ph=q*2.39996,sh=SHAPES[kind](q+2),w=noise1(q+90),tw=5.2,out=R0()<.16*loose?1:0,rr=r*(.85+R0()*.3);
    for(let i=0;i<ns;i++){const u=tm+(i/(ns-1)-.5)*span;C(u,c);C(u+.01,c2);t.subVectors(c2,c).normalize();b.crossVectors(z,t).normalize();m.crossVectors(t,b);
      const te=shell?1:Math.min(1,Math.min(i,ns-1-i)/(ns*.1)),s=(u-t0)*.42,a=ph+tw*s+w(s*5)*.35,near=Math.exp(-(((u-t0)/.55)**2)),rh=(.25+.75*te)*Math.max(0,rho*(1+(shell?.05:.12)*w(s*7+9)*(1-near)))*(1-.13*near)+out*.04*loose*Math.max(0,w(s*6+30))*2*(1-near)*te;
      const ox=Math.cos(a)*rh,oy=Math.sin(a)*rh;const X=c.x+b.x*ox+m.x*oy,Y=c.y+b.y*ox+m.y*oy,Z=c.z+b.z*ox+m.z*oy;
      // касательная с учётом кручения
      const tx=t.x+(-Math.sin(a)*b.x+Math.cos(a)*m.x)*rh*tw,ty=t.y+(-Math.sin(a)*b.y+Math.cos(a)*m.y)*rh*tw,tz=t.z+(-Math.sin(a)*b.z+Math.cos(a)*m.z)*rh*tw,L=Math.hypot(tx,ty,tz);
      const e1=new T.Vector3(tx/L,ty/L,tz/L),e2=new T.Vector3().crossVectors(z,e1).normalize(),e3=new T.Vector3().crossVectors(e1,e2);
      for(let j=0;j<=na;j++){const g=j/na*TAU,p=sh(s*40,g);const nx=Math.cos(g),ny=Math.sin(g);
        P.push(X+(e2.x*p[0]+e3.x*p[1])*rr,Y+(e2.y*p[0]+e3.y*p[1])*rr,Z+(e2.z*p[0]+e3.z*p[1])*rr);N.push(e2.x*nx+e3.x*ny,e2.y*nx+e3.y*ny,e2.z*nx+e3.z*ny);TT.push(e1.x,e1.y,e1.z);U.push(s*40,j/na);
        O.push(shell?Math.min(1,Math.max(.14,(Z+KNIT.d+R*.55)/(2*KNIT.d+R*1.2)))*(.6+.4*Math.min(1,(rh/R-.92)/.14)):Math.pow(Math.min(1,rh/R),1.7)*.85+.15);
        if(i<ns-1&&j<na){const k=base+i*(na+1)+j,d=k+na+1;I.push(k,k+1,d,k+1,d+1,d)}}}
    base+=ns*(na+1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('aT',new T.Float32BufferAttribute(TT,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setAttribute('aO',new T.Float32BufferAttribute(O,1));g.setIndex(I);return g}

// Один период петли как трубка, для InstancedMesh
export function loopGeometry(ns=26,na=10,K=KNIT){const P=[],N=[],TT=[],U=[],O=[],I=[];const c=new T.Vector3(),c2=new T.Vector3(),t=new T.Vector3(),b=new T.Vector3(),m=new T.Vector3(),z=new T.Vector3(0,0,1);let len=0;const pr=new T.Vector3();
  for(let i=0;i<=ns;i++){const u=i/ns*TAU;c.fromArray(loopAt(u,K));c2.fromArray(loopAt(u+.01,K));t.subVectors(c2,c).normalize();b.crossVectors(z,t).normalize();m.crossVectors(t,b);if(i)len+=c.distanceTo(pr);pr.copy(c);
    for(let j=0;j<=na;j++){const a=j/na*TAU,x=Math.cos(a),y=Math.sin(a),nx=b.x*x+m.x*y,ny=b.y*x+m.y*y,nz=b.z*x+m.z*y;P.push(c.x+nx*K.R,c.y+ny*K.R,c.z+nz*K.R);N.push(nx,ny,nz);TT.push(t.x,t.y,t.z);U.push(len,j/na);O.push(Math.min(1,Math.max(.12,(c.z+nz*K.R+K.d+K.R*.55)/(2*K.d+K.R*1.2))));
      if(i<ns&&j<na){const k=i*(na+1)+j,d=k+na+1;I.push(k,k+1,d,k+1,d+1,d)}}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(N,3));g.setAttribute('aT',new T.Float32BufferAttribute(TT,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setAttribute('aO',new T.Float32BufferAttribute(O,1));g.setIndex(I);g.userData.len=len;return g}

// Ворсинки, торчащие из нити
export function fuzzGeometry(kind,{n=300,area=[7,6],seed=9,r=.007,len=.9,K=KNIT}={}){const R=rng(seed),P=[],N=[],TT=[],U=[],O=[],I=[];let base=0;const na=3,ns=12;
  for(let q=0;q<n;q++){let x=(R()-.5)*area[0]*2,y=(R()-.5)*area[1]*2,zz=K.d+K.R*.6,a=R()*TAU,l=len*(.5+R()),cv=(R()-.5)*7,lift=.25+R()*.8,pz=zz;const pts=[];
    for(let i=0;i<ns;i++){pts.push([x,y,pz]);const st=l/ns;x+=Math.cos(a)*st;y+=Math.sin(a)*st;a+=cv*st+(R()-.5)*.35;pz=zz+lift*l*.42*Math.sin(i/(ns-1)*Math.PI*.9)}
    for(let i=0;i<ns;i++){const p=pts[i],e=pts[Math.min(ns-1,i+1)],s=pts[Math.max(0,i-1)];const t=new T.Vector3(e[0]-s[0],e[1]-s[1],e[2]-s[2]).normalize(),b=new T.Vector3().crossVectors(new T.Vector3(0,0,1),t).normalize(),m=new T.Vector3().crossVectors(t,b);const rr=r*(1-.5*i/ns);
      for(let j=0;j<=na;j++){const g=j/na*TAU,nx=b.x*Math.cos(g)+m.x*Math.sin(g),ny=b.y*Math.cos(g)+m.y*Math.sin(g),nz=b.z*Math.cos(g)+m.z*Math.sin(g);P.push(p[0]+nx*rr,p[1]+ny*rr,p[2]+nz*rr);N.push(nx,ny,nz);TT.push(t.x,t.y,t.z);U.push(i,j/na);O.push(1);
        if(i<ns-1&&j<na){const k=base+i*(na+1)+j,d=k+na+1;I.push(k,k+1,d,k+1,d+1,d)}}}
    base+=ns*(na+1)}
  const g=new T.BufferGeometry();for(const[k,v,s]of[['position',P,3],['normal',N,3],['aT',TT,3],['uv',U,2],['aO',O,1]])g.setAttribute(k,new T.Float32BufferAttribute(v,s));g.setIndex(I);return g}
