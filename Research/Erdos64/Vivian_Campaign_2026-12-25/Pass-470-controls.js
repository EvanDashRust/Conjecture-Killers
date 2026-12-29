// Pass 470 arithmetic/physical controls; Node or V8, no dependencies.
const check=(x,m)=>{if(!x)throw Error(m)};
const pow2=x=>x>=4&&(x&(x-1))===0;
const range=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i);
const uniq=a=>[...new Set(a)].sort((x,y)=>x-y);
const plus=(a,b)=>uniq(a.flatMap(x=>b.map(y=>x+y)));
const gap=a=>Math.max(1,...a.slice(1).map((x,i)=>x-a[i]));
const has=(a,l,u)=>range(l,u).every(x=>a.includes(x));
let seed=470; const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let absorb=0, forbid=0, hex=0, bound=0, fork=0, pathcheck=0;
for(let t=0;t<25000;t++){
 const k=1+rnd(5),f=k>1?rnd(2):0,eps=f?0:rnd(2),r=k+1-f+eps;
 const others=Array.from({length:k-1},()=>{const d=1+rnd(7),p=2*d+2+rnd(13);return uniq([d,p,...range(d+1,p-1).filter(()=>rnd(3)===0)])});
 const G=Math.max(1,...others.map(gap)),l=1+rnd(20),u=l+G-1+rnd(10),s=u-2*l;
 let A=range(l,u),L=l+r,U=u+r+eps;
 for(const B of others){A=plus(A,B);L+=B[0];U+=B.at(-1)}
 A=plus(A,range(r,r+eps));check(has(A,L,U),"gap absorption");
 check(U-2*L===s-r+eps+others.reduce((v,B)=>v+B.at(-1)-2*B[0],0),"signed charge");
 absorb++;
 if(!A.some(pow2)){check(U-2*L<=-3,"strict cycle interval");check(s<=-k-f,"wide interval surplus");forbid++}
}
for(let q=1;q<=64;q++)for(let M=3;M<=64;M++){
 const H=M*q,P=2**Math.ceil(Math.log2(256*H)),Kt=Math.floor(P+M/2),D=2*P;
 check(D-4>Kt,"giant scale"); 
 for(let k=1;k<=3;k++)for(let f=0;f<=(k>1?1:0);f++)for(let eps=0;eps<=(f?0:1);eps++){
   if(k>3-f)continue; const r=k+1-f+eps;
   for(let b=r;b<=r+q*(2-f)/2;b++){
     check(D+1+b<=2*D&&2*D-1+b>=2*D,"hex cycle closes at 2D");hex++
   }
 }
}
function adj(n,edges){const a=Array.from({length:n},()=>[]);for(const [u,v,w=1]of edges){a[u].push([v,w]);a[v].push([u,w])}return a}
function paths(a,s,t){const p=[];function rec(u,vis,w){if(u===t){p.push([vis,w]);return}for(const [v,c]of a[u])if(!vis.includes(v))rec(v,[...vis,v],w+c)}rec(s,[s],0);return p}
const he=range(0,5).map(i=>[i,(i+1)%6]);he.push([0,2]);const ha=adj(6,he);
check(JSON.stringify(uniq(paths(ha,1,4).map(v=>v[1])))===JSON.stringify([3,4]),"hex return");
const link1=paths(ha,3,1),link2=paths(ha,5,4);const totals=uniq(link1.flatMap(([a,w])=>link2.filter(([b])=>!b.some(x=>a.includes(x))).map(([,v])=>v+w)));
check(totals.includes(3)&&totals.includes(4),"simultaneous hex linkage");
for(let t=0;t<300;t++){
 const n=3+rnd(6),E=range(0,n-1).map(i=>[i,(i+1)%n,1+rnd(13)]);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(!E.some(([a,b])=>(i===a&&j===b)||(i===b&&j===a))&&rnd(4)===0)E.push([i,j,1+rnd(13)]);
 const a=adj(n,E); let M=0,R=0;
 for(const [u,v,w]of E)for(const [P,c]of paths(a,u,v))if(P.length>2){M=Math.max(M,P.length);R=Math.max(R,c+w)}
 for(let s=0;s<n;s++)for(let t=s+1;t<n;t++){
   const all=paths(a,s,t);all.sort((a,b)=>a[0].length-b[0].length);const L=all[0][0];check(L.length-1<=Math.floor(M/2),"short logical route");
   const Q=all.reduce((x,y)=>x[1]>y[1]?x:y), hits=L.filter(v=>Q[0].includes(v)), covered=new Set();
   for(let j=1;j<hits.length;j++){let x=Q[0].indexOf(hits[j-1]),y=Q[0].indexOf(hits[j]);for(let z=Math.min(x,y);z<Math.max(x,y);z++)covered.add(z)}
   check(covered.size===Q[0].length-1,"span cover");
   check(Q[1]<=(L.length-1)*R,"max route price");pathcheck++;
 }
}
for(let t=0;t<10000;t++){
 const b=1+rnd(32),D=16*(b+1+rnd(128)),etaD=D/16,Q=16*b;
 const scores=Array.from({length:b},()=>rnd(D)+1);
 if(scores.reduce((a,b)=>a+b,0)<14*D/16)continue;
 const x=scores.map(v=>Math.max(0,v-1)), keep=x.filter(v=>v*Q>=D);
 check(keep.reduce((a,b)=>a+b,0)>=12*D/16,"weighted deficit");fork++;
}
console.log(JSON.stringify({absorb,forbid,hex,hexLinkageTotals:totals,pathcheck,fork,seed}));
