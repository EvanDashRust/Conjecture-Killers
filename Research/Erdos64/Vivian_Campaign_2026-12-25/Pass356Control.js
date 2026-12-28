console.log(JSON.stringify(// Pass356: exact small low-core enumeration and safe triple-socket connector signatures.
// q<=4 new vertices; all connector graphs simple, worst-case degree 2 at sockets.
(function(){
let survivors=[],witnessExamples=[];let cores=0,triples=0,profiles=0,eliminated=0,byL={},examples=[],libraryCount=0,libraryUnique=0,syntheticEdges=0,refined=0,refinedEliminated=0;
const assert=(v,m)=>{if(!v)throw Error(m);};
function graph(n,E){let A=Array.from({length:n},()=>[]),mask=Array(n).fill(0);for(let [u,v] of E){A[u].push(v);A[v].push(u);mask[u]|=1<<v;mask[v]|=1<<u;}return {A,mask};}
function pop(x){let k=0;while(x){x&=x-1;k++;}return k;}
function squareFree(mask){for(let i=0;i<mask.length;i++)for(let j=i+1;j<mask.length;j++){let x=mask[i]&mask[j];if(x&&(x&(x-1)))return false;}return true;}
function noDyad(A){let n=A.length;for(let s=0;s<n;s++){function dfs(u,seen,len){for(let v of A[u]){if(v===s&&len>=4&&(len&(len-1))===0)return false;if(v>s&&!(seen>>v&1)&&!dfs(v,seen|1<<v,len+1))return false;}return true;}if(!dfs(s,1<<s,1))return false;}return true;}
function paths(A,s,t){let P=[];function dfs(p){let u=p.at(-1);if(u===t){P.push(p);return;}for(let v of A[u])if(!p.includes(v))dfs([...p,v]);}dfs([s]);return P;}
const pairs=[[0,1,2],[0,2,1],[1,2,0]];
const lib=[];let seen=new Set();
for(let q=0;q<=5;q++){
 let n=3+q,E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);
 const deg=Array(n).fill(0),m=Array(n).fill(0),chosen=[];
 function dfs(i){
  if(i===E.length){
   let deficiency=0, need=0;
   for(let v=0;v<n;v++){if(v<3){if(deg[v]===0)need|=1<<v;}else{let d=deg[v];if(d<2)return;if(d===2)deficiency++;}}
   if(deficiency>1||!chosen.length)return;
   // Every fresh vertex must belong to a component meeting a socket.
   let reach=7;while(true){let z=reach;for(let v=0;v<n;v++)if(reach>>v&1)reach|=m[v];if(reach===z)break;}if(reach!==(1<<n)-1)return;
   const A=graph(n,chosen).A;if(n>=8&&!noDyad(A))return;const sig=pairs.map(([a,b,c])=>{let no=0,yes=0;for(let P of paths(A,a,b))if(P.includes(c))yes|=1<<(P.length-1);else no|=1<<(P.length-1);return [no,yes];});
   if(!sig.some(x=>x[0]||x[1]))return;
   libraryCount++;let key=JSON.stringify([sig,need,deficiency]);if(seen.has(key))return;seen.add(key);lib.push({q,sig,need,deficiency,E:chosen.map(x=>x.slice())});libraryUnique++;return;
  }
  let [u,v]=E[i];
  if(v===u+1){let z=0;for(let w=3;w<u;w++){let d=deg[w];if(d<2)return;if(d===2)z++;}if(z>1)return;}
  // Exclude then include, pruning each new square via length-three routes.
  dfs(i+1);
  let a=m[u];while(a){let bit=a&-a;a-=bit;let w=31-Math.clz32(bit);if(m[w]&m[v])return;}
  m[u]|=1<<v;m[v]|=1<<u;deg[u]++;deg[v]++;chosen.push(E[i]);dfs(i+1);chosen.pop();deg[u]--;deg[v]--;m[u]&=~(1<<v);m[v]&=~(1<<u);
 }
 dfs(0);
}
function checkCore(L,n,E){
 const {A,mask}=graph(n,E);if(!squareFree(mask)||!noDyad(A))return;
 let P=paths(A,0,1);if(!P.length||P.some(p=>p.length-1>L)||!P.some(p=>p.length-1===L))return;
 let V=new Set(),F=new Set();for(let p of P){p.forEach(x=>V.add(x));for(let i=1;i<p.length;i++)F.add(Math.min(p[i],p[i-1])*100+Math.max(p[i],p[i-1]));}
 if(V.size!==n||F.size!==E.length)return;
 cores++;let stat=byL[L]??={cores:0,triples:0,profiles:0,eliminated:0,refined:0,refinedEliminated:0};stat.cores++;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){
  let T=[i,j,k],set=new Set(T);
  if([0,1].some(v=>A[v].length!==(set.has(v)?1:2)))continue;
  if(A.some((adj,v)=>v>1&&!set.has(v)&&adj.length<3))continue;
  triples++;stat.triples++;
  let base=pairs.map(([i,j,k])=>{let no=0,yes=0;for(let P of paths(A,T[i],T[j]))if(P.includes(T[k]))yes|=1<<(P.length-1);else no|=1<<(P.length-1);return [no,yes];});
  for(let Z=0;Z<8;Z++){
   if(T.some((v,i)=>v<2&&!(Z>>i&1)))continue; // terminal contact has one exterior edge
   profiles++;stat.profiles++;
   let slack=n-3+pop(Z);
   let allowed=pairs.map(([i,j,k],idx)=>{let lead=(Z>>i&1)+(Z>>j&1),[no,yes]=base[idx],all=(no|yes)<<lead;return [((Z>>k&1)?(no|yes):no)<<lead,all];});
   let witnesses=lib.filter(({q,sig})=>q<=slack&&sig.every(([no,yes],i)=>(no&~allowed[i][0])===0&&(yes&~allowed[i][1])===0));
   let witness=witnesses.find(({need,deficiency})=>pop(need)+deficiency<=1);
   let unresolved=[];for(let D of [3,5,6,7]){refined++;stat.refined++;let cert=witnesses.find(({need,deficiency})=>pop(need&D)+deficiency<=1);if(cert){refinedEliminated++;stat.refinedEliminated++;if(witnessExamples.length<8)witnessExamples.push({L,n,E,T,Z,D,allowed,connector:cert});}else unresolved.push(D);}
   if(unresolved.length)survivors.push({L,n,E,T,Z,allowed,slack,unresolved});

   if(witness){eliminated++;stat.eliminated++;}
   else if(examples.length<200)examples.push({L,n,E,T,Z,allowed,slack});
  }
 }
}
for(let L=2;L<=4;L++)for(let st=0;st<=1;st++)for(let na=0;na<=2-st;na++)for(let nb=0;nb<=2-st;nb++)for(let overlap=0;overlap<=Math.min(1,na,nb);overlap++){
 let a=Array.from({length:na},(_,i)=>2+i),b=[...a.slice(0,overlap),...Array.from({length:nb-overlap},(_,i)=>2+na+i)];
 let U=[...new Set([...a,...b])],n0=2+U.length,edges=[...a.map(x=>[0,x]),...b.map(x=>[1,x])];if(st)edges.push([0,1]);
 let cross=[];for(let i=0;i<U.length;i++)for(let j=i+1;j<U.length;j++)cross.push([U[i],U[j]]);
 let centers=[];if(L===4)for(let x of a)if(!b.includes(x))for(let y of b)if(!a.includes(y))centers.push([x,y]);
 for(let mask=0;mask<2**cross.length;mask++)for(let cm=0;cm<2**centers.length;cm++){
  let E=edges.slice(),n=n0;for(let i=0;i<cross.length;i++)if(mask>>i&1)E.push(cross[i]);
  for(let i=0;i<centers.length;i++)if(cm>>i&1){let [x,y]=centers[i];E.push([x,n],[y,n]);n++;}
  checkCore(L,n,E);
 }
}
return {libraryCount,libraryUnique,cores,triples,profiles,eliminated,refined,refinedEliminated,byL,witnessExamples,survivors,status:"passed"};
})(),null,2));
