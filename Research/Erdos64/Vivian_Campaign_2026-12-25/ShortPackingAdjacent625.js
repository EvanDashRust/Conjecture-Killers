// Pass 625 finite controls: distinct-foot thinning, first-hit long route,
// protected-shell maximum-packing restriction, and Cauchy charge.
// Run with Node. These are combinatorial controls, not a proof of #64.
const ok=(b,m)=>{if(!b)throw Error(m)};
function pc(n){let c=0;for(;n;n&=n-1)c++;return c}
let stats={directedBanks:0,heavyThinnings:0,lightThinnings:0,firstHitTests:0,shells:0,positiveDeficit:0,nestedPartitions:0,chargeTests:0};
function bank(E,n,D){let indeg=Array(n).fill(0);for(let [s,t] of E)indeg[t]++;let H=E.filter(([s,t])=>indeg[t]>=D),Q=E.filter(([s,t])=>indeg[t]<D),Y=new Set(H.map(e=>e[1]));ok(Y.size*D<=E.length,"heavy target count");let HH=H.filter(([s])=>!Y.has(s));ok(HH.length>=H.length-Y.size,"heavy source loss");ok(new Set(HH.map(e=>e[0])).size==HH.length&&HH.every(([s,t])=>!Y.has(s)&&Y.has(t)),"heavy tips");stats.heavyThinnings++;
 let chosen=[],seen=new Set;for(let [s,t] of Q)if(!seen.has(s)&&!seen.has(t)){seen.add(s);seen.add(t);chosen.push([s,t])}ok(chosen.length*2*D>=Q.length,"light matching");ok(new Set(chosen.flat()).size==2*chosen.length,"light tips");stats.lightThinnings++;stats.directedBanks++}
for(let n=2;n<=6;n++){function rec(i,E){if(i==n){for(let D=2;D<=n;D++)bank(E,n,D);return}rec(i+1,E);for(let j=0;j<n;j++)if(i!=j)rec(i+1,E.concat([[i,j]]))}rec(0,[])}
let seed=284179;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function mkAdj(n,es){let A=Array.from({length:n},()=>[]);for(let [s,t] of es){A[s].push(t);A[t].push(s)}return A}
function maxGaps(A,feet){let best=0,from=new Map;for(let s of feet){let m=0;function dfs(v,S,len){for(let w of A[v])if(!(S>>w&1)){if(feet.has(w)){m=Math.max(m,len+1);continue}dfs(w,S|1<<w,len+1)}}dfs(s,1<<s,0);from.set(s,m);best=Math.max(best,m)}return {best,from}}
for(let k=0;k<3500;k++){let nw=1+k%7,nf=2+(k%5),n=nw+nf,es=[];for(let i=1;i<nw;i++)es.push([i,Math.floor(rnd()*i)]);for(let i=0;i<nw;i++)for(let j=i+1;j<nw;j++)if(!es.some(([a,b])=>a==j&&b==i)&&rnd()<0.22)es.push([i,j]);for(let v=nw;v<n;v++){es.push([v,Math.floor(rnd()*nw)]);for(let w=0;w<nw;w++)if(!es.some(([a,b])=>a==v&&b==w)&&rnd()<0.2)es.push([v,w])}let {best,from}=maxGaps(mkAdj(n,es),new Set(Array.from({length:nf},(_,i)=>i+nw)));for(let [x,m] of from){ok(2*m>=best,"first hit longer half");stats.firstHitTests++}}
function cycleMasks(A,L){let S=new Set;for(let s=0;s<A.length;s++){function dfs(v,M,p){for(let w of A[v]){if(w==s&&p>=L){S.add(M);continue}if(w>s&&!(M>>w&1))dfs(w,M|1<<w,p+1)}}dfs(s,1<<s,1)}return [...S]}
function packer(cycles){let memo=new Map([[0,[]]]);return function solve(M){if(memo.has(M))return memo.get(M);let bit=M&-M,best=solve(M^bit);for(let C of cycles)if((C&bit)&&(C&M)==C){let rest=solve(M^C);if(rest.length+1>best.length)best=[C,...rest]}memo.set(M,best);return best}}
for(let k=0;k<1250;k++){let n=5+k%5,all=(1<<n)-1,es=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<0.36)es.push([i,j]);let A=mkAdj(n,es),cycles=cycleMasks(A,4),solve=packer(cycles),X=Math.floor(rnd()*(1<<n))&Math.floor(rnd()*(1<<n)),P=solve(all&~X),R=5,short=P.filter(c=>pc(c)<=R),assigned=new Set;
 // Partition into nested peel shells; shell boundary protected against all outside contacts.
 let groups=1+Math.floor(rnd()*n),lab=Array.from({length:n},()=>Math.floor(rnd()*groups));
 for(let g=0;g<groups;g++){let V=0;for(let i=0;i<n;i++)if(lab[i]==g)V|=1<<i;if(!V)continue;let Y=X&V;for(let i=0;i<n;i++)if((V>>i&1)&&A[i].some(j=>!(V>>j&1)))Y|=1<<i;
 // Optionally protect a further contact.
 for(let i=0;i<n;i++)if((V>>i&1)&&rnd()<0.1)Y|=1<<i;
 let U=V&~Y,Q=P.filter(c=>(c&U)==c),local=solve(U),d=pc(Y&~X);
 ok(local.length<=Q.length+d,"packing restriction deficit");if(local.length>Q.length)stats.positiveDeficit++;
 for(let C of Q)if(pc(C)<=R){ok(!assigned.has(C),"no double count");assigned.add(C)}
 stats.shells++}
 ok(assigned.size<=short.length,"short member mass");stats.nestedPartitions++}
for(let k=0;k<10000;k++){let N=1+Math.floor(rnd()*40),K=0,U=0,sum=0,cs=0;for(let i=0;i<N;i++){let a=1+Math.floor(rnd()*1000),b=Math.floor(rnd()*100000);K+=a;U+=b;sum+=a+Math.sqrt(a*b);cs+=Math.sqrt(a*(a+b))}ok(sum<=K+Math.sqrt(K*U)+1e-7,"Cauchy");ok(cs<=Math.sqrt(K*(K+U))+1e-7,"quadratic charge");stats.chargeTests++}
console.log(JSON.stringify(stats));
