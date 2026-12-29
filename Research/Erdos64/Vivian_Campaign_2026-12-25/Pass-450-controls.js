// Pass 450 controls: cycle-run inequality, interval transfer and colored shore matching.
// Synthetic graphs are not certified dyadic-free. These tests are not the proof.
let seed=4502026;
function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ok(x,m){if(!x)throw Error(m);}
let cycles=0,allBare=0,noSingleton=0,menus=0,colors=0,projectionCycles=0;
for(let n=3;n<=11;n++){
 const end=1<<n;
 for(let F=0;F<end;F++){
  let k=0,BB=[];for(let i=0;i<n;i++){if(F&(1<<i))k++;if(!(F&(1<<i))&&!(F&(1<<((i+n-1)%n))))BB.push(i);}
  for(let a=0;a<(1<<BB.length);a++){
   let S=0;for(let j=0;j<BB.length;j++)if(a&(1<<j))S|=1<<BB[j];
   let s=0;for(let i=0;i<n;i++)if(S&(1<<i))s++;
   let high=i=>BB.includes(i)&&!(S&(1<<i));
   if(Array.from({length:n},(_,i)=>i).some(i=>high(i)&&high((i+1)%n)))continue;
   let j=n-k;ok(j<=2*k+2*s,"bare run count");
   if(!k){ok(j<=2*s,"all bare");allBare++;}
   if(!s){ok(k>0&&j<=2*k,"singleton-free");noSingleton++;}
   cycles++;
  }
 }
}
for(let iter=0;iter<1000;iter++){
 let K=7+rng(8),k=K+rng(3*K),j=rng(2*k+20);
 let A=new Set([j]),lo=j,hi=j,DL=j,DH=j;
 for(let i=0;i<k;i++){
  let a=1+rng(Math.floor((K-3)/2)),b=2*a+3+rng(K-2*a-2),u=a+rng(b-a);
  const B=[...new Set([a,b,u,u+1])];let next=new Set;
  for(let x of A)for(let y of B)next.add(x+y);A=next;
  lo+=a;hi+=b;DL+=i<K?u:a;DH+=i<K?u+1:b;
 }
 ok(DL-lo<=K*K&&hi-DH<=K*K,"loss");
 for(let t=DL;t<=DH;t++)ok(A.has(t),"interval");
 if(3*k-j>=3*K*K){let d=4;while(d<DL)d*=2;ok(d<=DH&&A.has(d),"dyadic scale");}
 menus++;
}
// Check dyadic arithmetic in a wider artificial scale without enumerating huge sumsets.
for(let iter=0;iter<2000;iter++){
 let K=4+rng(30),k=3*K*K+rng(80),s=rng(20),j=2*k+2*s;
 if(3*k-j>=3*K*K){
  let a=k+j, b=2*k+3*k+j, dl=a+K*K, dh=b-K*K,d=4;
  while(d<dl)d*=2;ok(d<=dh,"doubling interval");
 }
}
for(let iter=0;iter<1000;iter++){
 let n=4+rng(9),F=[],adj=Array.from({length:n},()=>[]);
 for(let y=1;y<n;y++)if(rng(3)){let x=rng(y);F.push([x,y]);adj[x].push(y);adj[y].push(x);}
 let requested=[];for(let y=0;y<n;y++)if(adj[y].length&&rng(4))requested.push([adj[y][rng(adj[y].length)],y]);
 let best=[];
 for(let mask=0;mask<(1<<n);mask++){
  let a=requested.filter(([x,y])=>!(mask&(1<<x))&&(mask&(1<<y)));if(a.length>best.length)best=a;
 }
 ok(4*best.length>=requested.length,"color fraction");
 let ys=new Set(best.map(([x,y])=>y)),xs=new Set(best.map(([x,y])=>x));
 ok(ys.size===best.length&&[...ys].every(y=>!xs.has(y)),"head and tail disjoint");
 let bodies=new Set(best.map(([x,y])=>Math.min(x,y)+":"+Math.max(x,y)));
 ok(bodies.size===best.length,"private bodies");
 colors++;
}
// Physical cycle projection in artificial closed two-port bodies (K4 minus terminal edge).
for(let z=0;z<180;z++){
 let n=4+rng(4),H=[],tag=new Map,bare=new Set;
 function add(u,v,b=-1){H.push([u,v]);tag.set(Math.min(u,v)+":"+Math.max(u,v),b);}
 let N=n,Fs=[];
 for(let y=1;y<n;y++)if(rng(2)){let x=rng(y),a=N++,b=N++,id=Fs.length;Fs.push([x,y]);add(x,a,id);add(x,b,id);add(y,a,id);add(y,b,id);add(a,b,id);}
 let pseudo=new Set(Fs.map(([x,y])=>x+":"+y));
 for(let x=0;x<n;x++)for(let y=x+1;y<n;y++)if(!pseudo.has(x+":"+y)&&rng(4)===0)add(x,y);
 let adj=Array.from({length:N},()=>[]);for(let [u,v] of H){adj[u].push(v);adj[v].push(u);}
 for(let root=0;root<N;root++){
  function dfs(p,seen){
   let v=p.at(-1);
   for(let u of adj[v]){
    if(u===root&&p.length>=3&&p[1]<v){
     let contacts=p.filter(x=>x<n);
     let bodyTags=new Set;
     for(let i=0;i<p.length;i++){let a=p[i],b=p[(i+1)%p.length],t=tag.get(Math.min(a,b)+":"+Math.max(a,b));if(t>=0)bodyTags.add(t);}
     if(bodyTags.size===1&&p.every(x=>x>=n||Fs[[...bodyTags][0]].includes(x))){projectionCycles++;continue;}
     ok(contacts.length>=3,"cross cycle simple skeleton");
     let used=new Set;
     for(let i=0;i<contacts.length;i++){
      let a=contacts[i],b=contacts[(i+1)%contacts.length],key=Math.min(a,b)+":"+Math.max(a,b);
      ok(pseudo.has(key)||tag.get(key)===-1,"projected edge exists");
      if(pseudo.has(key)){ok(!used.has(key),"repeated body");used.add(key);}
     }
     projectionCycles++;
    } else if(u>root&&!seen.has(u)&&p.length<N)dfs([...p,u],new Set([...seen,u]));
   }
  }
  dfs([root],new Set([root]));
 }
}
console.log(JSON.stringify({cyclicPatterns:cycles,allBare,noSingleton,syntheticMenus:menus,orientationControls:colors,physicalProjectionCycles:projectionCycles,status:"passed"}));