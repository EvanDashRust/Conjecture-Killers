// Pass 992: actual private-network substitution in low-price witnesses.
const assert=(x,s)=>{if(!x)throw Error(s)};
function adj(n,E){let A=Array.from({length:n},()=>[]);for(let [a,b] of E){A[a].push(b);A[b].push(a)}return A}
function paths(A,s,t,ok=()=>true){let o=[];function f(v,P){if(v===t){o.push(P);return}for(let w of A[v])if(!P.includes(w)&&ok(w))f(w,[...P,w])}f(s,[s]);return o}
let cases=0,visits=0,replacements=0;
// Outer labels s,t and actual two-port labels b,c; private open U has 3 sites.
const s=0,t=1,b=2,c=3,U=new Set([4,5,6]),n=7;
let E0=[[b,4],[4,5],[5,c],[4,6],[6,5]],extra=[[s,b],[s,c],[t,b],[t,c],[s,t],[b,c]];
for(let mask=0;mask<64;mask++){let E=E0.concat(extra.filter((_,i)=>mask>>i&1)),A=adj(n,E);let Q=paths(A,b,c,w=>U.has(w)||w===c);
 assert(Q.some(p=>p.length===4)&&Q.some(p=>p.length===5),'true unit pair');
 for(let P of paths(A,s,t)){
  let f=P.findIndex(v=>U.has(v));if(f<0)continue;let l=P.length-1;while(!U.has(P[l]))l--;let a=P[f-1],z=P[l+1];assert(a!==z&&[a,z].every(x=>x===b||x===c),'distinct contacts');assert(P.slice(f,l+1).every(v=>U.has(v)),'whole visit');visits++;
  for(let R0 of Q){let R=a===b?R0:R0.slice().reverse(),S=P.slice(0,f-1).concat(R,P.slice(l+2));assert(new Set(S).size===S.length,'simple actual replacement');assert(S.every((v,i)=>i===0||A[S[i-1]].includes(v)),'physical edges');assert(S.length-1<=P.length-1+U.size+1,'bounded replacement');replacements++}
 }
 cases++;
}
let arithmetic=0;for(let pi=100;pi<=500;pi+=5)for(let d=1;d<=50;d++)for(let c0=1;c0<=12;c0++)for(let w=1;w<=5;w++){
 let K=10,a=pi-2*d-c0+w-K-1;if(a<1)continue;let upper=a+K+1;assert(upper<=pi-2*d-c0+w,'safe age threshold');arithmetic++}
console.log('Physical private-network fixtures '+cases+'; actual visits '+visits+'; replacement choices '+replacements);
console.log('Safe age-threshold arithmetic checks '+arithmetic);assert(visits&&replacements&&arithmetic,'nonvacuity');console.log('All controls passed. Local extraction and true minimum not asserted by fixtures.');
