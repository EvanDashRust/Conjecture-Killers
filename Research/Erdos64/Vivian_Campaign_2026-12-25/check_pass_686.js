// Pass 686: finite line-record assembly and variable-height countercontrols.
// No repository code, no end-to-end graph proof.
let seed=686;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}function A(q,m){if(!q)throw Error(m)}function pow2(n){return 2**Math.ceil(Math.log2(n))}
let periods=0,modChecks=0;
function periodic(mod,weights,width){const powers=new Set();let p=1%mod;while(!powers.has(p)){powers.add(p);p=2*p%mod}
 for(let i=0;i<mod;i++)for(let j=0;j<mod;j++)for(let a=0;a<=width;a++)for(let b=0;b<=width;b++){
  let len=((j-i+weights[i]+weights[j]+a+b)%mod+mod)%mod;A(!powers.has(len),"dyadic residue escaped");modChecks++}
 periods++;return {mod,powers:[...powers],maxArm:Math.max(...weights)+width}}
let periodicModels=[periodic(21,[3,5,13,3,13,5,3,10,19,6,7,20,12,17,17,12,20,7,6,19,10],0),periodic(63,[5,20,19,18,17,24,23,14,13,24,23,18,17,20,19,6,5,17,18,10,9,12,11,11,12,9,10,41,40,5,6,37,36,51,34,49,48,55,30,29,28,55,26,49,48,51,22,37,36,49,34,41,40,43,14,13,12,11,10,9,36,37,6],1)];
let parents=0,records=0,roles=0,duplicateLabelEndpoints=0,rareSites=0,maxSpan=0,physicalCycles=0;
for(let trial=0;trial<280;trial++){
 let r=1+R(6),limit=2*r+2,b=pow2(Math.max(2*r*r,16*r*2*limit)),n=16*b,heavy=Array.from({length:r},(_,i)=>i+1).filter(()=>R(2));if(!heavy.length)heavy=[1];
 let known=new Set(heavy),arr=Array.from({length:n},(_,i)=>({id:i,h:heavy[R(heavy.length)]}));
 // Introduce actual repeated labels at most twice, at independently chosen lengths.
 for(let i=1;i<n;i+=3)if(R(2))arr[i]={id:arr[i-1].id,h:heavy[R(heavy.length)]};
 // Restore distinct labels on rare sites so the multiplicity bound is preserved.
 for(let h=1;h<=r;h++)if(!known.has(h))for(let j=0;j<limit-1;j++){let i=(h-1)*limit+j;arr[i]={id:n+i,h};rareSites++}
 for(let j=0;j<Math.floor(n/100);j++)arr[R(n)]=null;
 if(trial%2===0){let d0=4*b-2*heavy.reduce((a,h)=>a+h,0);arr[0]={id:2*n,h:heavy[0]};arr[d0]={id:2*n,h:heavy.at(-1)};arr[2*d0]={id:2*n+1,h:heavy[0]}}
 let freq=new Map(),types=Array.from({length:r+1},()=>new Set());for(const p of arr)if(p){freq.set(p.id,(freq.get(p.id)||0)+1);types[p.h].add(p.id)}
 A([...freq.values()].every(x=>x<=2),"bounded real-label multiplicity");
 let heavyReal=Array.from({length:r},(_,i)=>i+1).filter(h=>types[h].size>=limit);A(heavyReal.join()==heavy.join(),"heavy profile");
 let children=Array.from({length:16},(_,c)=>Array.from({length:r+1},()=>new Set()));for(let i=0;i<n;i++)if(arr[i])children[Math.floor(i/b)][arr[i].h].add(arr[i].id);
 A(heavyReal.every(h=>children.every(x=>x[h].size>=limit)),"stable heavy profile");
 let H=2*heavyReal.reduce((a,h)=>a+h,0),d=4*b-H,good=p=>p&&heavyReal.includes(p.h),ends=null;
 for(let i=0;i<d;i++){let a=arr[i],z=arr[i+d],w=arr[i+2*d];if(!good(a)||!good(z)||!good(w))continue;if(a.id!==z.id){ends=[i,i+d];break}duplicateLabelEndpoints++;if(z.id!==w.id){ends=[i+d,i+2*d];break}throw Error("multiplicity forbids all three")}
 A(ends!==null,"good triple with two different actual labels");
 let [l,u]=ends,c=(Math.floor(l/b)+1)*b;A(c>l&&c+b-1<u,"whole child inside gap");
 let use=new Set([arr[l].id,arr[u].id]),qs=Array(r+1).fill(0),chosen=[l,u];qs[arr[l].h]++;qs[arr[u].h]++;
 for(const h of heavyReal)while(qs[h]<2){let i=arr.findIndex((p,i)=>i>=c&&i<c+b&&p&&p.h===h&&!use.has(p.id));A(i>=0,"distinct label height filling");use.add(arr[i].id);qs[h]++;chosen.push(i)}
 chosen.sort((a,b)=>a-b);A(chosen.length===use.size&&chosen.length===2*heavyReal.length,"distinct actual roles");let prices=chosen.map((v,i)=>{let z=chosen[(i+1)%chosen.length];return Math.abs(v-z)+arr[v].h+arr[z].h});
 A(prices.reduce((a,c)=>a+c,0)===8*b,"power price sum");maxSpan=Math.max(maxSpan,u-l);roles+=chosen.length;
 // Lift using a separate support for each step: verify graph simple degree two throughout connected circuit.
 let edges=[],next=chosen.length;for(let j=0;j<chosen.length;j++){let a=j;for(let l=1;l<prices[j];l++){edges.push([a,next]);a=next++}edges.push([a,(j+1)%chosen.length])}
 let deg=Array(next).fill(0),adj=Array.from({length:next},()=>[]);for(let [a,b] of edges){deg[a]++;deg[b]++;adj[a].push(b);adj[b].push(a)}
 A(deg.every(x=>x===2)&&edges.length===8*b,"physical degree and length");let seen=new Set([0]),queue=[0];for(let a of queue)for(let z of adj[a])if(!seen.has(z)){seen.add(z);queue.push(z)}A(seen.size===next,"single physical circuit");physicalCycles++;
 parents++;records++;
}
let regroupCases=0,peeled=0,marginalChecks=0,collisionBounds=0;
for(let trial=0;trial<260;trial++){
 let q=2+R(5),P=2+R(9),M=100+R(1400),sizes=Array.from({length:q},()=>3+R(20)),j=sizes.indexOf(Math.min(...sizes)),k=(j+1+R(q-1))%q;
 let records=Array.from({length:M},()=>Array.from({length:q},(_,i)=>R(sizes[i])));
 function stats(list){let d=Array.from({length:q},()=>new Map());for(const z of list)for(let i=0;i<q;i++)d[i].set(z[i],(d[i].get(z[i])||0)+1);return d}
 let orig=stats(records),ns=orig.map(x=>x.size);j=ns.indexOf(Math.min(...ns));k=(j+1+R(q-1))%q;let pair=new Map();for(const z of records){let key=z[j]+","+z[k];pair.set(key,(pair.get(key)||0)+1)}
 let gamma=1;for(let i=0;i<q;i++)for(const c of orig[i].values())gamma=Math.max(gamma,M/(c*ns[i]),c*ns[i]/M);
 gamma=Math.ceil(Math.max(gamma,Math.sqrt(Math.max(...pair.values()))));
 let bins=Array.from({length:P},()=>[]);for(const z of records)bins[R(P)].push(z);let list=bins.sort((a,b)=>b.length-a.length)[0];let initial=list.length;A(initial>=M/P,"largest price class");
 while(true){let d=stats(list),bad=null;for(let i=0;i<q&&!bad;i++)for(const [v,c] of d[i])if(c<M/(2*q*P*ns[i])){bad=[i,v];break}
 if(!bad)break;let old=list.length;list=list.filter(z=>z[bad[0]]!==bad[1]);peeled+=old-list.length}
 let m=list.length,A1=stats(list),np=A1.map(x=>x.size),G=4*q*P*P*gamma;
 A(m>=M/(2*P),"repeeled mass");for(let i=0;i<q;i++){A(np[i]>=ns[i]/(2*P*gamma),"new support");A(np[j]<=2*P*gamma*np[i],"min role approx");for(const c of A1[i].values()){A(c/m>=1/(G*np[i])-1e-12&&c/m<=G/np[i]+1e-12,"marginal");marginalChecks++}}
 let rho=2*P*gamma**3*G**3*sizes.reduce((a,b)=>a+b,0)/m;
 for(const [a,b] of [[j,k],[k,j]]){let pairs=new Map();for(const z of list){let key=z[a]+","+z[b];pairs.set(key,(pairs.get(key)||0)+1)}
 for(const [key,c] of pairs){let [u,v]=key.split(",").map(Number),prob=c/A1[a].get(u),ratio=prob/(A1[b].get(v)/m);
 A(prob<=gamma**2*G*np[a]/m+1e-12,"chord conditional");A(ratio<=gamma**2*G**2*np[a]*np[b]/m+1e-12,"chord domination");for(let i=0;i<q;i++)A(ratio*G/np[i]<=rho+1e-9,"all role chord bound");collisionBounds++}}
 regroupCases++;
}
let capCases=0,capStates=0,cellClosures=0,oddMod=0,evenMod=0;
for(let j=0;j<240;j++){
 let d=1+R(36),rows=[],nrow=3*(d+1),Q=8192*d,L=pow2(100*Q*Q),x=L/2-3000*d,z=L/2+3000*d;
 for(let i=0;i<nrow;i++){if(i){let a=i%3===2?1:1+R(4),b=i%3===2?1:1+R(4);x+=a;z-=b}
 let s=z-x,w=d+s%d;A(w<=s/1000&&s<=Q&&w>=d,"row input");rows.push({x,z,w})}
 let w=R(2)?rows.at(-1).x:rows.at(-1).z,p=2**(2+R(6)),masks=[new Set(),new Set()],prices=[new Map(),new Map()];
 function cap(side,bits){let at=side===0?0:L-1,len=0,used=[],bridges=new Set();
 function rail(end){let l=Math.min(at,end),r=Math.max(at,end);for(const [a,b] of used)A(r<a||b<l||(a===at&&r===at)||(b===at&&l===at),"overlap route interval");used.push([l,r]);len+=Math.abs(end-at);at=end}
 function cross(i){let u=rows[i];A(at===u.x||at===u.z,"at crossing endpoint");A(!bridges.has(i),"reused crossing");bridges.add(i);len+=u.w;at=at===u.x?u.z:u.x}
 let originSide=side;
 for(let i=0;i<d;i++){let a=3*i,h=a+(i<bits?2:1);rail(side===0?rows[a].x:rows[a].z);cross(a);rail(side===0?rows[h].z:rows[h].x);cross(h)}
 let endSide=w===rows.at(-1).x?0:1;if(originSide!==endSide){let id=3*d;rail(side===0?rows[id].x:rows[id].z);cross(id)}
 rail(w);len+=p;A(len>=L/4&&len<=3*L/4,"cap band");return len}
 for(let s=0;s<2;s++)for(let bits=0;bits<=d;bits++){let a=cap(s,bits),c=s===0?a:L-1-a;let v=((c%d)+d)%d;masks[s].add(v);prices[s].set(v,a);capStates++;}
 A(masks[0].size===d/(d%2?1:2)&&masks[1].size===masks[0].size&&[...masks[0]].every(a=>masks[1].has(a)),"same full parity class");
 for(const sep of [9,18]){let D=sep===9?8*L:16*L,gap=(sep-1)*L+1,chosen=null;
 for(const a of prices[0].values())for(const b of prices[1].values())if((a+b+gap-D)%d===0){chosen=[a,b];break}
 // Separate cells translated by sep*L. If d is even L even, translation preserves parity.
 A(chosen!==null,"compatible residues with translated cells");let excess=chosen[0]+chosen[1]+gap-D,count=sep-1,low=Math.ceil(Q*Q/d)*d*count,high=Math.floor(L/(3*d))*d*count;A(excess>=low&&excess<=high&&excess%d===0,"intermediate reserve range");cellClosures++}
 capCases++;if(d%2)oddMod++;else evenMod++;
}
console.log(JSON.stringify({periodicModels,periods,modChecks,parents,records,roles,duplicateLabelEndpoints,rareSites,maxSpan,physicalCycles,regroupCases,peeled,marginalChecks,collisionBounds,capCases,capStates,cellClosures,oddMod,evenMod},null,2));
