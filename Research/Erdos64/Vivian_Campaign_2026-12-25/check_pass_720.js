// Pass 720 geometry and algebra only, generic fixtures may have dyadic cycles.
let seed=720;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(x,s){if(!x)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>new Set());for(let[u,v]of es){g[u].add(v);g[v].add(u);}return g;}
function isPath(G,P){return new Set(P).size===P.length&&P.slice(1).every((v,i)=>G[P[i]].has(v));}
function isCycle(G,P){return isPath(G,P)&&G[P.at(-1)].has(P[0]);}
let fixtures=0,packs=0,privateRoutes=0,squareWitness=0,octagonWitness=0,shortComponents=0,arith=0;
for(let tr=0;tr<250;tr++){
 let nY=8+2*rng(20),b=4+rng(10),N=nY+b,es=[],mate=Array(nY),svc=[],Y=Array.from({length:nY},()=>new Set());
 function yedge(u,v){if(u===v||Y[u].has(v))return;Y[u].add(v);Y[v].add(u);es.push([u,v]);}
 // paired T services with independent actual exterior labels.
 let order=Array.from({length:nY},(_,i)=>i);for(let i=nY-1;i>0;i--){let j=rng(i+1);[order[i],order[j]]=[order[j],order[i]];}
 for(let i=0;i<nY;i+=2){let a=order[i],c=order[i+1],x=N++,y=N++,ba=nY+rng(b),bc=nY+rng(b);
  mate[a]=c;mate[c]=a;es.push([a,x],[x,y],[y,c],[x,ba],[y,bc]);svc[a]=[a,x,y,bc];svc[c]=[c,y,x,ba];
 }
 for(let i=0;i<nY;i++)for(let j=0;j<3;j++)if(rng(2))yedge(i,rng(nY));
 let G=adj(N,es),used=new Set(),paths=[];
 for(let v=0;v<nY;v++)if(!used.has(v)){
  let nbr=[...Y[v]].filter(u=>!used.has(u)),pair=null;
  for(let i=0;i<nbr.length&&!pair;i++)for(let j=i+1;j<nbr.length;j++)if(mate[nbr[i]]!==nbr[j]){pair=[nbr[i],v,nbr[j]];break;}
  if(pair){paths.push(pair);pair.forEach(u=>used.add(u));}
 }
 // A service can conflict only with one at the matched recipient.
 let owner=new Map(),conf=paths.map(()=>new Set());paths.forEach((P,i)=>{owner.set(P[0],i);owner.set(P[2],i);});
 for(let i=0;i<paths.length;i++)for(let u of [paths[i][0],paths[i][2]]){let j=owner.get(mate[u]);if(j!==undefined){ck(j!==i,'endpoints not service-matched');conf[i].add(j);}}
 ck(conf.every(s=>s.size<=2),'conflict degree bounded by two actual mates');
 let blocked=new Set(),keep=[];for(let i=0;i<paths.length;i++)if(!blocked.has(i)){keep.push(i);blocked.add(i);for(let j of conf[i])blocked.add(j);}
 ck(keep.length*3>=paths.length,'independent service bank');
 let interiors=new Set();for(let j of keep){let[a,m,c]=paths[j],route=[...svc[a]].reverse().concat([m],svc[c]);ck(route.length===9,'three+two+three actual route length');
  if(route[0]===route.at(-1))ck(isCycle(G,route.slice(0,-1)),'same external label actual octagon');else ck(isPath(G,route),'actual simple power-eight route');
  for(let u of route.slice(1,-1)){ck(!interiors.has(u)&&!(u>=nY&&u<nY+b),'private interiors and true external labels');interiors.add(u);}privateRoutes++;
 }
 packs+=paths.length;
 // Remaining graph has every real two-edge path endpoints matched.
 let left=Array.from({length:nY},(_,i)=>i).filter(u=>!used.has(u));
 for(let v of left){
  let nbr=[...Y[v]].filter(u=>!used.has(u));ck(nbr.length<=2,'residual degree at most two');
  if(nbr.length===2)ck(mate[nbr[0]]===nbr[1],'residual two-edge path endpoints mates');
  for(let u of nbr)if(mate[v]===u){let C=[v,svc[v][1],svc[v][2],u];ck(isCycle(G,C),'adjacent matched high sites actual 4-cycle');squareWitness++;}
 }
 let bad=false;
 for(let a of left)for(let b0 of Y[a])if(!used.has(b0))for(let c of Y[b0])if(c!==a&&!used.has(c))for(let d of Y[c])if(d!==a&&d!==b0&&!used.has(d)){
  ck(mate[a]===c&&mate[b0]===d,'both overlapping length-two endpoint matches');
  let C=[a,svc[a][1],svc[a][2],c,d,svc[d][1],svc[d][2],b0];
  ck(isCycle(G,C)&&C.length===8,'actual length-eight via two private pair links');octagonWitness++;bad=true;
 }
 if(!bad&&!left.some(u=>!used.has(mate[u])&&Y[u].has(mate[u]))){
  let seen=new Set();for(let u of left)if(!seen.has(u)){let Q=[u];seen.add(u);for(let j=0;j<Q.length;j++)for(let v of Y[Q[j]])if(!used.has(v)&&!seen.has(v)){seen.add(v);Q.push(v);}ck(Q.length<=3,'residual component order at most three');shortComponents++;}
 }
 fixtures++;
}
// Explicit four-high-site residual path with both overlapping endpoint pairs matched.
for(let j=0;j<30;j++){let G=adj(8,[[0,1],[1,2],[2,3],[0,4],[4,5],[5,2],[1,6],[6,7],[7,3]]);ck(isCycle(G,[0,4,5,2,3,7,6,1]),'matched P4 physical octagon');octagonWitness++;}
for(let j=0;j<5000;j++){
 let b=1+rng(100),l=rng(3*b+1),tl=rng(15*b+1),y=rng(500),t0=rng(y+30*b+1),t1=rng(y+30*b+1);
 if(2*t0+t1>y+29*b)continue;let u=l+tl+y+t0+t1,X=y+rng(300),p=Math.max(0,t1-29*b);
 // impose the proved cross-edge comparison; then verify its consequence.
 if(9*X<11*p+6*t0-444*b)continue;
 ck(30*X>=16*u-1196*b,'density excess inequality');let D=2*l,e=u+(X-D)/2;
 ck(e+1e-7>=19*u/15-23*b,'density boundary coefficient');arith++;
}
console.log(JSON.stringify({fixtures,packs,privateRoutes,squareWitness,octagonWitness,shortComponents,arith}));
