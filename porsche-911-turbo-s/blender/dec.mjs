import {MeshoptDecoder as MD} from '../site0/m/meshopt_decoder.module.js'; import fs from 'fs';
const j=JSON.parse(fs.readFileSync('../site0/m/car.json')), buf=new Uint8Array(Buffer.from(JSON.parse(fs.readFileSync('../site0/m/geo.json')),'base64')); await MD.ready;
const out=[],meta=[];let off=0;const put=a=>{const b=Buffer.from(a.buffer,a.byteOffset,a.byteLength);out.push(b);const o=off;off+=b.length;return o};
for(const p of j.parts){const P=new Uint8Array(p.nv*8),N=new Uint8Array(p.nv*4),I=new Uint8Array(p.ni*4),S=q=>buf.subarray(q[0],q[0]+q[1]);MD.decodeVertexBuffer(P,p.nv,8,S(p.a));MD.decodeVertexBuffer(N,p.nv,4,S(p.b));MD.decodeIndexBuffer(I,p.ni,4,S(p.c));meta.push({m:p.m,p:p.p,nv:p.nv,ni:p.ni,P:put(P),N:put(N),I:put(I)})}
fs.writeFileSync('geo.bin',Buffer.concat(out));fs.writeFileSync('geo.meta.json',JSON.stringify({q:j.q,hinge:j.hinge,parts:meta}));console.log(off,j.hinge,Object.keys(j))
