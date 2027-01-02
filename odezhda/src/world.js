// Один непрерывный мир: от футболки (740 мм) до волокна (0,02 мм). Начало координат в точке, куда летит камера.
import * as T from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/examples/jsm/libs/meshopt_decoder.module.js';
import {heroGeometry,bundleGeometry,loopGeometry,fuzzGeometry,loopAt,KNIT,axis} from './fibres.js';

export const damp=(a,b,k,dt)=>b+(a-b)*Math.exp(-k*dt);
const mix=(a,b,t)=>a+(b-a)*t,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const phone=()=>matchMedia('(pointer:coarse)').matches||innerWidth<=760;

// Ткань: цвет футболки, блеск, ворс, характер нити
const REL={cotton:[90,9,.9,.9,.20],linen:[46,0,.35,.75,.07],wool:[40,0,1.2,.30,.05],silk:[36,0,.12,.10,.03],viscose:[70,0,.14,.42,.03],polyester:[20,0,.2,.03,.05]};
// яркость петель подогнана к футболке измерением на кадре, иначе виден стык
const GAIN={cotton:[2.68,2.09,1.58],linen:[2.2,1.77,1.41],wool:[2.05,1.73,1.45],silk:[2.55,1.94,1.41],viscose:[2.7,2.17,1.66],polyester:[2.83,2.08,1.5]};
export const FAB={
  cotton:{rl:'#ffe2b0',abs:1,col:'#efe9dd',bg:'#1a140b',rough:.9,sheen:.5,nrm:1,rep:1,fuzz:1,slub:.25,spec:.16,gl:10,fib:'#e9ddc4',rim:.55,r:.0085,clear:0},
  linen:{rl:'#8cc8ff',abs:1,col:'#d9d6c8',bg:'#0d2338',rough:.82,sheen:.15,nrm:1.5,rep:.82,fuzz:.45,slub:1,spec:.42,gl:26,fib:'#d8cfae',rim:.5,r:.0095,clear:0},
  wool:{rl:'#ffb45c',abs:0,col:'#ebdcc0',bg:'#33200b',rough:1,sheen:1,nrm:2.1,rep:.55,fuzz:2.2,slub:.4,spec:.2,gl:14,fib:'#ecd3a4',rim:.7,r:.0098,clear:0},
  silk:{rl:'#e58bff',abs:0.8,col:'#ece4de',bg:'#2a1233',rough:.33,sheen:.1,nrm:.30,rep:1.35,fuzz:0,slub:.05,spec:1.15,gl:70,fib:'#efe3da',rim:.6,r:.0062,clear:.35},
  viscose:{rl:'#ff9a5a',abs:1,col:'#eae2d6',bg:'#3a170b',rough:.58,sheen:.35,nrm:.62,rep:1.15,fuzz:.25,slub:.1,spec:.6,gl:38,fib:'#e6c9a4',rim:.5,r:.0078,clear:.05},
  polyester:{rl:'#4fe3ff',abs:0,col:'#eef1f3',bg:'#032b34',rough:.46,sheen:.05,nrm:.75,rep:1.2,fuzz:0,slub:0,spec:.9,gl:90,fib:'#cfe4ee',rim:.75,r:.0076,clear:.12},
};

const VS=`attribute vec3 aT;attribute float aO;varying vec3 vN,vT,vV,vP;varying vec2 vU;varying float vO,vC;
#include <common>
float h31(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n31(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
uniform float uIrr,uShr;
void main(){vec3 p=position;vec3 n=normal,t=aT;
vC=0.;
#ifdef USE_INSTANCING
 vec4 w=instanceMatrix*vec4(p,1.);p=w.xyz;vC=(abs(instanceMatrix[3].x)<.01&&abs(instanceMatrix[3].y)<.01)?1.:0.;
#endif
#if defined(KNIT)||defined(SHELL)
 vec3 q=p*1.3;vec3 o=vec3(n31(q),n31(q+19.),n31(q+37.))-.5;p+=o*.11*uIrr;
#endif
#ifdef KNIT
 p+=n*(n31(vec3(p.xy*vec2(1.2,5.),3.))-.45)*.05*uIrr*(1.-uShr)-n*.013*uShr;
#endif
 vU=uv;vO=aO;vP=p;vec4 mv=modelViewMatrix*vec4(p,1.);vV=-mv.xyz;vN=normalMatrix*n;vT=normalMatrix*t;gl_Position=projectionMatrix*mv;}`;
const FS=`precision highp float;varying vec3 vN,vT,vV,vP;varying vec2 vU;varying float vO,vC;
uniform vec3 uCol,uBg,uK,uK2;uniform float uSpec,uGl,uRim,uFade,uF0,uF1,uMic,uDim,uEdge,uCut,uSem;
float hh(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float nn(vec2 x){vec2 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+1.),f.x),f.y);}
float np(vec2 x,float per){vec2 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);float y0=mod(i.y,per),y1=mod(i.y+1.,per);return mix(mix(hh(vec2(i.x,y0)),hh(vec2(i.x+1.,y0)),f.x),mix(hh(vec2(i.x,y1)),hh(vec2(i.x+1.,y1)),f.x),f.y);}
uniform vec4 uFib;uniform float uSpk;uniform vec3 uGain;
float relief(vec2 u){float N=uFib.x;float y=u.y*N+u.x*uFib.y;float a=np(vec2(u.x*uFib.z,y),N)*.6+np(vec2(u.x*uFib.z*1.7+9.,y*2.+3.),N*2.)*.4;
 a+=.35*np(vec2(u.x*11.,u.y*24.),24.)*step(.001,uSpk);
 vec2 g=vec2(u.x*3.4,u.y*9.),i=floor(g),f=fract(g)-.5;float r=hh(i+3.7);if(r<uSpk){vec2 o=(vec2(hh(i+1.3),hh(i+8.1))-.5)*.5;vec2 d=(f-o)*vec2(1.,1.)*(1.+r*9.);float q=length(d)+.22*np(u*vec2(46.,140.),140.);a+=2.6*smoothstep(.34,.16,q)*(.7+.5*np(u*vec2(70.,180.),180.));}return a;}
float bay(vec2 p){p=floor(p);return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
void main(){float fd=uFade;
#ifdef KNIT
 if(uEdge>0.)fd*=1.-smoothstep(.9,1.,max(abs(vP.x)/10.2,abs(vP.y)/7.8));if(vC>.5)fd*=1.-uCut;
#endif
 if(fd<.999&&bay(gl_FragCoord.xy)>=fd)discard;
 vec3 N=normalize(vN),V=normalize(vV),Tn=normalize(vT);if(dot(N,V)<0.)N=-N;float ao=vO;
#ifdef KNIT
 // волокна внутри нити: косые пряди
 float st=vU.y*26.+vU.x*17.;float a=nn(vec2(st,vU.x*5.)),b=nn(vec2(st*2.1+7.,vU.x*9.)),a2=nn(vec2(st+.35,vU.x*5.)),b2=nn(vec2(st*2.1+7.7,vU.x*9.));
 float g=(a2-a)*1.5+(b2-b)*.9;vec3 B=normalize(cross(N,Tn));N=normalize(N+B*g*uMic);ao*=mix(1.,.55+.6*(a*.65+b*.35),clamp(uMic,0.,1.));Tn=normalize(Tn+B*.35);
#else
 if(uFib.w>0.){float e=.006,r0=relief(vU),r1=relief(vU+vec2(e*3.,0.)),r2=relief(vU+vec2(0.,e));vec3 B=normalize(cross(Tn,N));N=normalize(N-(Tn*(r1-r0)*.75+B*(r2-r0))*uFib.w);ao*=.86+.16*r0;}
#endif
 float k=dot(N,uK),k2=dot(N,uK2);float d=max(0.,(k+.22)/1.22),d2=max(0.,(k2+.1)/1.1);
 vec3 H=normalize(uK+V),H2=normalize(uK2+V);float th=dot(Tn,H),s1=pow(sqrt(max(0.,1.-th*th)),uGl*2.)*pow(max(0.,dot(N,H)),uGl*.35)*max(0.,k+.1);
 float th2=dot(Tn,H2),s2=pow(sqrt(max(0.,1.-th2*th2)),uGl*2.)*pow(max(0.,dot(N,H2)),uGl*.3)*max(0.,k2+.1);
 float nv=max(0.,dot(N,V)),rim=pow(1.-nv,2.6);
 vec3 c=uCol*(.040*ao+mix(d*d,d*d*d,uSem*.5)*1.02*mix(ao,1.,d*.35)*vec3(1.,.945,.86)+d2*.22*ao*vec3(.74,.87,1.))+(s1*vec3(1.,.97,.93)+s2*.45*vec3(.75,.88,1.))*uSpec*ao+uCol*rim*uRim*ao*(.25+.75*max(d,d2));
 float z=length(vV),fg=smoothstep(uF0,uF1,z);c=mix(c*uDim,uBg,fg);
 gl_FragColor=vec4(c*uGain,1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`;

// Ключевые высоты кадра в мм: видно футболку, плетение, нить, волокно
export const STOPS=[{t:0,h:940},{t:.36,h:7.2},{t:.66,h:.78},{t:1,h:.066}];
function heightAt(t){const S=STOPS;let i=0;while(i<S.length-2&&t>S[i+1].t)i++;const a=S[i],b=S[i+1],u=cl((t-a.t)/(b.t-a.t)),e=mix(u,u*u*(3-2*u),.72);return Math.exp(mix(Math.log(a.h),Math.log(b.h),e))}
export const frameHeight=heightAt;

export class World{
  constructor(canvas,{lite=false}={}){this.canvas=canvas;this.lite=lite;
    const r=this.r=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance',logarithmicDepthBuffer:false});
    r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.12;r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.shadowMap.autoUpdate=false;
    this.sc=new T.Scene();this.bg=new T.Color('#0d0c0b');this.sc.background=this.bg;this.cam=new T.PerspectiveCamera(27,1,1,5000);
    this.s={t:0,fab:'cotton',solo:0,yaw:0,pitch:0,sx:0,sy:0,zoom:1,spin:0,beam:0,body:0,lx:0,ly:0,foc:0,wet:0,wr:0,heat:0,size:1,time:0,roll:0};
    this.cache={};this.K=new T.Vector3(-.42,.78,.46).normalize();this.K2=new T.Vector3(.86,-.12,.34).normalize();this.ready=this.load()}
  mat(defs,o={}){return new T.ShaderMaterial({defines:defs,vertexShader:VS,fragmentShader:FS,side:T.DoubleSide,uniforms:{uCol:{value:new T.Color('#eee')},uBg:{value:this.bg},uK:{value:new T.Vector3()},uK2:{value:new T.Vector3()},uSpec:{value:.3},uGl:{value:20},uRim:{value:.5},uFade:{value:1},uF0:{value:1e5},uF1:{value:2e5},uMic:{value:.7},uDim:{value:1},uIrr:{value:.3},uShr:{value:0},uEdge:{value:1},uCut:{value:0},uFib:{value:new T.Vector4(60,0,1,0)},uSpk:{value:0},uSem:{value:0},uGain:{value:new T.Vector3(1,1,1)},...o}})}
  async load(){const r=this.r,sc=this.sc;
    // студия: темная комната и мягкие полосы
    const st=new T.Scene();st.background=new T.Color(0x050505);const strip=(x,y,z,w,h,c,i)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);st.add(m)};
    strip(-3,1.6,1.6,1.1,4,'#fff0dc',5);strip(3.2,.2,.3,.5,4,'#bcd4f5',4);strip(0,3.4,.6,3,1,'#ffffff',2.2);strip(0,0,4.5,6,3,'#55504a',.25);
    const pm=new T.PMREMGenerator(r);this.env=pm.fromScene(st,.03).texture;pm.dispose();
    this.tile=this.bakeTile();
    const g=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync('assets/shirt.glb');
    const shirt=this.shirt=new T.Group();this.shirtMat=this.makeShirtMat();let body;
    g.scene.updateMatrixWorld(true);
    g.scene.traverse(o=>{if(!o.isMesh)return;const ge=o.geometry;for(const k of Object.keys(ge.attributes)){const a=ge.attributes[k],f=new Float32Array(a.count*a.itemSize);for(let i=0;i<a.count;i++)for(let j=0;j<a.itemSize;j++)f[i*a.itemSize+j]=a.getComponent(i,j);ge.setAttribute(k,new T.BufferAttribute(f,a.itemSize))}const c=ge.attributes.color;ge.setAttribute('aInfo',c);ge.deleteAttribute('color');ge.applyMatrix4(o.matrixWorld);ge.scale(1000,1000,1000);
      const isB=/collar/i.test(o.name);const m=new T.Mesh(ge,isB?this.makeShirtMat(true):this.shirtMat);if(isB)this.collarMat=m.material;m.castShadow=m.receiveShadow=true;m.userData.collar=isB;shirt.add(m);if(!isB)body=m});
    // точка входа: грудь, чуть левее середины
    const ray=new T.Raycaster(new T.Vector3(46,-255,600),new T.Vector3(0,0,-1));const hit=ray.intersectObject(body)[0];const P=hit.point.clone();
    const ge=body.geometry,uv=ge.attributes.uv,po=ge.attributes.position,f=hit.face,V=i=>new T.Vector3().fromBufferAttribute(po,i),W=i=>new T.Vector2().fromBufferAttribute(uv,i);
    const e1=V(f.b).sub(V(f.a)),e2=V(f.c).sub(V(f.a)),d1=W(f.b).sub(W(f.a)),d2=W(f.c).sub(W(f.a)),q=1/(d1.x*d2.y-d2.x*d1.y);
    const tu=e1.clone().multiplyScalar(d2.y*q).addScaledVector(e2,-d1.y*q).normalize(),n=hit.normal?hit.normal.clone():f.normal.clone();
    const X=tu.addScaledVector(n,-tu.dot(n)).normalize(),Y=new T.Vector3().crossVectors(n,X).normalize();
    this.Q=new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(X,Y,n));this.P=P;this.uvP=hit.uv.clone();shirt.position.copy(P).negate();shirt.position.addScaledVector(n,-KNIT.d-KNIT.R*.2);
    sc.add(shirt);this.center=new T.Vector3(0,-368,0).sub(P);
    // свет на футболку
    const key=this.key=new T.SpotLight('#ffe9cf',0,0,.34,.55,0);key.position.set(-900,820,1150).add(this.center);key.target.position.copy(this.center);key.castShadow=true;key.shadow.mapSize.setScalar(this.lite?1024:2048);key.shadow.camera.near=600;key.shadow.camera.far=2600;key.shadow.bias=-.0006;key.shadow.normalBias=1.6;key.shadow.radius=5;sc.add(key,key.target);
    const rim=this.rim=new T.DirectionalLight('#b9d2f2',0);rim.position.set(1100,260,-420);sc.add(rim);const back=this.back=new T.DirectionalLight('#ffe9d0',0);back.position.set(-700,700,-900);sc.add(back);
    // видимый луч и пылинки в нём: только на обложке
    const cone=this.cone=new T.Mesh(new T.CylinderGeometry(40,330,1750,48,1,true),new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{uA:{value:0}},vertexShader:'varying vec3 n,v;varying float y;void main(){y=uv.y;n=normalMatrix*normal;vec4 m=modelViewMatrix*vec4(position,1.);v=-m.xyz;gl_Position=projectionMatrix*m;}',fragmentShader:'varying vec3 n,v;varying float y;uniform float uA;void main(){float k=abs(dot(normalize(n),normalize(v)));gl_FragColor=vec4(vec3(1.,.86,.68)*pow(k,2.4)*uA*smoothstep(0.,.35,y)*smoothstep(1.,.7,y),1.);}'}));sc.add(cone);
    {const n=this.lite?60:130,p=new Float32Array(n*3),q=new Float32Array(n);for(let i=0;i<n;i++){const r=Math.sqrt((i*.618)%1)*300,a=i*2.4;p[i*3]=Math.cos(a)*r;p[i*3+1]=((i*.377)%1-.5)*1500;p[i*3+2]=Math.sin(a)*r;q[i]=(i*.731)%1}const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('q',new T.BufferAttribute(q,1));this.dust=new T.Points(g,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{uA:{value:0},uT:{value:0},uD:{value:1}},vertexShader:'attribute float q;uniform float uT,uD;varying float a;void main(){vec3 p=position+vec3(sin(uT*.21+q*40.),cos(uT*.17+q*70.),sin(uT*.13+q*90.))*34.;a=.35+.65*sin(uT*.6+q*60.)*.5+.3;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);gl_PointSize=(1.6+q*2.6)*uD;}',fragmentShader:'uniform float uA;varying float a;void main(){float d=length(gl_PointCoord-.5);gl_FragColor=vec4(vec3(1.,.9,.74)*smoothstep(.5,.0,d)*a*uA,1.);}'}));this.dust.frustumCulled=false;cone.add(this.dust)}
    // петли
    const patch=this.patch=new T.Group();patch.quaternion.copy(this.Q);sc.add(patch);const o=loopAt(Math.PI/2);this.o=new T.Vector3(o[0],o[1],o[2]+KNIT.R);
    this.su.uPQ.value.setFromMatrix4(new T.Matrix4().makeRotationFromQuaternion(this.Q.clone().invert()));this.su.uPO.value.copy(this.o);const ins=this.inner=new T.Group();ins.position.copy(this.o).negate();patch.add(ins);
    const nw=31,nr=33,km=this.knitMat=this.mat({KNIT:1}),M=new T.Matrix4(),hi=[],lo=[];
    for(let y=0;y<nr;y++)for(let x=0;x<nw;x++){const X=x-(nw>>1),Y=y-(nr>>1);(Math.abs(X)<=3&&Math.abs(Y)<=3?hi:lo).push([X,Y])}
    this.knit=new T.Group();for(const[L,g]of[[hi,this.lite?loopGeometry(32,12):loopGeometry(48,20)],[lo,this.lite?loopGeometry(16,6):loopGeometry(20,8)]]){const im=new T.InstancedMesh(g,km,L.length);L.forEach(([X,Y],i)=>im.setMatrixAt(i,M.makeTranslation(X*KNIT.w,Y*KNIT.c,0)));im.frustumCulled=false;this.knit.add(im)}ins.add(this.knit);
    const bk=this.backing=new T.Mesh(new T.PlaneGeometry(21,16),new T.MeshBasicMaterial({color:'#000'}));bk.position.z=-KNIT.d-KNIT.R*1.5;ins.add(bk);this.bunMat=this.mat({});this.shMat=this.mat({SHELL:1});this.heroMat=this.mat({},{uSem:{value:1}});this.sideMat=this.mat({});
    this.setFabric('cotton');this.shadowDirty=true;return this}
  // плитка трикотажа: нормали, снятые с тех же петель, что и вблизи. Поэтому стык не виден.
  bakeTile(){const S=this.lite?512:1024,n=8,rt=new T.WebGLRenderTarget(S,S,{generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter,magFilter:T.LinearFilter,samples:4});rt.texture.wrapS=rt.texture.wrapT=T.RepeatWrapping;rt.texture.anisotropy=Math.min(8,this.r.capabilities.getMaxAnisotropy());
    const s=new T.Scene();s.background=new T.Color().setRGB(.5,.5,.45,T.LinearSRGBColorSpace);const m=new T.ShaderMaterial({vertexShader:`attribute float aO;varying vec3 vN;varying float vO;varying vec2 vU;void main(){vN=normal;vO=aO;vU=uv;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}`,fragmentShader:`varying vec3 vN;varying float vO;varying vec2 vU;void main(){vec3 n=normalize(vN);n.z=abs(n.z);float s=sin(vU.y*70.+vU.x*46.)*.10;n.x+=s;gl_FragColor=vec4(normalize(n).xy*.5+.5,vO,1.);}`,side:T.DoubleSide});
    const im=new T.InstancedMesh(loopGeometry(24,10),m,(n+2)*(n+4));const M=new T.Matrix4();let k=0;for(let y=-2;y<n+2;y++)for(let x=-1;x<n+1;x++){M.makeTranslation(x*KNIT.w,y*KNIT.c,0);im.setMatrixAt(k++,M)}im.frustumCulled=false;s.add(im);
    const c=new T.OrthographicCamera(0,n*KNIT.w,n*KNIT.c,0,-5,5);const tm=this.r.toneMapping;this.r.toneMapping=T.NoToneMapping;this.r.setRenderTarget(rt);this.r.render(s,c);this.r.setRenderTarget(null);this.r.toneMapping=tm;this.tileN=n;im.geometry.dispose();m.dispose();return rt.texture}
  makeShirtMat(collar=false){const u=this.su=this.su||{uTile:{value:this.tile},uNr:{value:1},uRep:{value:new T.Vector2()},uOff:{value:new T.Vector2()},uHole:{value:0},uSlub:{value:0},uRough:{value:.9},uFuzz:{value:0},uFar:{value:1},uPQ:{value:new T.Matrix3()},uPO:{value:new T.Vector3()},uWet:{value:0},uAbs:{value:1},uWr:{value:0},uHeat:{value:0}};const ri={value:collar?1:0};
    const m=new T.MeshPhysicalMaterial({color:'#eee',roughness:.9,metalness:0,side:T.DoubleSide,envMap:this.env,envMapIntensity:.55,sheen:.5,sheenRoughness:.6,sheenColor:new T.Color('#fff')});
    m.onBeforeCompile=s=>{Object.assign(s.uniforms,u,{uRib:ri});
      s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec4 aInfo;varying vec4 vI;varying vec2 vQ;varying vec3 vW0,vO0;').replace('#include <begin_vertex>','#include <begin_vertex>\nvI=aInfo;vQ=uv;vO0=position;vW0=(modelMatrix*vec4(position,1.)).xyz;');
      s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
varying vec4 vI;varying vec2 vQ;varying vec3 vW0,vO0;uniform float uWet,uAbs,uWr,uHeat;float wm,bdh;vec2 bdn;uniform sampler2D uTile;uniform float uNr,uHole,uSlub,uFuzz,uRib,uFar;uniform vec2 uRep,uOff;uniform mat3 uPQ;uniform vec3 uPO;vec4 tl;float stc;
float hh(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float nn(vec2 x){vec2 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+1.),f.x),f.y);}
float fld(vec2 q,vec2 d,float f,float s){float w=nn(q*vec2(9.,7.)+s)*1.5+nn(q*23.+s)*.35;float a=abs(fract(dot(q,d)*f+w)-.5)*2.;float m=smoothstep(.34,.72,nn(q*vec2(8.,10.)+s*3.1));return pow(a,2.2)*m;}
float crs(vec2 q){return fld(q,vec2(.35,.94),8.5,2.)*.8+fld(q,vec2(.9,-.44),7.,11.)*.6+fld(q,vec2(-.55,.83),15.,23.)*.35;}
float bay2(vec2 p){p=floor(p);return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
vec3 pertb(vec3 N,vec3 P,vec2 uv,vec2 d){vec3 q0=dFdx(P),q1=dFdy(P);vec2 s0=dFdx(uv),s1=dFdy(uv);vec3 a=cross(q1,N),b=cross(N,q0);vec3 T=a*s0.x+b*s1.x,B=a*s0.y+b*s1.y;float D=max(dot(T,T),dot(B,B));float k=D==0.?0.:inversesqrt(D);return normalize(N+(T*d.x+B*d.y)*k);}`)
      .replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>
 if(uHole>0.&&uRib<.5){vec3 q=uPQ*vW0+uPO;if(abs(q.z)<8.){float e=1.-(1.-smoothstep(.86,.97,max(abs(q.x)/10.2,abs(q.y)/7.8)))*uHole;if(bay2(gl_FragCoord.xy)>=e)discard;}}`)
      .replace('#include <map_fragment>',`#include <map_fragment>
 tl=texture2D(uTile,vQ*uRep+uOff);float ao=vI.b;
 float sl=nn(vec2(vQ.x*14.,vQ.y*900.))*.6+nn(vec2(vQ.x*30.,vQ.y*2100.))*.4;
 diffuseColor.rgb*=mix(1.,.80+.42*sl,uSlub);
 diffuseColor.rgb*=mix(1.,.52+.62*tl.b,clamp(uNr,0.,1.)*.75);
 // строчка: две линии у низа и рукавов
 float hd=vI.r*60.,l=min(abs(hd-19.),abs(hd-23.5));stc=0.;if(uRib<.5&&vI.r<.9){float ds=step(.28,fract((vQ.x*.8+vQ.y)*330.));stc=(1.-smoothstep(.25,.9,l))*ds;diffuseColor.rgb*=1.-.34*(1.-smoothstep(.5,2.2,l));diffuseColor.rgb*=1.+stc*.35;}
 if(uRib>.5){float rk=1.-smoothstep(.5,2.2,fwidth(vQ.x*2600.));float rb=sin(vQ.x*2600.)*rk;diffuseColor.rgb*=.90+.10*rb;}
 // пот: расходится пятном от груди и подмышек либо стоит каплями
 wm=0.;bdh=0.;bdn=vec2(0.);
 if(uWet>.001){vec2 o=vO0.xy;float n=nn(o*.021)*.55+nn(o*.06)*.3;float d1=length((o-vec2(0.,-150.))/vec2(92.-.12*(o.y+150.)*-1.,205.)),d2=length((vec2(abs(o.x),o.y)-vec2(232.,-205.))/vec2(64.,120.));float q=min(d1,d2)+n*.55-.24;
  wm=smoothstep(uWet*1.06,uWet*1.06-.3,q)*uAbs;
  vec2 g=vQ*46.,i=floor(g),f=fract(g)-.5;float h=hh(i+2.3),rr=.12+.24*hh(i+7.1);f-=(vec2(hh(i+1.7),hh(i+4.9))-.5)*.5;float L=length(f);float on=step(h,.62)*step(q,.95)*step(hh(i+9.9),uWet*1.1)*(1.-uAbs);bdh=smoothstep(rr,rr*.72,L)*on;bdn=f/rr*bdh;
  diffuseColor.rgb*=mix(vec3(1.),vec3(.33,.34,.38),wm);diffuseColor.rgb*=1.-.28*bdh+.5*bdh*smoothstep(.25,.9,-(bdn.x+bdn.y));}
 if(uWr>.001)diffuseColor.rgb*=1.-.26*uWr*smoothstep(.35,1.1,crs(vQ));
 if(abs(uHeat)>.001){float n=nn(vO0.xy*.011)*.55+.45*smoothstep(-740.,-60.,vO0.y);vec3 hot=mix(vec3(.30,.01,.08),mix(vec3(.95,.16,.02),vec3(1.,.66,.14),smoothstep(.5,.95,n)),smoothstep(.12,.55,n)),cold=mix(vec3(.01,.05,.26),mix(vec3(.02,.26,.72),vec3(.28,.78,.95),smoothstep(.55,1.,n)),smoothstep(.12,.6,n));diffuseColor.rgb=mix(diffuseColor.rgb,uHeat>0.?hot:cold,abs(uHeat)*.86);}
 diffuseColor.rgb*=mix(.30,1.,smoothstep(0.,.95,ao));`)
      .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 {vec2 d=(tl.rg*2.-1.)*uNr*.9;if(uRib>.5)d=vec2(cos(vQ.x*2600.)*.55*(1.-smoothstep(.5,2.2,fwidth(vQ.x*2600.))),0.);
  // мелкая живая неровность полотна
  float e=.0035;vec2 q=vQ*vec2(46.,38.);float n0=nn(q)+.5*nn(q*2.3);vec2 gr=vec2(nn(q+vec2(.22,0.))+.5*nn((q+vec2(.22,0.))*2.3)-n0,nn(q+vec2(0.,.22))+.5*nn((q+vec2(0.,.22))*2.3)-n0);
  d-=gr*(.055+uSlub*.10);
  float hd=vI.r*60.;if(uRib<.5&&vI.r<.9){float l=min(abs(hd-19.),abs(hd-23.5));d+=vec2(.0,.35)*(smoothstep(2.4,.4,l))*sign(hd-21.2);}
  if(uWr>.001&&uRib<.5){float e2=.0022,c0=crs(vQ);d-=vec2(crs(vQ+vec2(e2,0.))-c0,crs(vQ+vec2(0.,e2))-c0)*uWr*3.4;}
  d-=bdn*1.5;
  normal=pertb(normal,-vViewPosition,vQ,-d);}`)
      .replace('#include <aomap_fragment>',`reflectedLight.indirectDiffuse*=smoothstep(0.,1.,vI.b);reflectedLight.indirectSpecular*=smoothstep(.1,1.,vI.b);
 {float f=pow(1.-saturate(dot(normal,normalize(vViewPosition))),2.2);reflectedLight.directDiffuse+=diffuseColor.rgb*f*uFuzz*(.10+.5*reflectedLight.directDiffuse)*nn(vQ*vec2(5200.,5200.));}`)};
    m.customProgramCacheKey=()=>'shirt'+(collar?1:0);return m}
  build(k){const F=FAB[k];if(!this.cache[k]){const q=this.lite;
      // соседние нити тоже из волокон: тонкая оболочка поверх трубок
      const sg0=bundleGeometry(k,{n:q?40:k==='silk'?96:80,ns:q?40:60,na:3,r:F.r*1.12,loose:Math.min(1.2,F.fuzz*.6),shell:1,span:Math.PI*2}),sh=new T.InstancedMesh(sg0,this.shMat,q?8:14);{let i=0;const M=new T.Matrix4();for(let y=-2;y<=2;y++)for(let x=-1;x<=1;x++)if((x||y)&&i<(q?8:14)&&(!q||Math.abs(y)<2))sh.setMatrixAt(i++,M.makeTranslation(x*KNIT.w,y*KNIT.c,0))}
      const b=new T.Mesh(bundleGeometry(k,{n:q?60:k==='silk'?130:96,ns:q?90:150,na:q?5:7,r:F.r,loose:Math.min(1.6,F.fuzz+.15)}),this.bunMat);
      const h=new T.Mesh(heroGeometry(k,{r:F.r,ns:k==='wool'?(q?800:1300):q?480:900,na:k==='wool'?(q?40:64):q?32:48,len:k==='wool'?22:30,sink:7.5,seed:3}),this.heroMat);
      const side=new T.Group(),sg=heroGeometry(k,{r:F.r,ns:q?150:240,na:q?20:28,len:44,seed:8});const put=(x,y,z,rz,ry)=>{const m=new T.Mesh(sg,this.sideMat);m.position.set(x,y,z).multiplyScalar(F.r);m.rotation.set(0,ry,rz);side.add(m)};
      put(6,3.4,-9,.95,.25);put(-7,-2.6,-13,-.62,-.3);put(1,-5,-19,.25,.35);
      const fz=F.fuzz?new T.Mesh(fuzzGeometry(k,{n:Math.round((q?140:330)*Math.min(1.6,F.fuzz)),r:F.r*.8,len:k==='wool'?1.5:.95}),this.knitFuzzMat||(this.knitFuzzMat=this.mat({}))):null;
      for(const m of[b,h,fz,sh])if(m)m.frustumCulled=false;side.traverse(m=>m.frustumCulled=false);this.cache[k]={b,h,side,fz,sh}}}
  setFabric(k){const F=FAB[k];this.s.fab=k;for(const m of[this.shirtMat,this.collarMat]){m.color.set(F.col);m.roughness=F.rough;m.sheen=F.sheen;m.sheenRoughness=.55;m.clearcoat=F.clear;m.clearcoatRoughness=.42;m.sheenColor.set(F.col)}
    const u=this.su,n=this.tileN;u.uNr.value=F.nrm*.55;u.uSlub.value=F.slub;u.uFuzz.value=F.fuzz*.6;u.uRep.value.set(1000/(n*KNIT.w)*F.rep,1000/(n*KNIT.c)*F.rep);
    // фаза плитки совпадает с петлёй, внутрь которой летим
    const ph=new T.Vector2(.25/n,(loopAt(Math.PI/2)[1]/KNIT.c)/n);u.uOff.value.set(ph.x-this.uvP.x*u.uRep.value.x,ph.y-this.uvP.y*u.uRep.value.y);
    this.build(k);
    if(this.cur){const c=this.cur;this.inner.remove(c.b,c.sh);if(c.fz)this.inner.remove(c.fz);this.patch.remove(c.h,c.side)}
    const c=this.cur=this.cache[k];this.inner.add(c.b,c.sh);if(c.fz)this.inner.add(c.fz);
    // волокно лежит вдоль нити на её верхней стороне
    const a=loopAt(Math.PI/2-.01),b=loopAt(Math.PI/2+.01);const ang=Math.atan2(b[1]-a[1],b[0]-a[0])+.30;c.h.rotation.order='ZYX';c.h.rotation.set(0,0,ang);c.h.position.set(0,0,F.r*1.25);c.side.rotation.set(0,0,ang);this.ang=ang;this.patch.add(c.h,c.side);
    for(const m of[this.shMat,this.knitMat,this.bunMat,this.heroMat,this.sideMat,this.knitFuzzMat])if(m){m.uniforms.uCol.value.set(F.fib).lerp(new T.Color(F.col),m===this.knitMat||m===this.knitFuzzMat||m===this.shMat?.65:.1);m.uniforms.uSpec.value=F.spec*(m===this.knitMat?.55:1);m.uniforms.uGl.value=F.gl*(m===this.knitMat?.5:1);m.uniforms.uRim.value=F.rim}
    this.shMat.uniforms.uIrr.value=this.knitMat.uniforms.uIrr.value=.45+F.slub*.9+(k==='silk'||k==='polyester'?-.25:0);{const R=REL[k];this.heroMat.uniforms.uFib.value.set(R[0],R[1],R[2],R[3]);this.heroMat.uniforms.uSpk.value=R[4];this.sideMat.uniforms.uFib.value.set(R[0],R[1],R[2],R[3]*.5);}this.bgT=new T.Color(F.bg)}
  resize(w,h,dpr){this.w=w;this.h=h;this.r.setPixelRatio(dpr);this.r.setSize(w,h,false);this.cam.aspect=w/h}
  // положение камеры из состояния
  draw(){const s=this.s,c=this.cam,t=s.t,asp=this.w/this.h;let h=heightAt(t);
    const F=FAB[s.fab],far=sm(300,20,h);// 1 вблизи
    // на узком экране футболка входит по ширине
    const fit=asp<.95?mix(Math.max(1,.95/asp*.86),mix(1.25,1.0,sm(.8,.07,h)),sm(500,8,h)):1;h*=fit/s.zoom;
    const fov=c.fov*Math.PI/180,D=h/2/Math.tan(fov/2);
    const Qf=this.Q,tiltW=sm(200,6,h)*(1-sm(.9,.09,h)),yw=sm(5,.5,h);
    const yaw=s.yaw+.42*tiltW-.30*yw*(1-s.solo),pit=s.pitch-.42*tiltW-.18*yw*(1-s.solo);
    const dir=new T.Vector3(Math.sin(yaw)*Math.cos(pit),-Math.sin(pit),Math.cos(yaw)*Math.cos(pit));
    // издалека смотрим прямо на футболку, вблизи по нормали ткани
    const q=new T.Quaternion().slerp(Qf,far);
    // вблизи волокна вращаем вокруг его оси
    const roll=mix(0,this.ang-(asp<.95?-1.2:-.20),sm(.8,.07,h)*1);const qr=new T.Quaternion().setFromAxisAngle(new T.Vector3(0,0,1),(roll+s.roll)*sm(1,.08,h));q.multiply(qr);
    dir.applyQuaternion(q);const up=new T.Vector3(0,1,0).applyQuaternion(q);
    const tg=this.center.clone().multiplyScalar(Math.pow(sm(14,880,heightAt(t)),1.25)*(1));if(s.body)tg.y+=s.body;
    const end=sm(3,.1,h);tg.addScaledVector(new T.Vector3(0,0,F.r*1.25).applyQuaternion(Qf),end);
    c.position.copy(tg).addScaledVector(dir,D);c.up.copy(up);c.lookAt(tg);
    const closeR=h<30;c.near=Math.max(D*.06,closeR?D-3*h-.6:D*.1);c.near=Math.max(c.near,D*.04);c.far=h>30?D+2200:D+Math.max(h*14,1.5);if(h<1)c.far=D+Math.max(.9,h*9);
    c.setViewOffset(this.w,this.h,-s.sx*this.w,-s.sy*this.h,this.w,this.h);c.updateProjectionMatrix();c.updateMatrixWorld();
    // что видно
    const kin=sm(30,9.5,h),yin=sm(1.9,1.05,h),hin=sm(.55,.28,h);
    const hh=heightAt(t),kA=sm(10.2,8.2,hh),kB=sm(8.6,7.6,hh);this.su.uHole.value=kB;this.shirt.visible=hh>7.25;this.knit.visible=kA>.01&&h>.11;this.knitMat.uniforms.uFade.value=kA;this.backing.visible=kB>.98&&this.knit.visible;this.backing.material.color.set(F.fib).multiplyScalar(.055);this.knitMat.uniforms.uEdge.value=1;this.knitMat.uniforms.uCut.value=yin;
    const cu=this.cur;if(cu.fz){cu.fz.visible=this.knit.visible;this.knitFuzzMat.uniforms.uFade.value=kA*.9}
    const shf=sm(2.6,1.3,h);cu.sh.visible=shf>.01&&h>.11&&s.solo<.5;this.shMat.uniforms.uFade.value=shf;this.knitMat.uniforms.uShr.value=shf;cu.b.visible=yin>.01&&!(s.solo>.99);this.bunMat.uniforms.uFade.value=yin*(1-s.solo);cu.h.visible=hin>.01;cu.h.rotation.x=s.spin;this.heroMat.uniforms.uFade.value=hin;cu.side.visible=s.solo>.01;this.sideMat.uniforms.uFade.value=s.solo;
    if(s.solo>.5)this.knit.visible=this.backing.visible=false,cu.fz&&(cu.fz.visible=false);
    const fog=(m,a,b,d)=>{m.uniforms.uF0.value=a;m.uniforms.uF1.value=b;m.uniforms.uDim.value=d};
    fog(this.knitMat,D+h*.9+.25,D+h*4+1.6,mix(1,.5,sm(1,.25,h)));if(cu.fz)fog(this.knitFuzzMat,D+h*.9+.25,D+h*4+1.6,mix(1,.3,sm(1,.25,h)));fog(this.shMat,D+h*.9+.25,D+h*4+1.6,mix(1,.5,sm(1,.25,h)));fog(this.bunMat,D+.03+h*.45,D+.12+h*1.7,mix(1,.34,sm(.3,.08,h)));fog(this.heroMat,D+h*3,D+h*6,1);fog(this.sideMat,D+h*.6,D+h*4.2,.42);
    const V=c.matrixWorldInverse;for(const m of[this.shMat,this.knitMat,this.bunMat,this.heroMat,this.sideMat,this.knitFuzzMat])if(m){const ql=m===this.heroMat||m===this.sideMat||h<1;
      const k=new T.Vector3(-.54,.49,.69).lerp(this.K,sm(5,1.5,h)).normalize(),k2=this.K2.clone();if(s.solo>0&&ql){/* свет стоит на месте, крутится волокно */m.uniforms.uK.value.copy(k);m.uniforms.uK2.value.copy(k2)}else{k.transformDirection(V);k2.transformDirection(V);const e=sm(1.2,.12,h);m.uniforms.uK.value.copy(k).lerp(this.K,e).normalize();m.uniforms.uK2.value.copy(k2).lerp(this.K2,e).normalize()}}
    {const e=sm(5,2,h),g=this.gain||GAIN[s.fab];for(const m of[this.knitMat,this.knitFuzzMat])if(m)m.uniforms.uGain.value.set(mix(g[0],1,e),mix(g[1],1,e),mix(g[2],1,e))}
    // футболка: луч
    const b=s.beam;this.key.intensity=4.1*b;this.rim.color.set(F.rl);this.rim.intensity=(s.fab==='cotton'?1.7:3)*(.25+.75*b);this.back.intensity=1.1*(.3+.7*b);for(const m of[this.shirtMat,this.collarMat])m.envMapIntensity=.05+.26*b;
    {const u=this.su;u.uWet.value=s.wet;u.uWr.value=s.wr;u.uHeat.value=s.heat;u.uAbs.value=F.abs;this.shirt.scale.setScalar(s.size);
     const K=this.key,C=this.center,f=s.foc;K.position.set(-900-s.lx*260,820,1150).add(C);K.target.position.set(s.lx*190,60-s.ly*230,0).multiplyScalar(f).add(C);K.target.updateMatrixWorld();K.angle=mix(.34,.155,f);K.penumbra=mix(.55,.9,f);this.key.intensity*=1-f*.38;this.rim.intensity*=1+f*.5;if(f>0)for(const m of[this.shirtMat,this.collarMat])m.envMapIntensity*=1-f*.55;
     const k=[s.lx,s.ly,f,s.size].map(x=>x.toFixed(3)).join();if(k!==this.lk){this.lk=k;this.shadowDirty=true}
     this.cone.visible=f>.01&&this.shirt.visible;if(this.cone.visible){const d=K.target.position.clone().sub(K.position);this.cone.position.copy(K.position).addScaledVector(d,.56);this.cone.quaternion.setFromUnitVectors(new T.Vector3(0,-1,0),d.normalize());this.cone.material.uniforms.uA.value=.12*f*b;this.dust.material.uniforms.uA.value=.5*f*b;this.dust.material.uniforms.uT.value=s.time;this.dust.material.uniforms.uD.value=this.r.getPixelRatio()}}
    if(this.shadowDirty){this.r.shadowMap.needsUpdate=true;this.shadowDirty=false}
    this.r.render(this.sc,c);this.frameH=h;return h}
  // точка на волокне -> экран
  project(x,ang,out){const F=FAB[this.s.fab],ax=axis(this.s.fab,3),c=ax(x),c0=ax(0),v=new T.Vector3(x*2*F.r,(Math.cos(ang)+c[0]-c0[0])*F.r,(Math.sin(ang)+c[1]-c0[1])*F.r);const m=this.cur.h;m.updateWorldMatrix(true,false);const n=new T.Vector3(0,Math.cos(ang),Math.sin(ang)).transformDirection(m.matrixWorld);v.applyMatrix4(m.matrixWorld);const fr=n.dot(this.cam.position.clone().sub(v).normalize());v.project(this.cam);out.x=(v.x*.5+.5)*this.w;out.y=(-v.y*.5+.5)*this.h;out.front=fr;return out}
}
