/* Run: node Pass362Control.js */
function control362(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 function merge(xs){let a=[...xs].sort((x,y)=>x[0]-y[0]||x[1]-y[1]),out=[];for(let z of a){let last=out.at(-1);if(last&&z[0]<=last[1]+1)last[1]=Math.max(last[1],z[1]);else out.push([...z])}return out}
 function sched(ivs){let a=[...ivs].sort((x,y)=>x.j-y.j||x.i-y.i),F=[{v:0,bank:[]}];for(let k=0;k<a.length;k++){let e=a[k],j=k-1;while(j>=0&&a[j].j>e.i)j--;let old=F[j+1],take={v:old.v+e.q,bank:[...old.bank,e]};F.push(take.v>F[k].v?take:F[k])}return F.at(-1)}
 function exact(ivs){let certificates=[];for(let e of ivs){let L=sched(ivs.filter(x=>x!==e&&x.p<=e.p&&x.j<=e.i)),R=sched(ivs.filter(x=>x!==e&&x.p<=e.p&&x.i>=e.j));certificates.push({p:e.p,Q:e.q+L.v+R.v,bank:[...L.bank,e,...R.bank],dominant:e})}return {certificates,spectrum:merge([[0,0],...certificates.map(x=>[x.p,x.Q])])}}
 function choose(bank,x){
   // Return offered increments, one per selected resource. Prefix intervals exact.
   let a=[...bank].sort((u,v)=>u.p-v.p),Q=[0];for(let e of a)Q.push(Q.at(-1)+e.q);
   const selected=[];
   function rec(k,z){
      if(z===0)return;
      let j=k;while(j>=1&&!(a[j-1].p<=z&&z<=Q[j]))j--;
      assert(j>=1,"reconstruct dominant");
      let e=a[j-1],lo=Math.max(0,z-e.q),hi=z-e.p,t=null;
      if(lo===0)t=0;
      else for(let i=1;i<j;i++){let w=Math.max(lo,a[i-1].p);if(w<=Math.min(hi,Q[i])){t=w;break}}
      assert(t!==null,"reconstruct preceding");let inc=z-t;assert(inc>=e.p&&inc<=e.q,"interval witness");selected.push({e,inc});rec(j-1,t);
   }
   rec(a.length,x);assert(selected.reduce((s,v)=>s+v.inc,0)===x,"sum witness");return selected
 }
 function brute(ivs){
   let S=new Set([0]),n=ivs.length;
   for(let m=1;m<1<<n;m++){
     let a=ivs.filter((_,i)=>m>>i&1).sort((x,y)=>x.i-y.i);if(a.some((e,i)=>i&&a[i-1].j>e.i))continue;
     let T=new Set([0]);for(let e of a){let U=new Set(T);for(let t of T)for(let p=e.p;p<=e.q;p++)U.add(t+p);T=U}for(let t of T)S.add(t)
   }return S
 }
 const out={instances:0,candidateIntervals:0,attainableIncrements:0,reconstructions:0,phaseTests:0,lowBanks:0,highPhasePrefixTests:0,allPhaseChecks:0,dyadicWitnesses:0};
 let seed=362199;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
 for(let t=0;t<1500;t++){
    let d=6+rnd(20),n=1+rnd(8),ivs=[];
    for(let i=0;i<n;i++){let g=2+rnd(d-1),x=rnd(d-g+1),p=rnd(18),a=-1+rnd(5);let q=t%3===0?Math.max(p,2*p-1+rnd(4)):2*p+g+a;ivs.push({i:x,j:x+g,p,q,g,a})}
    let r=exact(ivs),S=brute(ivs),T=new Set();for(let [l,u]of r.spectrum)for(let i=l;i<=u;i++)T.add(i);
    assert(S.size===T.size&&[...S].every(x=>T.has(x)),"spectrum");
    out.instances++;out.candidateIntervals+=n;out.attainableIncrements+=S.size;
    for(let x of [...S])if(x!==0){let cert=r.certificates.find(e=>e.p<=x&&x<=e.Q);assert(cert,"bank cert");let v=choose(cert.bank,x);assert(v.every((a,i)=>v.every((b,j)=>i===j||a.e.j<=b.e.i||b.e.j<=a.e.i)),"witness disjoint");out.reconstructions++}
    let D=[8,16,32,64,128][rnd(5)],m=D+1+rnd(D-1),u=m+rnd(2*D-m),h=2*D-u,k=2*D-m;
    let directHit=false,reported=[];for(let z of S){let a=m+z,b=u+z,P=4;while(P<a)P*=2;if(P<=b)directHit=true;}
    for(let [a,b] of r.spectrum){let P=4;while(P<m+a)P*=2;if(P<=u+b)reported.push({P,a,b});}
    assert(directHit===(reported.length>0),"complete outside cycle test");out.allPhaseChecks++;
    if(reported.length){let {P,a,b}=reported[0],z=Math.max(a,P-u);assert(z<=Math.min(b,P-m)&&S.has(z),"target increment");let outside=P-z;assert(outside>=m&&outside<=u,"outside base choice");if(z!==0){let e=r.certificates.find(c=>c.p<=z&&z<=c.Q);assert(e,"cycle certificate");choose(e.bank,z)}out.dyadicWitnesses++;}
    for(let e of r.certificates){
       let direct=m+e.p<=2*D&&u+e.Q>=2*D,arith=e.p<=k&&e.Q>=h;
       assert(direct===arith,"phase");
       if(e.bank.every(v=>v.q<h)){assert(e.p<=k,"low starts");assert(arith===(e.Q>=h),"low budget");out.lowBanks++}
       let P=1;while(P*2<m+e.p)P*=2;
       if(m+e.p!==2*P){let hE=2*P-u-e.dominant.q;assert((m+e.p<=2*P&&u+e.Q>=2*P)===(e.Q-e.dominant.q>=hE),"headroom equivalence");out.highPhasePrefixTests++}
       out.phaseTests++
    }
 }
 return out
}
console.log(JSON.stringify(control362(),null,2));
