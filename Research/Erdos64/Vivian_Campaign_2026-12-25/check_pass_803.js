// Pass 803: literal geometric controls for all-scale matching countercontrols.
let seed=0xa31c4fed;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
const stats={heights:0,differenceMasks:0,quartetCycles:0,maxHeight:0,randomBanks:0,bankRecords:0,siblingPathComponents:0,siblingCycleComponents:0,physicalSites:0,affineBanks:0,affineOrbits:0,affineC8:0,affineC16:0};
function fail(x,msg){if(!x)throw Error(msg)}
function isPower(n){return n>=4&&(n&(n-1))===0}
function qlist(h){let q=[];for(let p=2;p<h;p*=2)q.push(h-p);return q.sort((a,b)=>a-b)}
function swapMap(h){let L=h-2,perm=Array.from({length:L},(_,i)=>i);for(let q of qlist(h)){fail(q>=2&&q<=L,"bad center");[perm[q-2],perm[q-1]]=[perm[q-1],perm[q-2]]}return perm;}
function map(x,p){let y=0;for(let i=0;i<p.length;i++)if(x>>i&1)y|=1<<p[i];return y}
function first(x){return 32-Math.clz32(x&-x)}
function graph(L,records){let G=[new Set],par=[-1],sides=[],depth=[0];function edge(a,b){G[a].add(b);G[b].add(a)}function v(p){let k=G.length;G.push(new Set);par.push(p);depth.push(p<0?null:depth[p]+1);if(p>=0)edge(k,p);return k;}
 for(let side=0;side<2;side++){let lev=[v(0)];for(let i=0;i<L;i++){let T=Array(2*lev.length);for(let j=0;j<lev.length;j++){T[j]=v(lev[j]);T[j+(1<<i)]=v(lev[j]);}lev=T;}sides.push(lev)}
 let M=[];for(let [x,y] of records){let w=v(-1),a=sides[0][x],b=sides[1][y];edge(a,w);edge(b,w);M.push([a,w,b]);}return {G,par,sides,M,depth}}
function treePath(g,a,b){let aa=[],bb=[],u=a,w=b;while(u!==-1){aa.push(u);u=g.par[u]}while(w!==-1){bb.push(w);w=g.par[w]}let set=new Set(aa),c=bb.find(v=>set.has(v));return aa.slice(0,aa.indexOf(c)+1).concat(bb.slice(0,bb.indexOf(c)).reverse());}
function cycleCheck(g,P,closed,len){fail(P.length===(closed?len+1:len+1),"path length");if(closed)fail(P[0]===P.at(-1)&&new Set(P.slice(0,-1)).size===len,"nonsimple cycle");else fail(new Set(P).size===P.length,"nonsimple path");for(let i=1;i<P.length;i++)fail(g.G[P[i-1]].has(P[i]),"nonphysical edge")}
for(let h=5;h<=20;h++){if(isPower(h)||isPower(h-1))continue;let L=h-2,p=swapMap(h),N=1<<L;fail(!isPower(2*h),"single connector cycle");for(let x=1;x<N;x++){let dA=first(x),dB=first(map(x,p));fail(!isPower(4*h-2*(dA+dB)),"pair target");stats.differenceMasks++;}stats.heights++;stats.maxHeight=Math.max(stats.maxHeight,h);
 if(h<=12){let records=Array.from({length:N},(_,x)=>[x,map(x,p)]),g=graph(L,records);
 for(let q of qlist(h)){let a=0,b=1<<(q-1),c=(1<<(q-2))|b,d=1<<(q-2),order=[a,b,c,d]; // A pairs (a,b),(c,d); B pairs (b,c),(d,a).
 let P=[g.M[a][2],g.M[a][1],g.M[a][0]];for(let i=0;i<4;i++){let j=(i+1)%4,s=i%2===0?0:2,u=order[i],v=order[j];P.push(...treePath(g,g.M[u][s],g.M[v][s]).slice(1));if(j!==0)P.push(g.M[v][1],g.M[v][2-s]);}
 let length=8*(h-q);cycleCheck(g,P,true,length);fail(isPower(length),"quartet not dyadic");stats.quartetCycles++;}}
}
function siblingAudit(L,records){let g=graph(L,records),N=1<<L,flip=1<<(L-1),A=new Map(records.map(([x],i)=>[x,i])),B=new Map(records.map(([,y],i)=>[y,i])),adj=records.map(([x,y])=>[A.get(x^flip)??-1,B.get(y^flip)??-1]),seen=new Set,usedPhys=new Set,cycles=[],paths=[],u=0;for(let p of adj)u+=p.filter(x=>x<0).length;
 for(let v=0;v<records.length;v++)if(!seen.has(v)){let Q=[v];seen.add(v);for(let w of Q)for(let s of adj[w])if(s>=0&&!seen.has(s)){seen.add(s);Q.push(s)}
 let start=Q.find(w=>adj[w].includes(-1))??Q[0],closed=!adj[start].includes(-1),slot=closed?0:adj[start][0]<0?1:0,head=2-2*slot,tail=2*slot,P=[g.M[start][head],g.M[start][1],g.M[start][tail]],w=start,steps=0;
 while(adj[w][slot]>=0){let z=adj[w][slot];P.push(...treePath(g,g.M[w][tail],g.M[z][tail]).slice(1));steps++;if(z===start){fail(closed,"unexpected close");break;}P.push(g.M[z][1],g.M[z][2-tail]);slot^=1;tail=2*slot;w=z;fail(steps<=Q.length,"loop too long")}
 fail(steps===Q.length-(closed?0:1),"component traversal size");let len=closed?4*Q.length:4*Q.length-2;cycleCheck(g,P,closed,len);for(let v of closed?P.slice(0,-1):P){fail(!usedPhys.has(v),"lifts not disjoint");usedPhys.add(v)}if(closed)cycles.push(Q.length);else paths.push(Q.length);}
 fail(2*paths.length===u,"path endpoints");stats.physicalSites+=usedPhys.size;stats.siblingPathComponents+=paths.length;stats.siblingCycleComponents+=cycles.length;return {cycles,paths};}
for(let t=0;t<300;t++){let L=2+rnd(6),N=1<<L,P=Array.from({length:N},(_,i)=>i);for(let i=N-1;i>0;i--){let j=rnd(i+1);[P[i],P[j]]=[P[j],P[i]];}let records=P.map((y,x)=>[x,y]).filter(()=>rnd(4)>0);let a=siblingAudit(L,records);stats.randomBanks++;stats.bankRecords+=records.length;}
for(let t=0;t<150;t++){let L=2+rnd(7),N=1<<L,bias=rnd(N),ops=[];for(let j=0;j<L*3;j++){let a=rnd(L),b=rnd(L);if(a!==b)ops.push([a,b]);}function linear(x){for(let [a,b] of ops)if(x>>a&1)x^=1<<b;return x^bias;}let records=Array.from({length:N},(_,x)=>[x,linear(x)]),a=siblingAudit(L,records);fail(a.paths.length===0&&a.cycles.every(x=>x===2||x===4),"affine sibling action not commuting");stats.affineBanks++;stats.affineOrbits+=a.cycles.length;stats.affineC8+=a.cycles.filter(x=>x===2).length;stats.affineC16+=a.cycles.filter(x=>x===4).length;}
console.log(JSON.stringify(stats));
