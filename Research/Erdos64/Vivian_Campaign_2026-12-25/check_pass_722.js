
let seed=722;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}function ck(x,s){if(!x)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>new Set());for(let[u,v]of es){g[u].add(v);g[v].add(u);}return g;}
function isPath(G,P){return new Set(P).size===P.length&&P.slice(1).every((v,i)=>G[P[i]].has(v));}
let fixtures=0,highBank=0,collisionBank=0,privateVertices=0,conflictChecks=0,arith=0;
for(let tr=0;tr<150;tr++){
 let p=8+2*rng(20),f=2+rng(8),b=4+rng(15),n=p+f+b,es=[],svc=[],mate=[];
 for(let i=0;i<p;i+=2){let a=n++,c=n++,x=p+f+rng(b),y=p+f+rng(b);es.push([i,a],[a,c],[c,i+1],[a,x],[c,y]);svc[i]=[i,a,c,y];svc[i+1]=[i+1,c,a,x];mate[i]=i+1;mate[i+1]=i;}
 let chosen=[],e=0;
 for(let z=0;z<p;z++){let ns=[...new Set([p+rng(f),p+rng(f)].slice(0,1+rng(2)))];for(let x of ns)es.push([z,x]);e+=ns.length;chosen.push([z,ns[0]]);}
 let G=adj(n,es),blocked=new Set(),bank=[];
 for(let[z,x]of chosen)if(!blocked.has(z)){blocked.add(z);blocked.add(mate[z]);bank.push([x,...svc[z]]);}
 ck(bank.length*4>=e,'edge incidence gives half then mate half');
 let seen=new Set();for(let P of bank){ck(P.length===5&&isPath(G,P),'actual length-four high-label service');for(let v of P.slice(1,-1)){ck(!seen.has(v),'private');seen.add(v);privateVertices++;}highBank++;}
 fixtures++;
}
for(let tr=0;tr<150;tr++){
 let p=6+2*rng(18),w=4+rng(18),b=4+rng(20),n=p+w+b,es=[],svc=[],mate=[],deg=Array(p).fill(0),routes=[];
 for(let i=0;i<p;i+=2){let a=n++,c=n++,x=p+w+rng(b),y=p+w+rng(b);es.push([i,a],[a,c],[c,i+1],[a,x],[c,y]);svc[i]=[i,a,c,y];svc[i+1]=[i+1,c,a,x];mate[i]=i+1;mate[i+1]=i;}
 for(let z=p;z<p+w;z++){let av=Array.from({length:p},(_,i)=>i).filter(i=>deg[i]<2);if(av.length<2)continue;let a=av[rng(av.length)],bv=av.filter(v=>v!==a&&v!==mate[a]);if(!bv.length)continue;let c=bv[rng(bv.length)];deg[a]++;deg[c]++;es.push([z,a],[z,c]);routes.push([a,z,c]);}
 let G=adj(n,es),groups=routes.map(P=>new Set([Math.floor(P[0]/2),Math.floor(P[2]/2)])),conf=routes.map(()=>new Set());
 for(let i=0;i<routes.length;i++)for(let j=i+1;j<routes.length;j++)if([...groups[i]].some(g=>groups[j].has(g))){conf[i].add(j);conf[j].add(i);}
 ck(conf.every(s=>s.size<=6),'actual service pair conflict degree six');conflictChecks++;
 let blocked=new Set(),keep=[];for(let i=0;i<routes.length;i++)if(!blocked.has(i)){keep.push(i);blocked.add(i);for(let j of conf[i])blocked.add(j);}
 ck(keep.length*7>=routes.length,'independent seventh');let seen=new Set();
 for(let i of keep){let[a,z,c]=routes[i],P=[...svc[a]].reverse().concat([z],svc[c]);ck(P.length===9,'eight route');if(P[0]===P.at(-1))ck(isPath(G,P.slice(0,-1))&&G[P[7]].has(P[0]),'same label octagon');else ck(isPath(G,P),'true simple route');
  for(let v of P.slice(1,-1)){ck(!seen.has(v)&&!(v>=p+w&&v<p+w+b),'private interiors');seen.add(v);privateVertices++;}collisionBank++;
 }
 fixtures++;
}
for(let j=0;j<5000;j++){
 let b=1+rng(100),l=rng(3*b+1),tl=rng(15*b+1),y=rng(20000),t0=rng(10000),t1=rng(20000),u=l+tl+y+t0+t1,X=y+rng(5000),s=rng(X-y+1),p=Math.max(0,t1-29*b);
 if(16*p+16*t0>8*X+4*y+17*s+1918*b)continue;
 ck(28*X>=16*u-2670*b,'density excess inequality');let D=2*l,e=u+(X-D)/2;
 ck(e+1e-7>=9*u/7-51*b,'density boundary coefficient');arith++;
}
console.log(JSON.stringify({fixtures,highBank,collisionBank,privateVertices,conflictChecks,arith}));
