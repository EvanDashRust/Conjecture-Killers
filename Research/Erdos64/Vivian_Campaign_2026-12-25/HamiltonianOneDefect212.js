// Three verified-prefix search variants; final checkpoint resumes with makeCBJ().search(checkpoint, milliseconds, {lookahead:3,learn:true}).
const makeLiteral=function HamiltonianOneDefect(){
const powers=[4,8,16,32],isPower=x=>powers.includes(x);
function make(n,out=[],unmatched=-1){
 const N=n+(out.length?1:0),adj=Array.from({length:N},()=>[]);
 const link=(u,v)=>{adj[u].push(v);adj[v].push(u)};
 for(let i=0;i<n;i++)link(i,(i+1)%n);
 for(const v of out)link(n,v);
 const occupied=new Set(out);if(unmatched>=0)occupied.add(unmatched);
 let free=Array.from({length:n},(_,i)=>i).filter(i=>!occupied.has(i));
 let cand=[],inc=Array.from({length:n},()=>[]);
 function path(u,v,lim){
  function go(i,d,lo,hi){
   if(i===v)return (lim===0?isPower(d+1):d===lim);
   if(d>=(lim||31))return false;
   let a=adj[i];for(let j=0;j<a.length;j++){let t=a[j],word=t<32?lo:hi,bit=1<<(t&31);if(word&bit)continue;
    if(go(t,d+1,t<32?lo|bit:lo,t<32?hi:hi|bit))return true;
   }return false;
  }
  return go(u,0,u<32?1<<u:0,u<32?0:1<<(u-32));
 }
 for(let i=0;i<free.length;i++)for(let j=i+1;j<free.length;j++){
  let u=free[i],v=free[j];if(adj[u].includes(v)||path(u,v,0))continue;
  let id=cand.length;cand.push([u,v]);inc[u].push(id);inc[v].push(id);
 }
 let conf=cand.map(()=>[]);
 function between(a,b){return (b-a+n)%n}
 function two(a,b){
   const [u,v]=a,[w,x]=b,ends=[u,v,w,x].sort((a,b)=>a-b),g=ends.map((e,i)=>between(e,ends[(i+1)%4]));
   // Both disjoint rim-arc matchings; reject if the arcs connect alternate chords.
   let A=ends.map(e=>e===u||e===v?0:1);
   return A[0]!==A[1]&&A[2]!==A[3]&&isPower(g[0]+g[2]+2)||A[1]!==A[2]&&A[3]!==A[0]&&isPower(g[1]+g[3]+2);
 }
 for(let i=0;i<cand.length;i++){
  let [u,v]=cand[i];if(out.length)link(u,v);
  for(let j=i+1;j<cand.length;j++){let [w,x]=cand[j];
   if(u===w||u===x||v===w||v===x||two(cand[i],cand[j])||out.length&&path(w,x,0)){conf[i].push(j);conf[j].push(i)}
  }if(out.length){adj[u].pop();adj[v].pop()}
 }
 return {n,N,adj,free,cand,inc,conf,path};
}
function search(input,limit=1000){
 let {n,out,unmatched,prefix=[],pending=null,stats=null}=input;let p=make(n,out,unmatched),{N,adj,free,cand,inc,conf,path}=p;
 let live=new Uint8Array(cand.length).fill(1),counts=new Int16Array(n),used=new Uint8Array(n).fill(1);
 for(let v of free){used[v]=0;counts[v]=inc[v].length}
 let stack=[],undo=[],st=stats||{nodes:0,dead:0,checks:0,bad:0,complete:0,matchingDead:0,maxDepth:0};let remain=free.length;
 function remove(i){if(!live[i])return;live[i]=0;undo.push(i);let [u,v]=cand[i];counts[u]--;counts[v]--}
 function choose(i,verify=true){if(!live[i])return false;let [u,v]=cand[i];if(used[u]||used[v])return false;
  if(verify){st.checks++;if(path(u,v,3)||path(u,v,7)||path(u,v,15)||path(u,v,31)){st.bad++;return false}}
  let at=undo.length;remove(i);for(let j of conf[i])remove(j);used[u]=used[v]=1;remain-=2;adj[u].push(v);adj[v].push(u);stack.push([i,at]);return true
 }
 function unchoose(){let[i,at]=stack.pop(),[u,v]=cand[i];adj[u].pop();adj[v].pop();used[u]=used[v]=0;remain+=2;
  while(undo.length>at){let j=undo.pop(),[a,b]=cand[j];live[j]=1;counts[a]++;counts[b]++}
 }
 function next(){
  let v=-1,b=1e9;for(let i of free)if(!used[i]&&counts[i]<b){v=i;b=counts[i]}
  if(v<0)return null;if(!b)return [];
  let opts=inc[v].filter(i=>live[i]);opts.sort((i,j)=>{let a=cand[i],b=cand[j],x=a[0]===v?a[1]:a[0],y=b[0]===v?b[1]:b[0];return counts[x]-counts[y]||i-j});return opts;
 }
 const start=Date.now(),todo=pending||[prefix],rest=[];let found=null;
 while(todo.length){
  if(Date.now()-start>=limit)break;
  const root=todo.pop();let bad=false;
  for(let i of root)if(!choose(i,false)){bad=true;break}if(bad)throw Error('invalid saved path');
  function visit(){
   if(Date.now()-start>=limit){rest.push(stack.map(s=>s[0]));return}
   st.nodes++;st.maxDepth=Math.max(st.maxDepth,stack.length);
   if(!remain){st.complete++;found=stack.map(s=>cand[s[0]]);return}
   let opts=next();if(!opts.length){st.dead++;return}
   for(let i of opts){if(choose(i)){if(!found)visit();unchoose();if(found)return}}
  }
  visit();while(stack.length)unchoose();if(found)break;
 }
 return {n,out,unmatched,prefix,stats:st,pending:todo.concat(rest.reverse()),found,done:todo.length+rest.length===0&&!found,elapsed:Date.now()-start,candidates:cand.length};
}
return {make,search};
};
const makeLookahead=function HamiltonianOneDefect(){
const powers=[4,8,16,32],isPower=x=>powers.includes(x);
function make(n,out=[],unmatched=-1){
 const N=n+(out.length?1:0),adj=Array.from({length:N},()=>[]);
 const link=(u,v)=>{adj[u].push(v);adj[v].push(u)};
 for(let i=0;i<n;i++)link(i,(i+1)%n);
 for(const v of out)link(n,v);
 const occupied=new Set(out);if(unmatched>=0)occupied.add(unmatched);
 let free=Array.from({length:n},(_,i)=>i).filter(i=>!occupied.has(i));
 let cand=[],inc=Array.from({length:n},()=>[]);
 function path(u,v,lim){
  function go(i,d,lo,hi){
   if(i===v)return (lim===0?isPower(d+1):d===lim);
   if(d>=(lim||31))return false;
   let a=adj[i];for(let j=0;j<a.length;j++){let t=a[j],word=t<32?lo:hi,bit=1<<(t&31);if(word&bit)continue;
    if(go(t,d+1,t<32?lo|bit:lo,t<32?hi:hi|bit))return true;
   }return false;
  }
  return go(u,0,u<32?1<<u:0,u<32?0:1<<(u-32));
 }
 for(let i=0;i<free.length;i++)for(let j=i+1;j<free.length;j++){
  let u=free[i],v=free[j];if(adj[u].includes(v)||path(u,v,0))continue;
  let id=cand.length;cand.push([u,v]);inc[u].push(id);inc[v].push(id);
 }
 let conf=cand.map(()=>[]);
 function between(a,b){return (b-a+n)%n}
 function two(a,b){
   const [u,v]=a,[w,x]=b,ends=[u,v,w,x].sort((a,b)=>a-b),g=ends.map((e,i)=>between(e,ends[(i+1)%4]));
   // Both disjoint rim-arc matchings; reject if the arcs connect alternate chords.
   let A=ends.map(e=>e===u||e===v?0:1);
   return A[0]!==A[1]&&A[2]!==A[3]&&isPower(g[0]+g[2]+2)||A[1]!==A[2]&&A[3]!==A[0]&&isPower(g[1]+g[3]+2);
 }
 for(let i=0;i<cand.length;i++){
  let [u,v]=cand[i];if(out.length)link(u,v);
  for(let j=i+1;j<cand.length;j++){let [w,x]=cand[j];
   if(u===w||u===x||v===w||v===x||two(cand[i],cand[j])||out.length&&path(w,x,0)){conf[i].push(j);conf[j].push(i)}
  }if(out.length){adj[u].pop();adj[v].pop()}
 }
 return {n,N,adj,free,cand,inc,conf,path};
}
function search(input,limit=1000,options={}){
 let {n,out,unmatched,prefix=[],pending=null,stats=null}=input;let p=make(n,out,unmatched),{N,adj,free,cand,inc,conf,path}=p;
 let live=new Uint8Array(cand.length).fill(1),counts=new Int16Array(n),used=new Uint8Array(n).fill(1);
 for(let v of free){used[v]=0;counts[v]=inc[v].length}
 let stack=[],undo=[],st=stats||{nodes:0,dead:0,checks:0,bad:0,complete:0,matchingDead:0,maxDepth:0};let remain=free.length;
 function remove(i){if(!live[i])return;live[i]=0;undo.push(i);let [u,v]=cand[i];counts[u]--;counts[v]--}
 function badEdge(i){let [u,v]=cand[i];st.checks++;if(path(u,v,7)||path(u,v,15)||(!options.defer32&&path(u,v,31))){st.bad++;return true}return false}
 function undoTo(at){while(undo.length>at){let j=undo.pop(),[a,b]=cand[j];live[j]=1;counts[a]++;counts[b]++}}
 function choose(i,verify=true){if(!live[i])return false;let [u,v]=cand[i];if(used[u]||used[v])return false;
  if(verify&&badEdge(i))return false;
  let at=undo.length;remove(i);for(let j of conf[i])remove(j);used[u]=used[v]=1;remain-=2;adj[u].push(v);adj[v].push(u);stack.push([i,at]);return true
 }
 function unchoose(){let[i,at]=stack.pop(),[u,v]=cand[i];adj[u].pop();adj[v].pop();used[u]=used[v]=0;remain+=2;
  undoTo(at)
 }
 function next(){
  let vs=free.filter(i=>!used[i]).sort((a,b)=>counts[a]-counts[b]||a-b),v=-1,best=null,seen=new Set;
  if(!vs.length)return null;
  for(let i=0;i<Math.min(vs.length,options.lookahead||4);i++){
    let x=vs[i];if(!counts[x])return [];
    for(let id of inc[x])if(live[id]&&!seen.has(id)){seen.add(id);if(badEdge(id))remove(id);}
    let opts=inc[x].filter(id=>live[id]);if(!best||opts.length<best.length){best=opts;v=x}
    if(best.length<=1)break;
  }
  if(!best.length)return best;
  best=best.filter(i=>live[i]);
  best.sort((i,j)=>{let a=cand[i],b=cand[j],x=a[0]===v?a[1]:a[0],y=b[0]===v?b[1]:b[0];return counts[x]-counts[y]||i-j});return best;
 }
 const start=Date.now(),todo=pending||[prefix],rest=[];let found=null;
 while(todo.length){
  if(Date.now()-start>=limit)break;
  const root=todo.pop();let bad=false;
  for(let i of root)if(!choose(i,false)){bad=true;break}if(bad)throw Error('invalid saved path');
  function visit(){
   if(Date.now()-start>=limit){rest.push(stack.map(s=>s[0]));return}
   st.nodes++;st.maxDepth=Math.max(st.maxDepth,stack.length);
   if(!remain){st.complete++;if(options.defer32){let bad=false;for(let [i] of stack){let [u,v]=cand[i];let au=adj[u],av=adj[v],iu=au.indexOf(v),iv=av.indexOf(u);au.splice(iu,1);av.splice(iv,1);bad=path(u,v,31);au.splice(iu,0,v);av.splice(iv,0,u);if(bad)break}if(bad){st.final32=(st.final32||0)+1;return}}found=stack.map(s=>cand[s[0]]);return}
   let at=undo.length,opts=next();if(!opts.length){st.dead++;undoTo(at);return}
   for(let i of opts){if(choose(i,false)){if(!found)visit();unchoose();if(found)break}}undoTo(at);
  }
  visit();while(stack.length)unchoose();if(found)break;
 }
 return {n,out,unmatched,prefix,stats:st,pending:todo.concat(rest.reverse()),found,done:todo.length+rest.length===0&&!found,elapsed:Date.now()-start,candidates:cand.length};
}
return {make,search};
};
const makeCBJ=function HamiltonianOneDefect(){
const powers=[4,8,16,32],isPower=x=>powers.includes(x);
function make(n,out=[],unmatched=-1){
 const N=n+(out.length?1:0),adj=Array.from({length:N},()=>[]);
 const link=(u,v)=>{adj[u].push(v);adj[v].push(u)};
 for(let i=0;i<n;i++)link(i,(i+1)%n);
 for(const v of out)link(n,v);
 const occupied=new Set(out);if(unmatched>=0)occupied.add(unmatched);
 let free=Array.from({length:n},(_,i)=>i).filter(i=>!occupied.has(i));
 let cand=[],inc=Array.from({length:n},()=>[]);
 function path(u,v,lim){
  function go(i,d,lo,hi){
   if(i===v)return (lim===0?isPower(d+1):d===lim);
   if(d>=(lim||31))return false;
   let a=adj[i];for(let j=0;j<a.length;j++){let t=a[j],word=t<32?lo:hi,bit=1<<(t&31);if(word&bit)continue;
    if(go(t,d+1,t<32?lo|bit:lo,t<32?hi:hi|bit))return true;
   }return false;
  }
  return go(u,0,u<32?1<<u:0,u<32?0:1<<(u-32));
 }
 for(let i=0;i<free.length;i++)for(let j=i+1;j<free.length;j++){
  let u=free[i],v=free[j];if(adj[u].includes(v)||path(u,v,0))continue;
  let id=cand.length;cand.push([u,v]);inc[u].push(id);inc[v].push(id);
 }
 let conf=cand.map(()=>[]);
 function between(a,b){return (b-a+n)%n}
 function two(a,b){
   const [u,v]=a,[w,x]=b,ends=[u,v,w,x].sort((a,b)=>a-b),g=ends.map((e,i)=>between(e,ends[(i+1)%4]));
   // Both disjoint rim-arc matchings; reject if the arcs connect alternate chords.
   let A=ends.map(e=>e===u||e===v?0:1);
   return A[0]!==A[1]&&A[2]!==A[3]&&isPower(g[0]+g[2]+2)||A[1]!==A[2]&&A[3]!==A[0]&&isPower(g[1]+g[3]+2);
 }
 for(let i=0;i<cand.length;i++){
  let [u,v]=cand[i];if(out.length)link(u,v);
  for(let j=i+1;j<cand.length;j++){let [w,x]=cand[j];
   if(u===w||u===x||v===w||v===x||two(cand[i],cand[j])||out.length&&path(w,x,0)){conf[i].push(j);conf[j].push(i)}
  }if(out.length){adj[u].pop();adj[v].pop()}
 }
 return {n,N,adj,free,cand,inc,conf,path};
}

function search(input,limit=1000,options={}){
 const {n,out,unmatched,prefix=[],pending=null,stats=null}=input,p=make(n,out,unmatched),{N,adj,free,cand,inc,conf,path}=p;
 let live=new Uint8Array(cand.length).fill(1),counts=new Int16Array(n),used=new Uint8Array(n).fill(1),why=new Int32Array(cand.length),edgeMask=Array.from({length:N},()=>new Int32Array(N));
 for(let v of free){used[v]=0;counts[v]=inc[v].length}
 let stack=[],undo=[],st=stats||{nodes:0,dead:0,checks:0,bad:0,complete:0,matchingDead:0,maxDepth:0};let remain=free.length;
 st.jumps??=0;st.skipped??=0;st.nogoodHits??=0;st.nogoods??=0;
 let learned=Array.from({length:cand.length},()=>[]),depthOf=new Int8Array(cand.length).fill(-1);
 const record=(ids)=>{
  if(!options.learn)return;
  if(ids.length>6||ids.length===0)return;
  const uniq=ids.slice().sort((a,b)=>a-b);
  for(let id of uniq){let list=learned[id];if(list.length>=300)continue;let rest=uniq.filter(x=>x!==id);
   if(!list.some(t=>t.length===rest.length&&t.every((x,i)=>x===rest[i]))){list.push(rest);st.nogoods++}}
 }
 function fromMask(m){let ids=[];for(let i=0;i<stack.length;i++)if(m&(1<<i))ids.push(stack[i][0]);return ids}
 function remove(i,m){if(!live[i])return;live[i]=0;why[i]=m;undo.push(i);let [u,v]=cand[i];counts[u]--;counts[v]--}
 function undoTo(at){while(undo.length>at){let j=undo.pop(),[a,b]=cand[j];live[j]=1;why[j]=0;counts[a]++;counts[b]++}}
 function witnesses(u,v,lim){
  function go(i,d,lo,hi,m){
    if(i===v)return d===lim?m:-1;
    if(d>=lim)return -1;
    let a=adj[i];for(let j=0;j<a.length;j++){let t=a[j],word=t<32?lo:hi,bit=1<<(t&31);if(word&bit)continue;
      let k=go(t,d+1,t<32?lo|bit:lo,t<32?hi:hi|bit,m|edgeMask[i][t]);if(k>=0)return k;
    }return -1;
  }
  return go(u,0,u<32?1<<u:0,u<32?0:1<<(u-32),0);
 }
 function badReason(i){
  if(options.learn)for(let ids of learned[i]){let m=0,pass=true;for(let j of ids){let d=depthOf[j];if(d<0){pass=false;break}m|=1<<d}if(pass){st.nogoodHits++;return m}}
  let [u,v]=cand[i];st.checks++;
  for(let lim of (options.defer32?[7,15]:[7,15,31])){let m=witnesses(u,v,lim);if(m>=0){st.bad++;record([i,...fromMask(m)]);return m}}
  return -1;
 }
 function choose(i){if(!live[i])return false;let [u,v]=cand[i];if(used[u]||used[v])return false;
  let at=undo.length,d=stack.length,bit=1<<d;remove(i,bit);for(let j of conf[i])remove(j,bit);used[u]=used[v]=1;remain-=2;adj[u].push(v);adj[v].push(u);edgeMask[u][v]=edgeMask[v][u]=bit;depthOf[i]=d;stack.push([i,at]);return true
 }
 function unchoose(){let[i,at]=stack.pop(),[u,v]=cand[i];adj[u].pop();adj[v].pop();edgeMask[u][v]=edgeMask[v][u]=0;depthOf[i]=-1;used[u]=used[v]=0;remain+=2;undoTo(at)}
 function next(){
  let vs=free.filter(i=>!used[i]).sort((a,b)=>counts[a]-counts[b]||a-b),v=-1,best=null,seen=new Set;
  for(let i=0;i<Math.min(vs.length,options.lookahead||4);i++){
    let x=vs[i];if(!counts[x])return {v:x,opts:[]};
    for(let id of inc[x])if(live[id]&&!seen.has(id)){seen.add(id);let m=badReason(id);if(m>=0)remove(id,m);}
    let opts=inc[x].filter(id=>live[id]);if(!best||opts.length<best.length){best=opts;v=x}
    if(best.length<=1)break;
  }
  best=best.filter(i=>live[i]);
  best.sort((i,j)=>{let a=cand[i],b=cand[j],x=a[0]===v?a[1]:a[0],y=b[0]===v?b[1]:b[0];return counts[x]-counts[y]||i-j});return {v,opts:best};
 }
 const start=Date.now(),todo=pending||[prefix],rest=[];let found=null;
 while(todo.length){
  if(Date.now()-start>=limit)break;
  const root=todo.pop();
  for(let i of root)if(!choose(i))throw Error('invalid saved path');
  function visit(){
   if(Date.now()-start>=limit){rest.push(stack.map(s=>s[0]));return -1}
   st.nodes++;st.maxDepth=Math.max(st.maxDepth,stack.length);
   if(!remain){
    st.complete++;if(options.defer32){for(let [i] of stack){let [u,v]=cand[i];let au=adj[u],av=adj[v],iu=au.indexOf(v),iv=av.indexOf(u),bit=edgeMask[u][v];au.splice(iu,1);av.splice(iv,1);let m=witnesses(u,v,31);au.splice(iu,0,v);av.splice(iv,0,u);if(m>=0){st.final32=(st.final32||0)+1;return m|bit}}}found=stack.map(s=>cand[s[0]]);return -1
   }
   let at=undo.length,{v,opts}=next(),bit=1<<stack.length,conflict=0,partial=false;
   for(let i of inc[v])if(!live[i])conflict|=why[i];
   if(!opts.length){st.dead++;record(fromMask(conflict));undoTo(at);return conflict}
   for(let k=0;k<opts.length;k++){let i=opts[k];if(!choose(i))throw Error('option unexpectedly inactive');
    let m=visit();unchoose();if(found){undoTo(at);return -1}
    if(m<0){partial=true;continue}
    if(!(m&bit)&&!partial){st.jumps++;st.skipped+=opts.length-k-1;undoTo(at);return m}
    conflict|=m&~bit;
   }
   undoTo(at);if(partial)return -1;
   record(fromMask(conflict));return conflict
  }
  visit();while(stack.length)unchoose();if(found)break;
 }
 return {n,out,unmatched,prefix,stats:st,pending:todo.concat(rest.reverse()),found,done:todo.length+rest.length===0&&!found,elapsed:Date.now()-start,candidates:cand.length};
}
return {make,search};
};
if(typeof module!=="undefined")module.exports={makeLiteral,makeLookahead,makeCBJ};

function pairAudit(n,out,unmatched){let p=makeLiteral().make(n,out,unmatched),bad=0,pairs=0;for(let i=0;i<p.cand.length;i++){let [u,v]=p.cand[i],s=new Set(p.conf[i]);p.adj[u].push(v);p.adj[v].push(u);for(let j=i+1;j<p.cand.length;j++){let [w,x]=p.cand[j];if([u,v].includes(w)||[u,v].includes(x))continue;let a=p.path(w,x,0),b=s.has(j);pairs++;if(a!==b)bad++}p.adj[u].pop();p.adj[v].pop()}return {n,out,unmatched,edges:p.cand.length,pairs,bad}}
function auditCheckpoint(c){let p=makeCBJ().make(c.n,c.out,c.unmatched),bad=[];for(let k=0;k<c.pending.length;k++){let ch=c.pending[k],used=new Set();for(let i of ch){let [u,v]=p.cand[i];if(used.has(u)||used.has(v)||[3,7,15,31].some(l=>p.path(u,v,l)))bad.push(k);used.add(u);used.add(v);p.adj[u].push(v);p.adj[v].push(u)}for(let i of ch.slice().reverse()){let [u,v]=p.cand[i];p.adj[u].pop();p.adj[v].pop()}}return {prefixes:c.pending.length,bad}};
if(typeof module!=="undefined")module.exports={makeLiteral,makeLookahead,makeCBJ,pairAudit,auditCheckpoint};
