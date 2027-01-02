// Тихий звук без файлов: поле, станок, вода, шорох. Включается только после нажатия.
let C,M,cur=null,on=false;
const noise=()=>{const b=C.createBuffer(1,C.sampleRate*4,C.sampleRate),d=b.getChannelData(0);let l=0;for(let i=0;i<d.length;i++){const w=Math.random()*2-1;l=(l+.03*w)/1.03;d[i]=l*3.2*.7+w*.06}const s=C.createBufferSource();s.buffer=b;s.loop=true;return s};
const flt=(t,f,q=.7)=>{const n=C.createBiquadFilter();n.type=t;n.frequency.value=f;n.Q.value=q;return n};
function make(k){const g=C.createGain();g.gain.value=0;g.connect(M);const N=[],T=[];const src=noise();N.push(src);
  const lfo=(p,f,a)=>{const o=C.createOscillator(),v=C.createGain();o.frequency.value=f;v.gain.value=a;o.connect(v).connect(p);o.start();N.push(o)};
  if(k==='field'){const a=flt('bandpass',520,.5);src.connect(a).connect(g);lfo(a.frequency,.09,260);lfo(a.frequency,.23,120)}
  if(k==='room'){const a=flt('lowpass',180);src.connect(a).connect(g)}
  if(k==='water'){const a=flt('bandpass',900,1.2),b=flt('bandpass',2300,2);src.connect(a).connect(g);src.connect(b).connect(g);lfo(a.frequency,.7,380);lfo(b.frequency,1.3,700)}
  if(k==='rustle'){const a=flt('highpass',2600),v=C.createGain();v.gain.value=.25;src.connect(a).connect(v).connect(g);lfo(v.gain,.31,.22);lfo(v.gain,1.7,.1)}
  if(k==='loom'){const a=flt('lowpass',240);src.connect(a).connect(g);const hit=()=>{const t=C.currentTime;for(const[d,f]of[[0,140],[.21,210]]){const o=C.createOscillator(),v=C.createGain();o.type='triangle';o.frequency.setValueAtTime(f,t+d);o.frequency.exponentialRampToValueAtTime(f*.5,t+d+.07);v.gain.setValueAtTime(.0001,t+d);v.gain.linearRampToValueAtTime(.35,t+d+.004);v.gain.exponentialRampToValueAtTime(.0001,t+d+.11);o.connect(v).connect(g);o.start(t+d);o.stop(t+d+.13)}};hit();T.push(setInterval(hit,620))}
  src.start();return{k,g,N,T}}
const stop=o=>{if(!o)return;o.g.gain.setTargetAtTime(0,C.currentTime,.35);setTimeout(()=>{o.N.forEach(n=>{try{n.stop()}catch(e){}});o.T.forEach(clearInterval);o.g.disconnect()},1600)};
let want='room';
export const sound={get on(){return on},
  start(){const A=window.AudioContext||window.webkitAudioContext;if(!A)return;if(!C){C=new A();M=C.createGain();M.gain.value=.16;M.connect(C.destination)}C.resume();on=true;cur&&stop(cur);cur=null;this.set(want)},
  stop(){on=false;if(C){stop(cur);cur=null}},
  set(k){want=k;if(!on||cur?.k===k)return;stop(cur);cur=make(k);cur.g.gain.setTargetAtTime(.8,C.currentTime,.9)},
  tick(f=520){if(!on)return;const t=C.currentTime,o=C.createOscillator(),v=C.createGain();o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(f*.6,t+.06);v.gain.setValueAtTime(.0001,t);v.gain.linearRampToValueAtTime(.3,t+.004);v.gain.exponentialRampToValueAtTime(.0001,t+.09);o.connect(v).connect(M);o.start(t);o.stop(t+.1)}};
document.addEventListener('visibilitychange',()=>{if(C)document.hidden?C.suspend():on&&C.resume()});
