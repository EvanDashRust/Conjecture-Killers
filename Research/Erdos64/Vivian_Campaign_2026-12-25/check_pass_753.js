// Pass 753: exact cyclic record-family dichotomy and gap-completeness controls.
"use strict";const ok=(x,m)=>{if(!x)throw Error(m)};
let seed=753;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return(seed>>>8)%n};
const dyadic=x=>x>=4&&(x&(x-1))===0;
const coords=(E,j)=>new Set(E.map(p=>p[j]));
function succeeds(E){const q=E.length;for(const[a,b]of E[0]){
 let S=new Set([b]);for(let i=1;i<q;i++){const N=new Set;for(const[x,y]of E[i])if([...S].some(v=>v!==x))N.add(y);S=N}
 if([...S].some(v=>v!==a))return true;
 }return false}
let fam=0,blocked=0,rigid=0,gap=0,doublings=0,orient=0,palettes=0;
function check(E){
 if(E.some(e=>coords(e,0).size<2||coords(e,1).size<2))return;
 fam++;if(succeeds(E))return;blocked++;
 for(let i=0;i<E.length;i++){
  const P=E[i],N=E[(i+1)%E.length];
  ok(P.length===2&&coords(P,0).size===2&&coords(P,1).size===2,"binary pair");
  ok([...coords(P,1)].every(x=>coords(N,0).has(x)),"aligned");
  for(let a=0;a<3;a++)for(let b=0;b<3;b++){
   const X=E.slice();X[i]=[[a,b]];
   ok(succeeds(X)===!P.some(p=>p[0]===a&&p[1]===b),"single-record rigidity");rigid++;
  }
 }
}
const all=[];for(let mask=1;mask<16;mask++){const E=[];for(let i=0;i<4;i++)if((mask>>i)&1)E.push([i>>1,i%2]);if(coords(E,0).size>=2&&coords(E,1).size>=2)all.push(E)}
for(let q=2;q<=6;q++){let E=[];function rec(i){if(i===q){check(E);return}for(const F of all){E.push(F);rec(i+1);E.pop()}}rec(0)}
for(let z=0;z<7000;z++){const q=2+rnd(5),E=[];for(let i=0;i<q;i++){let F=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(rnd(3)===0)F.push([a,b]);E.push(F)}check(E)}
function complete(g){let u=0;for(const x of g.slice().sort((a,b)=>a-b)){if(x>u+1)return false;u+=x}return true}
function solve(g,H){
 const s=g.reduce((a,b)=>a+b,0),q=g.length;
 ok(complete(g),"complete gaps");gap++;
 const r=H%(s/2),dp=new Map([[0,[]]]);
 for(let i=0;i<q;i++)for(const [a,B] of [...dp]){if(a+g[i]<=r&&!dp.has(a+g[i]))dp.set(a+g[i],[...B,i])}
 ok(dp.has(r),"orientation subset");const E=new Set(dp.get(r)),b=E.size,forward=g.findIndex((_,i)=>!E.has(i));ok(forward>=0,"forward available");
 const d=g.map((v,i)=>(E.has(i)?s-v:v)+(i===forward?b*s:0));
 const k=g.map((_,i)=>(i===q-1?1:0)-(E.has(i)?1:0)+(i===forward?b:0));
 const sum=d.reduce((a,b)=>a+b,0);ok(k.reduce((a,b)=>a+b,0)===1&&(sum+2*H)%s===0,"net shift and price");
 let D=4;while(D<sum+2*H+s)D*=2;const M=(D-sum-2*H)/s;ok(M>=1&&Number.isInteger(M)&&dyadic(D),"long price");
 for(const long of [0,q-1]){const vals=d.slice();vals[long]+=M*s;ok(vals.reduce((a,b)=>a+b,0)+2*H===D,"same total two layouts");orient++}
}
for(let z=0;z<1200;z++){
 let g=[2,1,4,1],h=Array.from({length:4},()=>1+rnd(12));
 for(let j=0;j<6;j++){
  solve(g,h.reduce((a,b)=>a+b,0));palettes++;
  if(rnd(3)===0){const i=rnd(h.length);h[i]=Math.max(1,h[i]-1)}
  else {const s=g.reduce((a,b)=>a+b,0);g.push(s);h=h.map(x=>Math.max(1,x-1));h.push(h[0]);doublings++}
 }
}
console.log(JSON.stringify({fam,blocked,rigid,gap,doublings,orient,palettes,scope:"finite pair-family, gap and arithmetic controls; not a dyadic-free graph census"}));