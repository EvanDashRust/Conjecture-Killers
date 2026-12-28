/* Pass338: exact-certified laminar T-cut packing and tree-corridor controls. */
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m||"assertion")};
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
let seed=3380645;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/2**32*n)};
const gcd=(a,b)=>{while(b){let t=a%b;a=b;b=t}return a};
const lcm=(a,b)=>a/gcd(a,b)*b;
function cycleValues(n,E){let adj=Array.from({length:n},()=>[]);E.forEach((e,i)=>{adj[e.x].push([e.y,i]);adj[e.y].push([e.x,i])});let values=[];
 for(let a=0;a<n;a++){function dfs(x,S,em,v){for(let [y,i] of adj[x])if(!(em>>i&1)){
  if(y===a){if(em)values.push(v+E[i].s)}
  else if(y>a&&!(S>>y&1))dfs(y,S|1<<y,em|1<<i,v+E[i].s)
 }}dfs(a,1<<a,0,0)}
 return values}
function paths(n,E,s,t){let out=[];function dfs(x,V,M,score){if(x===t){out.push({M,score});return}for(let i=0;i<E.length;i++){let e=E[i],y=e.x===x?e.y:e.y===x?e.x:-1;if(y>=0&&!(V>>y&1))dfs(y,V|1<<y,M|1<<i,score+e.s)}}dfs(s,1<<s,0,0);return out}
function connected(n,E,V){if(!V)return false;let x=0;while(!(V>>x&1))x++;let todo=[x],seen=1<<x;while(todo.length){let u=todo.pop();for(let e of E){let v=e.x===u?e.y:e.y===u?e.x:-1;if(v>=0&&(V>>v&1)&&!(seen>>v&1)){seen|=1<<v;todo.push(v)}}}return seen===V}
function threeConn(n,E){let all=(1<<n)-1;if(!connected(n,E,all))return false;for(let i=0;i<n;i++){if(!connected(n,E,all^(1<<i)))return false;for(let j=i+1;j<n;j++)if(!connected(n,E,all^(1<<i)^(1<<j)))return false}return true}
function cuts(n,E,T,root){let out=[];for(let S=1;S<1<<n;S++)if(!(S>>root&1)&&pop(S&T)%2){let cross=[];for(let i=0;i<E.length;i++)if(((S>>E[i].x)^(S>>E[i].y))&1)cross.push(i);out.push({S,cross})}return out}
// Float simplex only proposes a solution. Exact rational capacities and optimum are verified independently.
function simplex(C,E,caps){let r=E.length,m=C.length,cols=m+r+1,tab=Array.from({length:r+1},()=>new Float64Array(cols)),basis=[];
 for(let i=0;i<r;i++){tab[i][m+i]=1;tab[i][cols-1]=caps[i];basis.push(m+i)}
 for(let j=0;j<m;j++){tab[r][j]=-1;for(let i of C[j].cross)tab[i][j]=1}
 let steps=0;
 while(true){let a=-1;for(let j=0;j<cols-1;j++)if(tab[r][j]<-1e-9){a=j;break}if(a<0)break;
  let p=-1,v=Infinity;for(let i=0;i<r;i++)if(tab[i][a]>1e-9){let q=tab[i][cols-1]/tab[i][a];if(q<v-1e-8||Math.abs(q-v)<=1e-8&&(p<0||basis[i]<basis[p])){p=i;v=q}}
  if(p<0||steps++>10000)return null;
  let z=tab[p][a];for(let j=0;j<cols;j++)tab[p][j]/=z;
  for(let i=0;i<=r;i++)if(i!==p){let f=tab[i][a];if(Math.abs(f)>1e-12)for(let j=0;j<cols;j++)tab[i][j]-=f*tab[p][j]}
  basis[p]=a;
 }
 let out=Array(m).fill(0);for(let i=0;i<r;i++)if(basis[i]<m)out[basis[i]]=tab[i][cols-1];return out
}
function rationalize(x){let denom=1n,fr=[];for(let v of x){if(Math.abs(v)<1e-8){fr.push([0n,1n]);continue}let p=null;for(let d=1;d<=10000;d++){let a=Math.round(v*d);if(Math.abs(a/d-v)<1e-8){p=[BigInt(a),BigInt(d)];break}}if(!p)return null;fr.push(p);denom=lcm(denom,p[1]);if(denom>1000000000000n)return null}
 return {denom,y:fr.map(([a,d])=>a*(denom/d))}
}
function certify(C,E,caps,A,den,y){let loads=E.map(()=>0n),total=0n;for(let j=0;j<C.length;j++){let q=y[j];if(q<0n)return null;if(q>0n){total+=q;for(let i of C[j].cross)loads[i]+=q}}
 if(total!==BigInt(A)*den||loads.some((x,i)=>x>BigInt(caps[i])*den))return null;
 return loads;
}
function uncross(n,C,T,old){let y=old.slice(),idx=new Map(C.map((c,i)=>[c.S,i])),steps=0;
 restart:while(true){let support=C.map((_,j)=>j).filter(j=>y[j]>0n);
 for(let i of support)for(let j of support){if(i>=j)continue;let S=C[i].S,U=C[j].S,I=S&U;
  if(!I||I===S||I===U)continue;
  let X,Y;if(pop(I&T)%2){X=I;Y=S|U}else{X=S&~U;Y=U&~S}
  assert(idx.has(X)&&idx.has(Y));let d=y[i]<y[j]?y[i]:y[j];y[i]-=d;y[j]-=d;y[idx.get(X)]+=d;y[idx.get(Y)]+=d;
  assert(++steps<100000,"uncross termination guard");continue restart;
 }
 break;
 }
 return {y,steps};
}
function derive(n,E,s,t,den,y,C,scaled=false){
 let marker=E.length-1,caps=E.map(e=>Math.abs(e.s)),heavy=E.map((e,i)=>i!==marker&&e.s>0?i:-1).filter(i=>i>=0),A=heavy.reduce((a,i)=>a+E[i].s,0),Fmask=heavy.reduce((a,i)=>a|1<<i,0),T=0;
 heavy.forEach(i=>{let e=E[i];T^=1<<e.x|1<<e.y});
 let loads=certify(C,E,caps,A,den,y);assert(loads,"exact dual certificate");let S=C.map((c,i)=>({...c,y:y[i]})).filter(x=>x.y>0n);
 for(let x of S)assert(x.cross.filter(i=>Fmask>>i&1).length===1,"tight heavy cut");
 for(let f of heavy)assert(loads[f]===BigInt(caps[f])*den);
 for(let a of S)for(let b of S)assert(!(a.S&b.S)||(a.S&b.S)===a.S||(a.S&b.S)===b.S,"laminar");
 let cheap=new Map(),good=[],slack=0n,Y=0n;
 for(let c of S){let f=c.cross.find(i=>Fmask>>i&1);if(c.cross.includes(marker)){Y+=c.y;if(c.cross.length===3){assert(!cheap.has(f),"two cheap marker cuts on f");cheap.set(f,c)}}
  else if(c.cross.length===3)good.push(c);
  slack+=c.y*BigInt(c.cross.length-3);
 }
 let b=E.filter((e,i)=>i!==marker&&e.s<0).length;
 assert(2n*BigInt(A)*den<=BigInt(E.reduce((sum,e,i)=>i!==marker&&e.s<0?sum-e.s:sum,0))*den+Y,"dual marker budget");
 let bareCapacity=E.reduce((sum,e,i)=>i!==marker&&e.s<0?sum+BigInt(-e.s)*den-loads[i]:sum,0n);
 let bareCost=E.reduce((sum,e,i)=>i!==marker&&e.s<0?sum-e.s:sum,0);
 let markerCost=Math.abs(E[marker].s);
 assert(BigInt(bareCost+markerCost-2*A)*den===bareCapacity+BigInt(markerCost)*den-Y+slack,"exact dual slack");
 // Distance induced by all cuts; heavy edges own disjoint sets of tree cuts.
 let dist=(u,v)=>S.reduce((a,c)=>(((c.S>>u)^(c.S>>v))&1)?a+c.y:a,0n);
 let L=dist(s,t);assert(L===Y&&L<=BigInt(markerCost)*den);
 let cutLayers=0,laminarRegions=0;
 for(let f of heavy){
  let e=E[f],chain=good.filter(c=>c.cross.includes(f)).map(c=>(c.S>>e.x&1)?c.S:((1<<n)-1)^c.S).sort((a,b)=>pop(a)-pop(b));
  for(let i=1;i<chain.length;i++){
   assert((chain[i]&chain[i-1])===chain[i-1],"oriented f chain");
   let V=chain[i]^chain[i-1];if(V&(1<<s|1<<t))continue;
   let cut=E.map((x,j)=>(((V>>x.x)^(V>>x.y))&1)?j:-1).filter(j=>j>=0);
   assert(cut.length>=3&&cut.length<=4&&!cut.some(j=>j===marker||Fmask>>j&1)&&connected(n,E.slice(0,-1),V),"private layer");cutLayers++;
  }
 }
 const regions=[];
 for(let a of good){let children=good.filter(b=>b.S!==a.S&&(b.S&a.S)===b.S&&!good.some(c=>c.S!==a.S&&c.S!==b.S&&(b.S&c.S)===b.S&&(c.S&a.S)===c.S));if(children.length<=1){let V=a.S^(children[0]?.S??0);assert(V&&regions.every(w=>!(w&V)));regions.push(V)}}
 assert(regions.length>=Math.ceil(good.length/2));
 for(let V of regions)if(!(V&(1<<s|1<<t))){let cut=E.map((x,j)=>(((V>>x.x)^(V>>x.y))&1)?j:-1).filter(j=>j>=0);assert(cut.length<=6&&cut.filter(j=>Fmask>>j&1).length<=2);laminarRegions++}
 let pathChecks=0,maxCalibrations=0,positiveCalibration=0;
 if(!scaled){
 const old=E.slice(0,-1),P=paths(n,old,s,t),D=Math.max(...P.map(p=>p.score));
 assert(markerCost===Math.max(0,D));
 if(D>=0)assert(Y===BigInt(D)*den);
 for(let p of P){
  let Q=Fmask^p.M^(1<<marker),cost=0,edgeSlack=0n,cutSlack=0n;
  for(let i=0;i<E.length;i++)if(Q>>i&1){cost+=caps[i];edgeSlack+=BigInt(caps[i])*den-loads[i]}
  let missed=0n;
  for(let c of S){let count=c.cross.filter(i=>Q>>i&1).length;assert(count%2===1);cutSlack+=BigInt(count-1)*c.y;
   if(c.cross.includes(marker)){let f=c.cross.find(i=>Fmask>>i&1);if(!(p.M>>f&1))missed+=c.y}
  }
  let gap=BigInt(markerCost-p.score)*den;assert(BigInt(cost-A)*den===gap&&edgeSlack+cutSlack===gap&&2n*missed<=gap);
  if(D>=0&&p.score===D){assert(gap===0n);maxCalibrations++;positiveCalibration+=D>0?1:0}
  pathChecks++;
 }
 }
 return {support:S.length,cheap:cheap.size,good:good.length,cutLayers,laminarRegions,pathChecks,maxCalibrations,positiveCalibration,den:den.toString()};
}
let receipt={proposed:0,accepted:0,failed:0,uncrossings:0,supportCuts:0,cheapCuts:0,goodCuts:0,cutLayers:0,laminarRegions:0,pathChecks:0,maxCalibrations:0,positiveCalibration:0,scaledChecks:0,scaledTight:0,largestDenominator:0,gapThreeChecks:0};
for(let trial=0;trial<20000&&receipt.accepted<220;trial++){
 let n=4+rnd(5),G=[];for(let x=0;x<n;x++)for(let y=x+1;y<n;y++)if(rnd(100)<(n<=5?80:60))G.push({x,y,s:-1});
 if(!threeConn(n,G))continue;
 let at=rnd(G.length),mark=G[at],E=G.filter((_,i)=>i!==at).map(e=>({...e,s:rnd(100)<18?1+rnd(3):-1}));
 let f=E.filter(e=>e.s>0).length;if(!f||cycleValues(n,E).some(v=>v>=0))continue;
 let A=E.filter(e=>e.s>0).reduce((a,e)=>a+e.s,0),T=0;
 E.forEach(e=>{if(e.s>0)T^=1<<e.x|1<<e.y});
 let D=Math.max(...paths(n,E,mark.x,mark.y).map(p=>p.score)),M=Math.max(0,D),full=E.concat({...mark,s:-M}),C=cuts(n,full,T,mark.x),caps=full.map(e=>Math.abs(e.s));
 receipt.proposed++;
 let v=simplex(C,full,caps),r=v&&rationalize(v);
 if(!r||!certify(C,full,caps,A,r.denom,r.y)){receipt.failed++;continue}
 let u=uncross(n,C,T,r.y),q=derive(n,full,mark.x,mark.y,r.denom,u.y,C);
 receipt.accepted++;receipt.uncrossings+=u.steps;receipt.supportCuts+=q.support;receipt.cheapCuts+=q.cheap;receipt.goodCuts+=q.good;receipt.cutLayers+=q.cutLayers;receipt.laminarRegions+=q.laminarRegions;receipt.pathChecks+=q.pathChecks;receipt.maxCalibrations+=q.maxCalibrations;receipt.positiveCalibration+=q.positiveCalibration;receipt.largestDenominator=Math.max(receipt.largestDenominator,Number(r.denom));
 // Perturb by exactly 1/f, scaling all costs to integers.
 let E2=E.map(e=>({...e,s:f*e.s+(e.s>0?1:0)})),A2=f*A+f,D2=Math.max(...paths(n,E2,mark.x,mark.y).map(p=>p.score)),M2=Math.max(0,D2),full2=E2.concat({...mark,s:-M2}),c2=cuts(n,full2,T,mark.x),caps2=full2.map(e=>Math.abs(e.s));
 assert(cycleValues(n,E2).every(x=>x<=0),"strict perturbation is conservative");
 let v2=simplex(c2,full2,caps2),r2=v2&&rationalize(v2);if(r2&&certify(c2,full2,caps2,A2,r2.denom,r2.y)){
   let u2=uncross(n,c2,T,r2.y),q2=derive(n,full2,mark.x,mark.y,r2.denom,u2.y,c2,true);
   assert(2*(A+1)<=E.length,"marker-independent bound");receipt.scaledChecks++;if(2*(A+1)===E.length)receipt.scaledTight++;
  if(cycleValues(n,E).every(x=>x<=-3)){assert(2*(A+3)<=E.length,"gap3 strengthened charge");receipt.gapThreeChecks++;}
 }
}

const k=8,n=2*k+2,x=0,w=n-1;let E=[];
let U=i=>2*i+1,V=i=>2*i+2;
E.push({x,y:w,s:k},{x,y:U(0),s:-1},{x,y:V(0),s:-1});
for(let i=0;i<k-1;i++)E.push({x:U(i),y:U(i+1),s:-1},{x:V(i),y:V(i+1),s:-1});
E.push({x:U(k-1),y:w,s:-1},{x:V(k-1),y:w,s:-1});
for(let i=0;i<k;i++)if(i!==3)E.push({x:U(i),y:V(i),s:-1});
let s=U(3),t=V(3),D=Math.max(...paths(n,E,s,t).map(p=>p.score)),M=Math.max(0,D),full=E.concat({x:s,y:t,s:-M});
assert(threeConn(n,full)&&cycleValues(n,E).every(x=>x<0),"ladder strict");
let C=[],yy=[];for(let j=0;j<k;j++){let S=1<<x;for(let i=0;i<j;i++)S|=1<<U(i)|1<<V(i);if(S>>s&1)S^=(1<<n)-1;let cross=[];for(let i=0;i<full.length;i++)if(((S>>full[i].x)^(S>>full[i].y))&1)cross.push(i);C.push({S,cross});yy.push(1n)}
let ladder=derive(n,full,s,t,1n,yy,C);assert(ladder.good===k&&ladder.cutLayers===k-2);
receipt.ladder={k,n,markerCost:M,...ladder};

let gap3=E.map(e=>({...e,s:e.s>0?e.s-2:e.s})),A3=k-2;
assert(cycleValues(n,gap3).every(x=>x<=-3));assert(2*(A3+3)<=gap3.length);receipt.ladderGap3={heavy:A3,edges:gap3.length,twiceAplus6:2*(A3+3)};
let theta=0,tight=0,valuation=0;function pow2(x){return x>=4&&(x&(x-1))===0}function v2pow(x){let p=1;while(x%2===0){p*=2;x/=2}return p}
function interval(l,u){if(l<3)return null;for(let x=l;x<=u;x++)if(pow2(x))return null;let w=2*l-u;assert(w>=2*v2pow(l)+v2pow(u),"valuation gap");valuation++;return w}
for(let j=0;j<50000;j++){let a=1+rnd(20),b=a+rnd(20),c=1+rnd(20),d=c+rnd(20),e=1+rnd(20),f=e+rnd(20),x=interval(a+c,b+d),y=interval(a+e,b+f),z=interval(c+e,d+f);if(x===null||y===null||z===null)continue;theta++;if(x===3&&y===3){assert(2*a-b<=0,"two tight theta cycles");tight++}}
let targeted=0,thirdSafe=0,sharedOneRejected=0;
for(let D of [2,4,8,16,32])for(let E0 of [2,4,8,16,32])for(let l=1;l<Math.min(D,E0);l++)for(let u=l;u<=2*Math.min(D,E0)-2;u++){let l2=D+1-l,u2=2*D-1-u,l3=E0+1-l,u3=2*E0-1-u;if(u2<l2||u3<l3)continue;targeted++;let w=interval(l2+l3,u2+u3);if(w!==null){assert(2*l-u<=0,"targeted tight common path");thirdSafe++}else if(2*l-u===1)sharedOneRejected++}
receipt.intervalArithmetic={valuation,theta,tight,targeted,thirdSafe,sharedOneRejected};
console.log(JSON.stringify(receipt,null,2));