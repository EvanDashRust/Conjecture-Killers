// Pass 610: independent finite algebra and component deletion controls.
function pop(x){let c=0;while(x){x&=x-1;c++}return c}
function rank(rows,n){rows=rows.slice();let r=0;for(let i=0;i<n;i++){let j=r;while(j<rows.length&&!(rows[j]&(1<<i)))j++;if(j===rows.length)continue;[rows[j],rows[r]]=[rows[r],rows[j]];for(let k=r+1;k<rows.length;k++)if(rows[k]&(1<<i))rows[k]^=rows[r];r++}return r}
function data(q){let n=q.length,pos=[];q.forEach((v,i)=>pos[v]=i);let A=Array(n).fill(0);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(pos[i]>pos[j]){A[i]|=1<<j;A[j]|=1<<i}return A}
function H(A,S){return A.map((a,i)=>S&(1<<i)?(a&S)|((1^(pop(a&S)&1))<<i):0)}
function comp(q,da=-1,db=-1){let n=q.length,P=[],Q=[];for(let i=0;i<n;i++)if(i!==da&&i!==db)P.push(i);for(let i of q)if(i!==da&&i!==db)Q.push(i);let par=Array.from({length:n},(_,i)=>i);function find(i){while(par[i]!==i){par[i]=par[par[i]];i=par[i]}return i}function join(a,b){par[find(a)]=find(b)}for(let i=0;i<Q.length;i+=2)join(Q[i],Q[i+1]);for(let i=1;i<P.length;i+=2)join(P[i],P[(i+1)%P.length]);return new Set(P.map(find)).size}
let checks=0,paired=0,modPairs=0,maxBreaks=0,deletion=0,fail=0;
for(let n=1;n<=8;n++){
 let q=Array.from({length:n},(_,i)=>i),S=(1<<n)-1;
 function rec(k){
  if(k===n){
   let A=data(q),B=H(A,S),r=rank(B,n),breaks=0;
   for(let j=0;j<n-1;j++){let v=B[q[j]]^B[q[j+1]],cnt=pop((v^(v>>1))&((1<<(n-1))-1));if(cnt>2)throw Error("diff");checks++;}
   for(let i=0;i<n-1;i++)if(B[i]!==B[i+1]&&(B[i]^B[i+1])!==S)breaks++;
   if(breaks>2*r)throw Error("rank");maxBreaks=Math.max(maxBreaks,breaks);
   let pools={},pairs=[];
   for(let i=0;i<n;i++){let c=Math.min(B[i],B[i]^S);if(pools[c]!==undefined){let j=pools[c];delete pools[c];pairs.push([i,j,B[i]!==B[j]]);}else pools[c]=i;}
   if(pairs.filter(x=>x[2]).length%2)pairs.splice(pairs.findIndex(x=>x[2]),1);
   let T=0;for(let [i,j,c] of pairs){T|=(1<<i)|(1<<j);if(c)modPairs++;}
   if(rank(H(A,T),n)!==pop(T)||pop(T)<n-2*r-3)throw Error("pair");paired++;
   if(n%2===0&&n>=4){let c=comp(q);if(c>1){deletion++;let ok=false;for(let i=0;i<n&&!ok;i++)for(let j=i+1;j<n;j++)if(comp(q,i,j)<c){ok=true;break;}if(!ok)fail++;}}
   return
  }
  for(let j=k;j<n;j++){[q[k],q[j]]=[q[j],q[k]];rec(k+1);[q[k],q[j]]=[q[j],q[k]]}
 }
 rec(0)
}
console.log(JSON.stringify({checks,paired,modPairs,maxBreaks,deletion,fail}));
const q=[0,6,5,7,3,2,1,4];let decreasesAdjacent=false,decreasesAny=false,c=comp(q);
for(let i=0;i<q.length;i++){
 if(comp(q,i,(i+1)%q.length)<c||comp(q,q[i],q[(i+1)%q.length])<c)decreasesAdjacent=true;
 for(let j=i+1;j<q.length;j++)if(comp(q,i,j)<c)decreasesAny=true;
}
if(c!==2||decreasesAdjacent||!decreasesAny)throw Error("adjacency countercontrol");
console.log(JSON.stringify({q,c,decreasesAdjacent,decreasesAny}));
let seed=991;
function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
let tested=0,bad=[];
for(let n of [10,12,16,24,32,48,64]){
 for(let t=0;t<1000;t++){
  let p=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){let j=rnd(i+1);[p[i],p[j]]=[p[j],p[i]]}
  let c=comp(p);if(c<=1)continue;tested++;let found=false;
  for(let i=0;i<n&&!found;i++)for(let j=i+1;j<n;j++)if(comp(p,i,j)<c){found=true;break}
  if(!found){bad.push({n,c,p});break}
 }
}
console.log(JSON.stringify({tested,bad}));
