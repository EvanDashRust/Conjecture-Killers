"use strict";
const ck=(x,m)=>{if(!x)throw Error(m||"check")},G=n=>Array.from({length:n},()=>new Set());function add(g,a,b){ck(a!==b&&!g[a].has(b));g[a].add(b);g[b].add(a)}
function cycles(g){const out=[];for(let s=0;s<g.length;s++){function dfs(v,p,S){for(const w of g[v])if(w===s&&p.length>=3&&p[1]<p.at(-1))out.push(p.slice());else if(w>s&&!S.has(w)){S.add(w);p.push(w);dfs(w,p,S);p.pop();S.delete(w)}}dfs(s,[s],new Set([s]))}return out}
function valid(g,p){ck(new Set(p).size===p.length);for(let i=0;i<p.length;i++)ck(g[p[i]].has(p[(i+1)%p.length]),"not skeleton cycle")}
let fixtures=0,local=0,full=0,internal=0,replayed=0;
for(let mask=0;mask<8;mask++)for(let seed=0;seed<8;seed++){
let q=3,n=12,split=Array.from({length:q},(_,i)=>(mask>>i)&1),rho=q+split.reduce((a,b)=>a+b,0),sk=G(n+rho),arm=[],B=Array(n);
for(let i=0;i<q;i++){let a=4*i,b=a+1,c=a+2,d=a+3;for(let v=a;v<=d;v++)B[v]=i;add(sk,a,b);add(sk,a,c);add(sk,b,d);if(seed&1)add(sk,c,d)}
let next=n;for(let i=0;i<q;i++){let j=(i+1)%q,x=next++,y=split[i]?next++:x;for(let [v,z] of [[4*i+2,x],[4*i+3,x],[4*j,y],[4*j+1,y]]){add(sk,v,z);arm.push([v,z])}if(x!==y)add(sk,x,y)}
let selected=uniq([(seed+mask)%arm.length,(seed*5+mask*3+4)%arm.length]),base=sk.length,g=G(base+4*selected.length);function uniq(a){return [...new Set(a)]}
for(let i=0;i<base;i++)for(let j of sk[i])if(i<j&&!selected.some(k=>{let [a,b]=arm[k];return a===i&&b===j||b===i&&a===j}))add(g,i,j);
let poles=[];
for(let k=0;k<selected.length;k++){let [a,b]=arm[selected[k]],p=base+4*k,r=p+1,x=p+2,y=p+3;for(let [u,v] of [[a,p],[p,x],[p,y],[r,x],[r,y],[x,y],[r,b]])add(g,u,v);poles.push({a,b,p,r,x,y})}
for(let C of cycles(g)){let old=C.filter(v=>v<base);if(!old.length){let group=Math.floor((C[0]-base)/4);ck(C.every(v=>Math.floor((v-base)/4)===group));internal++;continue}
valid(sk,old);let gain=0;for(let P of poles){let count=C.filter(v=>v>=P.p&&v<=P.y).length;if(count){ck(count===3||count===4);ck(C.includes(P.a)&&C.includes(P.b));gain+=count;}}
ck(C.length-old.length===gain);let bands=new Set(old.filter(v=>v<n).map(v=>B[v]));ck(bands.size===1||bands.size===q);if(bands.size===1)local++;else full++;replayed++}fixtures++}
let ranges=0,restore=0,safety=0;
for(let D=8;D<=256;D*=2)for(let l=0;l<D/2;l++)for(let g=0;g<Math.min(15,D-2);g++){let amin=2*l,amax=amin+2;if(2*g+4+amax<2*D){for(let eps=0;eps<=1;eps++)for(let x of [-l,g])for(let y of [-l,g])for(let a of [amin,amax]){let c=2*D+x+y-2*eps+4+a;ck(c>2*D&&c<4*D);ranges++}}}
for(let q=4;q<=50;q++)for(let AL=0;AL<q;AL++)for(let EL=0;EL<6;EL++){let l=3,u=2*q+20,EU=5,H=8,rho=Math.max(q,l+EL+AL);if(rho>2*q||rho>u-EU)continue;ck(u-l>=H-1);for(let unused of [0,AL]){let shiftMin=rho-EL-unused,shiftMax=rho+EU-unused;ck(shiftMin>=l&&shiftMax<=u);restore++}}
// actual interval ratio test at local side: forbidden if signed surplus pays r+2
for(let l=1;l<100;l++)for(let r=0;r<80;r++){let u=2*l+r+2,x=l+r+2,y=u+r+2;let d=1;while(d<x)d*=2;ck(d<=y);safety++}
console.log(JSON.stringify({fixtures,local,full,internal,replayed,ranges,restore,safety,status:"PASS",scope:"physical arm-pole replacement plus local annuli, unused-block and bank safety arithmetic; not dyadic-free minima"}));