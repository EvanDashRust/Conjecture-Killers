// Pass 822 exact arithmetic control of three-coordinate fractional subset rounding.
// Abstract pole prices and orders only: they are not asserted realizable dyadic-free blocks.
let seed=822;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,s){if(!x)throw Error(s)}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a||1n}
function q(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),lt=(a,b)=>a[0]*b[1]<b[0]*a[1],eq=(a,b)=>a[0]*b[1]===b[0]*a[1];
const Z=q(0),O=q(1);
function direction(cols){
 let A=Array.from({length:3},(_,j)=>cols.map(c=>q(c[j]))),piv=[],row=0;
 for(let j=0;j<4&&row<3;j++){let i=A.findIndex((r,i)=>i>=row&&r[j][0]!==0n);if(i<0)continue;[A[i],A[row]]=[A[row],A[i]];let e=A[row][j];A[row]=A[row].map(x=>div(x,e));for(let k=0;k<3;k++)if(k!==row){let m=A[k][j];A[k]=A[k].map((x,c)=>sub(x,mul(m,A[row][c])))}piv.push(j);row++;}
 let free=[0,1,2,3].find(j=>!piv.includes(j)),h=Array(4).fill(Z);h[free]=O;
 for(let i=0;i<piv.length;i++)h[piv[i]]=neg(A[i][free]);
 for(let j=0;j<3;j++)ok(eq(cols.reduce((s,c,i)=>add(s,mul(q(c[j]),h[i])),Z),Z),"nonzero kernel coordinate");
 return h;
}

let T={partitions:0,roundingMoves:0,uniqueScaleTests:0,forcedAlignment:0,missingSmallerWitness:0,twoPieceRings:0,twoPieceVariants:0,duplicateSuppression:0,cycleChecks:0};
function powers(S){return [...S].filter(x=>x>=4&&Number.isInteger(Math.log2(x)))}
function sum(t){let out=new Set([0]);for(let M of t){let S=new Set;for(let x of out)for(let y of M)S.add(x+y);out=S;}return out;}
for(let trial=0;trial<1200;trial++){
 let n=8+rng(50),menus=[],cols=[],A=0,B=0,ha=0,hb=0,smallQ=trial%3===0;
 for(let i=0;i<n;i++){let a=(smallQ&&i===0)?1:3+rng(60),b=(smallQ&&i===0)?1:2*a+2+rng(7),M=a===b?[a]:[a,a+1,b];if(trial%4===0)M=Array.from({length:b-a+1},(_,j)=>a+j);menus.push(M);cols.push([a,b,smallQ&&i===0?0:1]);A+=a;B+=b;ha=Math.max(ha,a);hb=Math.max(hb,b)}
 let x=Array(n).fill(q(1,2)),fractional=Array.from({length:n},(_,i)=>i);
 while(fractional.length>3){let inds=fractional.splice(0,4),h=direction(inds.map(i=>cols[i])),step=null;
  for(let j=0;j<4;j++)if(h[j][0]!==0n){let z=lt(Z,h[j])?div(sub(O,x[inds[j]]),h[j]):div(neg(x[inds[j]]),h[j]);if(step===null||lt(z,step))step=z}
  for(let j=0;j<4;j++){let i=inds[j];x[i]=add(x[i],mul(step,h[j]));ok(!lt(x[i],Z)&&!lt(O,x[i]),"outside unit box");if(!eq(x[i],Z)&&!eq(x[i],O))fractional.push(i);}T.roundingMoves++;
 }
 let J=[],L=[],sums=[0,0,0],total=[A,B,n-(smallQ?1:0)];
 for(let i=0;i<n;i++)if(!lt(x[i],q(1,2))){J.push(menus[i]);for(let k=0;k<3;k++)sums[k]+=cols[i][k]}else L.push(menus[i]);
 for(let k=0;k<3;k++){let M=[ha,hb,1][k];ok(Math.abs(2*sums[k]-total[k])<=3*M,"balanced rounding")}
 ok(sums[2]>=2&&total[2]-sums[2]>=2,"legal subrings");
 for(let D=4;D<A;D*=2)if(A>D+3*ha&&B<4*D-3*hb){
   let U=sum(J),V=sum(L);ok(powers(U).every(x=>x===D)&&powers(V).every(x=>x===D),"unique exponent");
   if(U.has(D)&&V.has(D)){T.forcedAlignment++;ok(U.has(D)&&V.has(D),"sum 2D attained");}else T.missingSmallerWitness++;
   T.uniqueScaleTests++;
 }
 T.partitions++;
}
function paths(n,es,a,b){let A=Array.from({length:n},()=>[]);es.forEach(([u,v])=>{A[u].push(v);A[v].push(u)});let seen=new Set([a]),S=new Set;function dfs(u,l){if(u===b){S.add(l);return}for(let v of A[u])if(!seen.has(v)){seen.add(v);dfs(v,l+1);seen.delete(v)}}dfs(a,0);return S}
function cycles(n,es){let A=Array.from({length:n},()=>[]);es.forEach(([u,v])=>{A[u].push(v);A[v].push(u)});let S=new Set;for(let s=0;s<n;s++){let seen=new Set([s]);function dfs(u,l){for(let v of A[u])if(v===s&&l>=2){S.add(l+1);T.cycleChecks++}else if(v>s&&!seen.has(v)){seen.add(v);dfs(v,l+1);seen.delete(v)}}dfs(s,0)}return S}
for(let trial=0;trial<140;trial++){
 let ns=[3+rng(4),3+rng(4)],E=[],ports=[],n=0;
 for(let k=0;k<2;k++){let vs=Array.from({length:ns[k]},()=>n++),es=[];for(let j=0;j<vs.length;j++)es.push([vs[j],vs[(j+1)%vs.length]]);if(vs.length>=4&&rng(2))es.push([vs[0],vs[2]]);
  E.push(es);ports.push(rng(2)?[vs[0],vs[1]]:[vs[0],vs[2]])}
 let I=new Set([...cycles(n,E[0]),...cycles(n,E[1])]),M=[paths(n,E[0],...ports[0]),paths(n,E[1],...ports[1])];
 for(let c=0;c<=2;c++){
  let par=Array.from({length:n},(_,i)=>i),join=[];function root(x){while(par[x]!==x)x=par[x];return x}
  let links=[[ports[0][1],ports[1][0]],[ports[1][1],ports[0][0]]];for(let i=0;i<2;i++){let [a,b]=links[i];if(i<c)par[root(a)]=root(b);else join.push([a,b])}
  let lab=[...new Set(par.map((_,i)=>root(i)))],mp=new Map(lab.map((x,i)=>[x,i])),set=new Set,es=[];
  for(let [u,v] of [...E.flat(),...join]){u=mp.get(root(u));v=mp.get(root(v));let key=[Math.min(u,v),Math.max(u,v)].join(":");if(set.has(key)){T.duplicateSuppression++;continue}set.add(key);es.push([u,v]);}
  let got=cycles(lab.length,es),expect=new Set(I);for(let a of M[0])for(let b of M[1]){let L=a+b+2-c;if(L>=3)expect.add(L)}
  ok(got.size===expect.size&&[...got].every(x=>expect.has(x)),"actual two-piece spectrum");T.twoPieceVariants++;
 }
 T.twoPieceRings++;
}
console.log(JSON.stringify(T));