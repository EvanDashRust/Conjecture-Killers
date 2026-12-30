// Pass 501: finite weighted root census in the first phase-zero price range.
// For bill=h, all internal path prices in units h are 1 or 3, terminal leads h/2.
// All reported graphs are logical necessary-condition fixtures, not counterexamples.
const assert=(b,m)=>{if(!b)throw Error(m)};
const pop=x=>{let c=0;for(;x;x&=x-1)c++;return c};
const X=[0,1],Y=[2,3],basePhase=[0,0,1,1],cat=[];
for(let k=1;k<=2;k++)for(let m=0;m<1<<k;m++){
 const phase=[...basePhase,...Array.from({length:k},(_,i)=>(m>>i)&1)];
 const masks=Array.from({length:16},(_,i)=>i).filter(x=>pop(x)>=4-k);
 for(let A of masks)for(let B of k===1?[0]:masks){
  if(pop(A|B)<3)continue;
  if(k===2&&(A>B||A===B&&phase[4]>phase[5]))continue;
  let ed=[],nm=[A,B],resources=0,overlap=false;
  for(let j=0;j<k;j++){
   for(let s=0;s<2;s++)if((nm[j]&(3<<(2*s)))===(3<<(2*s))){
    const w=phase[4+j]===s?2:1,key=1<<(2*s+w-1);
    if(resources&key)overlap=true;resources|=key;
   }
   for(let u=0;u<4;u++)if(nm[j]>>u&1)ed.push([u,4+j,phase[u]===phase[4+j]?2:1]);
  }
  if(overlap)continue;
  if(k===2)ed.push([4,5,phase[4]===phase[5]?2:1]);
  let adj=Array.from({length:4+k},()=>[]);ed.forEach(([u,v,w],i)=>{adj[u].push([v,w,i]);adj[v].push([u,w,i])});
  let bad=false,ue=new Set();
  for(let x of X){let seen=new Set([x]);function dfs(u,L,ss){for(let [v,w,i] of adj[u])if(!seen.has(v)){
   if(v<4){if(Y.includes(v)){if(L+w>3||(L+w)%2===0)bad=true;else for(let j of [...ss,i])ue.add(j)}}
   else{seen.add(v);dfs(v,L+w,[...ss,i]);seen.delete(v)}
  }}dfs(x,0,[])}
  if(bad)continue; assert(ue.size===ed.length,"catalog edge coverage");
  assert(resources!==0,"component lacks pair resource");
  cat.push({k,phase:phase.slice(4),A,B,ed,resources});
 }
}
const counts={componentNodes:0,componentReject:0,directNodes:0,cycleReject:0,pathReject:0,finalGraphs:0,lowDegree:0,not3conn:0,survivors:0};
const samples=[];
let adj=Array.from({length:14},()=>[]); // 4 feet, a=4,b=5, at most 8 nonports
const a=4,b=5;
function add(u,v,w){adj[u].push([v,w]);adj[v].push([u,w])}
function del(u,v){assert(adj[u].at(-1)[0]===v&&adj[v].at(-1)[0]===u,"undo order");adj[u].pop();adj[v].pop()}
add(a,0,1);add(a,1,1);add(b,2,1);add(b,3,1);
function isPow(x){return x>=4&&(x&(x-1))===0}
function wouldCycle(u,v,w,limit){
 let found=false;
 function dfs(x,d,seen){
  if(found)return;
  if(x===v){if(isPow(d+w))found=true;return;}
  for(let [y,p] of adj[x])if(y<limit&&!(seen&(1<<y)))dfs(y,d+p,seen|(1<<y));
 }
 dfs(u,0,1<<u);return found;
}
function goodPaths(limit){
 let good=true;
 function dfs(x,d,seen){
  if(!good)return;
  if(x===b){if(d!==4&&d!==8)good=false;return}
  for(let [y,p] of adj[x])if(y<limit&&!(seen&(1<<y)))dfs(y,d+p,seen|(1<<y));
 }
 dfs(a,0,1<<a);return good;
}
function connWithout(limit,u,v){
 let s=0;while(s===u||s===v)s++;
 let seen=new Set([s]),q=[s];
 for(let i=0;i<q.length;i++){
  let x=q[i],nb=adj[x].map(z=>z[0]);if(x===a)nb.push(b);if(x===b)nb.push(a);
  for(let y of nb)if(y<limit&&y!==u&&y!==v&&!seen.has(y)){seen.add(y);q.push(y)}
 }
 return seen.size===limit-2;
}
const pairs=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pairs.push([i,j,basePhase[i]===basePhase[j]?[0,4]:[0,2,6]]);
function direct(i,lim,chosen){
 counts.directNodes++;
 if(i===pairs.length){
  counts.finalGraphs++;
  // cap adds one degree to each terminal only; interior all >=3.
  if(Array.from({length:lim},(_,u)=>u).some(u=>adj[u].length+((u===a||u===b)?1:0)<3)){counts.lowDegree++;return}
  for(let u=0;u<lim;u++)for(let v=u+1;v<lim;v++)if(!connWithout(lim,u,v)){counts.not3conn++;return}
  counts.survivors++;if(samples.length<5)samples.push({lim,chosen,adj:adj.slice(0,lim).map(z=>z.slice())});return;
 }
 let [u,v,ws]=pairs[i];
 for(let w of ws){
  if(!w){direct(i+1,lim,chosen);continue}
  if(wouldCycle(u,v,w,lim)){counts.cycleReject++;continue}
  add(u,v,w);
  if(goodPaths(lim))direct(i+1,lim,chosen);else counts.pathReject++;
  del(u,v);
 }
}
function comp(start,lim,mask,chosen){
 counts.componentNodes++;
 direct(0,lim,chosen);
 if(chosen.length>=4)return;
 for(let j=start;j<cat.length;j++){
  let z=cat[j];if(z.resources&mask)continue;
  const map=u=>u<4?u:lim+(u-4),ee=z.ed.map(([u,v,w])=>[map(u),map(v),2*w]);
  let m=0,ok=true;
  for(let [u,v,w] of ee){
   if(wouldCycle(u,v,w,lim+z.k)){ok=false;counts.cycleReject++;break}
   add(u,v,w);m++;
  }
  if(ok&&goodPaths(lim+z.k))comp(j+1,lim+z.k,mask|z.resources,[...chosen,j]);
  else if(ok)counts.pathReject++;
  if(!ok)counts.componentReject++;
  for(let i=m-1;i>=0;i--)del(ee[i][0],ee[i][1]);
 }
}
comp(0,6,0,[]);
console.log("Component catalogue: "+cat.length+" (singleton "+cat.filter(z=>z.k===1).length+", pair "+cat.filter(z=>z.k===2).length+")");
console.log(JSON.stringify(counts));
console.log("Survivor samples "+JSON.stringify(samples));
assert(counts.survivors===0,"first-range root remains");
console.log("No admissible single-band short-root graph in the necessary-condition census.");


// Additional controls: local end path bound and global ordered multi-band payment.
let seed501=501;function rnd501(n){seed501^=seed501<<13;seed501^=seed501>>>17;seed501^=seed501<<5;return(seed501>>>0)%n}
function root3(J,entry,exit){
 const n=J.length,a=n,b=n+1,aa=Array.from({length:n+2},()=>new Set());
 function e(u,v){aa[u].add(v);aa[v].add(u)}
 for(let u=0;u<n;u++)for(let [v] of J[u])if(u<v)e(u,v);
 e(a,b);for(let x of entry)e(a,x);for(let y of exit)e(b,y);
 for(let i=0;i<n+2;i++)for(let j=i+1;j<n+2;j++){
  let root=0;while(root===i||root===j)root++;
  let seen=new Set([root]),q=[root];for(let l=0;l<q.length;l++)for(let x of aa[q[l]])if(x!==i&&x!==j&&!seen.has(x)){seen.add(x);q.push(x)}
  if(seen.size!==n)return false;
 }
 return true;
}
function allCosts(J,x,y){let out=[],seen=new Set([x]);function f(v,w){if(v===y){out.push(w);return;}for(let [u,c] of J[v])if(!seen.has(u)){seen.add(u);f(u,w+c);seen.delete(u)}}f(x,0);return out}
let endTop=0,endSame=0;
for(let n=2;n<=4;n++){
 let E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);
 for(let mask=0;mask<1<<E.length;mask++){
  let J=Array.from({length:n},()=>[]);
  E.forEach(([u,v],i)=>{if(mask>>i&1){J[u].push([v,1]);J[v].push([u,1])}});
  for(let X of E)for(let Y of E)if(root3(J,X,Y)){
   for(let y of Y){
    let paths=[...allCosts(J,X[0],y),...allCosts(J,X[1],y)];
    assert(paths.length>=2,"end paths missing");endTop++;
    if(paths.every(x=>x%2===paths[0]%2)){assert(Math.max(...paths)>=2,"end bound");endSame++}
   }
  }
 }
}
function pick2(n){let a=rnd501(n),b=rnd501(n-1);if(b>=a)b++;return[a,b]}
let chain=0,chainRoutes=0,odd=0,eq=0;
for(let trial=0;trial<1000;trial++){
 const q=2+rnd501(4),g=2**(2+rnd501(4)),h=g/2,A=1+rnd501(2),B=1+rnd501(2);
 let bands=[],enter=[],leave=[],phases=[];
 for(let j=0;j<q;j++){
  let n=2+rnd501(3),X=pick2(n),Y=pick2(n),J,tries=0;
  while(n>2&&X.every(x=>Y.includes(x)))Y=pick2(n);
  do{
   J=Array.from({length:n},()=>[]);
   for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(rnd501(4)!==0||tries>=30){J[u].push([v,1]);J[v].push([u,1])}
   tries++;assert(tries<33,"impossible local feet");
  }while(!root3(J,X,Y));
  let phi=Array.from({length:n},()=>rnd501(2)*h);
  if(j===0)phi[X[1]]=phi[X[0]];
  if(j===q-1)phi[Y[1]]=phi[Y[0]];
  J=J.map((ng,u)=>ng.map(([v])=>[v,phi[v]===phi[u]?g:h])); // exact positive representative
  bands.push(J);enter.push(X);leave.push(Y);phases.push(phi);
 }
 let sigma=[],seam=[];
 for(let j=0;j<q-1;j++){
  let s=j<q-2?rnd501(g):((-(A+B+sigma.reduce((a,b)=>a+b,0)+phases[q-1][leave[q-1][0]]-phases[0][enter[0][0]]))%g+g)%g;
  sigma.push(s);
  seam.push([0,1].map(i=>{let x=leave[j][i],y=enter[j+1][i];let w=((s+phases[j+1][y]-phases[j][x])%g+g)%g;return w===0?g:w}));
 }
 let all=[],P=0;
 function rec(j,i,w){
  for(let k=0;k<2;k++)for(let u of allCosts(bands[j],enter[j][i],leave[j][k])){
   if(j===q-1){let z=w+u+B;assert(z%g===0,"phase route");all.push(z);P=Math.max(P,z)}
   else rec(j+1,k,w+u+seam[j][k]);
  }
 }
 rec(0,0,A);rec(0,1,A);
 assert(P>=g*Math.ceil((q+3)/2),"rounded multi-band bound");
 if(q%2){assert(P>=g*((q+5)/2),"odd-band extra price");odd++}
 if(P===g*Math.ceil((q+3)/2))eq++;
 chain++;chainRoutes+=all.length;
}
console.log("Exhaustive local end topology tests "+endTop+"; equal-parity cases "+endSame);
console.log("Ordered 3-connected-local phase-zero fixtures "+chain+"; complete route choices "+chainRoutes+"; odd-band tests "+odd+"; rounded equality hits "+eq);
console.log("All supplementary controls passed.");
