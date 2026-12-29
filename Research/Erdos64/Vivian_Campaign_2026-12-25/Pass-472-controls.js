// Pass 472 flow, toll, marked-arc and cover controls.
// Synthetic logical graphs only, no physical/Lean claims.
const ck=(x,m)=>{if(!x)throw Error(m)},rng=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n};
let seed=472,graphs=0,links=0,tolls=0,subarcs=0,distances=0,frac=0,bridges=0,cuts=0,cover=0;
const range=n=>Array.from({length:n},(_,i)=>i),key=(a,b)=>a<b?a+":"+b:b+":"+a,src=x=>x<2,snk=x=>x===2||x===3;
function adj(n,E){let a=Array.from({length:n},()=>[]);for(let e of E){a[e.a].push([e.b,e]);a[e.b].push([e.a,e])}return a}
function comps(a,ban=[],omit=null){let S=new Set(ban),C=[];for(let s=0;s<a.length;s++)if(!S.has(s)){let P=[s];S.add(s);for(let i=0;i<P.length;i++)for(let [v,e]of a[P[i]])if(e!==omit&&!S.has(v)){S.add(v);P.push(v)}C.push(P)}return C}
function paths(a,s,t,bans=[]){let out=[];function rec(u,P,d,p,b,F){if(u===t){out.push({P,d,p,b,F});return}for(let [v,e]of a[u])if(!P.includes(v)&&!bans.includes(v))rec(v,[...P,v],d+e.d,p+e.p,b+e.c,[...F,e])}if(!bans.includes(s)&&!bans.includes(t))rec(s,[s],0,0,0,[]);return out}
function allLinks(a){let L=[];for(let [u,v]of [[2,3],[3,2]])for(let P of paths(a,0,u,[1,v]))for(let Q of paths(a,1,v,P.P))L.push({P,Q,d:P.d+Q.d,p:P.p+Q.p,b:P.b+Q.b});return L}
function network(n,E,scale){
 let S=2*n,T=S+1,N=T+1,a=Array.from({length:N},()=>[]);
 function add(u,v,cap,c){let x={v,cap,c},y={v:u,cap:0,c:-c};x.rev=y;y.rev=x;a[u].push(x);a[v].push(y)}
 for(let v=0;v<n;v++){add(2*v,2*v+1,scale===1?1:(src(v)||snk(v)?3:2),0);if(src(v))add(S,2*v,3*scale,0);if(snk(v))add(2*v+1,T,3*scale,0)}
 for(let e of E)for(let [u,v]of [[e.a,e.b],[e.b,e.a]])if(!snk(u)&&!src(v))add(2*u+1,2*v,3*scale,e.c);
 let f=0,cost=0;
 while(f<2*scale){let d=Array(N).fill(Infinity),pr=Array(N);d[S]=0;for(let k=0;k<N-1;k++){let change=false;for(let u=0;u<N;u++)if(d[u]<Infinity)for(let x of a[u])if(x.cap>0&&d[u]+x.c<d[x.v]){d[x.v]=d[u]+x.c;pr[x.v]=x;change=true}if(!change)break;}if(!pr[T])break;let b=2*scale-f;for(let v=T;v!==S;v=pr[v].rev.v)b=Math.min(b,pr[v].cap);for(let v=T;v!==S;v=pr[v].rev.v){let x=pr[v];x.cap-=b;x.rev.cap+=b}f+=b;cost+=b*d[T]}
 let pi=Array(N).fill(0);
 for(let k=0;k<N;k++){let change=false;for(let u=0;u<N;u++)for(let x of a[u])if(x.cap>0&&pi[u]+x.c<pi[x.v]){pi[x.v]=pi[u]+x.c;change=true}if(!change)break;ck(k<N-1,"negative residual cycle")}
 const y=range(n).map(v=>Math.max(0,pi[2*v+1]-pi[2*v]));
 return {f,cost,pi,y,S,T};
}
function decompose(n,E){let edges=new Map(E.map(e=>[key(e.a,e.b),e])),out=[];while(edges.size){let e=edges.values().next().value,walk=[e.a],x=e.a;while(true){let f=[...edges.values()].find(z=>z.a===x||z.b===x);ck(f,"odd edge set");edges.delete(key(f.a,f.b));x=f.a===x?f.b:f.a;let i=walk.indexOf(x);if(i>=0){out.push(walk.slice(i).concat(x));walk=walk.slice(0,i+1);if(walk.length===1&&![...edges.values()].some(z=>z.a===x||z.b===x))break;}else walk.push(x)}}return out}
for(let test=0;test<10000;test++){
 let n=5+rng(4),E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if((i===0&&j===1)||(i===2&&j===3)||rng(100)<50){let d=rng(3)?1:2+rng(5),p=d===1?1:2*d+rng(7);E.push({a:i,b:j,d,p,c:d===1?1:0})}
 let R=adj(n,E);if(range(n).some(i=>range(n).some(j=>i!==j&&comps(R,[i,j]).length!==1)))continue;
 let F=E.filter(e=>!["0:1","2:3"].includes(key(e.a,e.b))),a=adj(n,F),L=allLinks(a);ck(L.length,"missing linkage");
 for(let h of F)if(comps(a,[],h).length>1){ck(!L.some(z=>z.P.F.includes(h)||z.Q.F.includes(h)),"bridge used");bridges++}
 for(let v=0;v<n;v++){let C=comps(a,[v]);if(C.length>1){ck(C.length===2&&!src(v)&&!snk(v),"cutvertex shores");for(let X of C)ck(X.filter(src).length===1&&X.filter(snk).length===1,"marked shores");for(let z of L){for(let p of [z.P,z.Q])ck(C.some(X=>X.includes(p.P[0])&&X.includes(p.P.at(-1))),"cutvertex crossing")}cuts++}}
 if(range(n).some(v=>comps(a,[v]).length!==1)||F.some(h=>comps(a,[],h).length>1))continue;
 let M=Math.min(...L.map(z=>z.d)),t=Math.max(...L.map(z=>z.p)),w=t-M,m=Math.min(...L.map(z=>z.b)),bmax=Math.max(...L.map(z=>z.b)),D=t-m;
 ck(D<=7*w,"bare price error");
 let A=network(n,F,1);ck(A.f===2&&A.cost===m,"integral min cost");
 ck(2*(A.pi[A.T]-A.pi[A.S])-A.y.reduce((s,y)=>s+y,0)===m,"dual equality");
 ck(A.y.slice(4).reduce((s,y)=>s+y,0)<=3*(bmax-m),"internal toll sum");tolls++;
 let B=network(n,F,3);ck(B.f===6,"fractional capacity feasibility");frac++;
 const height=v=>A.pi[2*v+(src(v)?1:0)];
 for(let s=0;s<n;s++)for(let v=s+1;v<n;v++){let d=Math.min(...paths(a,s,v).map(p=>p.F.length));ck(Math.abs(height(s)-height(v))<=d+11*D,"distance potential");distances++}
 for(let z of L){let present=new Set([...z.P.P,...z.Q.P]);ck(A.y.reduce((s,y,i)=>s+(present.has(i)?0:y),0)<=z.b-m,"unused tolls");for(let P of [z.P,z.Q])for(let i=0;i<P.P.length;i++)for(let j=i+1;j<P.P.length;j++){let b=P.F.slice(i,j).reduce((s,e)=>s+e.c,0),dh=height(P.P[j])-height(P.P[i]);ck(b-D<=dh&&dh<=b+3*D,"rail rise");subarcs++;}links++}
 // Exact symmetric-difference cover for a sample cycle and separators.
 const pe=paths(a,0,1).sort((x,y)=>x.F.length-y.F.length)[0],pg=paths(a,2,3).sort((x,y)=>x.F.length-y.F.length)[0],conn=new Set([...pe.P,...pg.P]);
 for(let rep=0;rep<3;rep++){
  let v=rng(n),C=paths(R,v,(v+1)%n).filter(p=>p.P.length>2);if(!C.length)continue;
  let cp=C[rng(C.length)],back=R[cp.P.at(-1)].find(([x])=>x===v);if(!back)continue;
  let CE=[...cp.F,back[1]],X=new Map();function toggle(e){let k=key(e.a,e.b);if(X.has(k))X.delete(k);else X.set(k,e)}
  for(let e of CE){if(key(e.a,e.b)==="0:1"){for(let f of pe.F)toggle(f)}else if(key(e.a,e.b)==="2:3"){for(let f of pg.F)toggle(f)}else toggle(e)}
  let cycles=decompose(n,[...X.values()]),Z=range(n).filter(()=>rng(3)===0);
  for(let H of comps(a,Z).filter(C=>C.every(v=>!conn.has(v)))){
    let HZ=new Set([...H,...Z]),contrib=cycles.filter(C=>C.slice(1).some((v,i)=>HZ.has(v)&&HZ.has(C[i])&&(H.includes(v)||H.includes(C[i]))));
    ck(contrib.length<=3*Z.length+1,"cycle cover count");
    for(let e of CE)if(HZ.has(e.a)&&HZ.has(e.b)&&(H.includes(e.a)||H.includes(e.b)))ck(X.has(key(e.a,e.b)),"interior edge preserved");cover++
  }
 }
 graphs++;
}
console.log(JSON.stringify({graphs,links,tolls,subarcs,distances,frac,bridges,cuts,cover,seed}));
