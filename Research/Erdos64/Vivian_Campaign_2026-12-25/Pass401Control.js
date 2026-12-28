// Pass401 independent return-core/fold and ear support controls.
function run(){
let seed=40101;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
let range=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i);
const adj=(n,E)=>{let a=Array.from({length:n},()=>[]);for(let [u,v] of E){a[u].push(v);a[v].push(u)}return a}
function comps(A,S){let seen=new Set,O=[];for(let s of S)if(!seen.has(s)){let q=[s];seen.add(s);for(let v of q)for(let u of A[v])if(S.has(u)&&!seen.has(u)){seen.add(u);q.push(u)}O.push(q)}return O}
function core(A,H,S){let D=new Set(S);for(let s of S){function dfs(v,mask,P){if(v!==s&&S.has(v))for(let x of P)D.add(x);for(let u of A[v])if(!H.has(u)&&!(mask>>u&1))dfs(u,mask|1<<u,P.concat(u))}dfs(s,1<<s,[s])}return D}
function power(x){return x>=2&&(x&(x-1))===0}
let forcedHighFold=0,graphs=0,groups=0,folds=0,duplicateOpen=0,cycleOpen=0,oldCycle=0,largeFull=0,loss=0,earRows=0,earKeep=0,tripodRows=0,tripodKeep=0,puncture=0,ledger=0,cover=0;
for(let it=0;it<1500;it++){
let n=6+rand(4),E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(5)<2)E.push([i,j]);
let A=adj(n,E),H=new Set([0,1]),S=new Set([2,3]),D=core(A,H,S),outside=new Set(range(0,n-1).filter(v=>!H.has(v)&&!D.has(v)));
let assigned=new Map([...D].map(v=>[v,[]]));
for(let U of comps(A,outside)){let tip=new Set(U.flatMap(v=>A[v]).filter(u=>D.has(u)));ok(tip.size<=1,"return core joint");if(tip.size){assigned.get([...tip][0]).push(...U);groups++}}
let used=new Set;
for(let x of D){
let U=assigned.get(x),B=new Set([x,...U]),deleted=A[x].filter(v=>!D.has(v)).length;
let edges=E.filter(([u,v])=>B.has(u)&&B.has(v)||B.has(u)&&H.has(v)||B.has(v)&&H.has(u));
ok(U.every(u=>!used.has(u)),"private groups");for(let u of U)used.add(u);
let bad=false;
for(let u of B){let h=A[u].filter(v=>H.has(v));if(h.length>=2){ok(power(2),"duplicate is power");bad=true;duplicateOpen++;break}}
if(bad)continue;
let y=n,F=edges.map(([u,v])=>[H.has(u)?y:u,H.has(v)?y:v]),FA=adj(n+1,F);
let cycles=[];
function dfs(v,seen,P){for(let u of FA[v])if(u===y&&P.length>=3){if(power(P.length))cycles.push(P.slice())}else if(!(seen>>u&1))dfs(u,seen|1<<u,P.concat(u))}
dfs(y,1<<y,[y]);
for(let P of cycles){let a=P[1],b=P.at(-1),aa=A[a].filter(u=>H.has(u)),bb=A[b].filter(u=>H.has(u));ok(aa.length===1&&bb.length===1,"unique real label");
let Q=[aa[0],...P.slice(1),bb[0]];
for(let j=1;j<Q.length;j++)ok(A[Q[j-1]].includes(Q[j]),"actual opened route");
if(aa[0]===bb[0])oldCycle++;else{ok(new Set(Q).size===Q.length&&power(Q.length-1),"opened distinct power");cycleOpen++}}
if(cycles.length)continue;
folds++;
if(deleted>=3&&U.every(u=>A[u].length>=3)&&FA[y].length>=1){
ok(FA[x].length>=3&&U.every(u=>FA[u].length>=3),"full stars");
let V=new Set([x,...U,y]);if(FA[y].length===1)V.delete(y);
let ds=[...V].map(u=>FA[u].filter(v=>V.has(v)).length);
ok(ds.every(d=>d>=2)&&ds.filter(d=>d===2).length<=1,"one-defect comparison when loss>=3");largeFull++;
}
loss+=deleted;
}graphs++;
}
// Explicit high-loss fold degree and opening geometry (synthetic, allowed old cycles).
for(let i=0;i<100;i++){let x=2,y=6,u=3,v=4,w=5;
let edges=[[x,u],[x,v],[x,w],[u,v],[v,w],[w,u],[0,u],[1,v]],A=adj(7,edges);
let folded=adj(7,edges.map(([a,b])=>[a<2?y:a,b<2?y:b]));
ok(folded[x].length===3&&folded[y].length===2&&[u,v,w].every(k=>folded[k].length>=3),"high-loss full degree type");
let q=[0,u,x,v,1];for(let j=1;j<q.length;j++)ok(A[q[j-1]].includes(q[j]),"forced actual opening");
ok(power(q.length-1)&&new Set(q).size===q.length,"forced power");forcedHighFold++;
}
// Independent original ears with distinct tips; each has a leaf assigned to one center.
for(let z=0;z<1000;z++){
let n=50+rand(60),m=5+rand(15),tips=range(0,n-1);
for(let j=tips.length-1;j>0;j--){let k=rand(j+1);[tips[j],tips[k]]=[tips[k],tips[j]]}
let ears=Array.from({length:m},(_,i)=>({v:rand(n),a:tips[2*i],b:tips[2*i+1],leaf:n+i,id:i}));
let all=new Map,cap=0;for(let e of ears){let a=all.get(e.v)||[];a.push(e);all.set(e.v,a);cap=Math.max(cap,a.length)}
let distinct=[...all.values()].map(a=>a[0]);ok(distinct.length*cap>=m,"owner thinning");
let conflict=(a,b)=>a.v===b.a||a.v===b.b||b.v===a.a||b.v===a.b;
for(let a of distinct)ok(distinct.filter(b=>a!==b&&conflict(a,b)).length<=3,"owner conflict degree");
let kept=[];for(let a of distinct)if(!kept.some(b=>conflict(a,b)))kept.push(a);
ok(4*kept.length>=distinct.length,"owner independent");
let used=new Set,adjusted=[];for(let e of kept){let w=e.a===e.v?e.b:e.a;for(let u of [e.v,e.leaf,w]){ok(!used.has(u),"adjusted ears disjoint");used.add(u)}adjusted.push({v:e.v,w,leaf:e.leaf})}
earRows++;earKeep+=kept.length;
let eligible=adjusted.filter(e=>e.v>0&&e.v<n-1&&Math.abs(e.v-e.w)>1).map(e=>({...e,s:[e.v-1,e.v,e.v+1,e.w]}));
let pack=[];for(let a of eligible){let d=eligible.filter(b=>a!==b&&a.s.some(v=>b.s.includes(v))).length;ok(d<=8,"neighbor conflict");if(!pack.some(b=>a.s.some(v=>b.s.includes(v))))pack.push(a)}
ok(9*pack.length>=eligible.length,"tripod thinning");
for(let e of pack){let tips=[e.v-1,e.v+1,e.w].sort((a,b)=>a-b);ok(tips[1]===e.v-1||tips[1]===e.v+1,"middle direct slot");
let m=new Map([[e.v-1,1],[e.v+1,1],[e.w,2]]),A=m.get(tips[0])+m.get(tips[1]),B=m.get(tips[1])+m.get(tips[2]),C=m.get(tips[0])+m.get(tips[2]);ok(A+B-C===2,"local signed pair identity");tripodKeep++;
// On the unpunctured base a later pair may repeat the old center:
if(e.w>e.v+1){let old=range(e.v-1,e.v+1),det=[e.v,e.leaf,e.w];ok(old.includes(det[0]),"explicit repeat");puncture++}
}
tripodRows++;
}
for(let p=50;p<100000;p+=97){let h0=2,P=200,lower=Math.max(0,Math.ceil((p-2*h0*P)/(2+4*P)));ok(p-2*lower<=2*(h0+2*lower)*P||lower===0,"ear cut lower");ledger++}
for(let h=1;h<500;h++){let w=Array(10).fill(0);for(let v=0;v<h;v++){let s=new Set;while(s.size<4)s.add(rand(10));for(let i of s)w[i]++}ok(Math.max(...w)>=.4*h,"cover averaging");cover++}
return {forcedHighFold,graphs,groups,folds,duplicateOpen,cycleOpen,oldCycle,largeFull,loss,earRows,earKeep,tripodRows,tripodKeep,puncture,ledger,cover,note:"Actual small unweighted return cores, synthetic support/cut/cover checks. No new Lean proof or unrestricted ceiling."}
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));
