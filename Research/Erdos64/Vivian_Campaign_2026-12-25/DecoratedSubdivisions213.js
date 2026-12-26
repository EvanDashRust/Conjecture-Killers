function exactCycleScreen(lengths,shapes,max=14){
 let patterns=[],tests=0,assignments=0,shapeTests=0,allPatterns=0;
 function classify(parts){
 let n=parts.reduce((a,b)=>a+b,0),branch=[0];for(let l of parts.slice(0,-1))branch.push(branch.at(-1)+l);const survivors=[];
 if([4,8].includes(n))return;
 allPatterns++;
 for(const root of branch){
 let anti=n%2===0?(root+n/2)%n:-1;
 let interior=Array.from({length:n},(_,i)=>i).filter(i=>!branch.includes(i));
 let open=interior.includes(anti)?anti:-1,others=interior.filter(i=>i!==open);
 for(let mask=0;mask<1<<others.length;mask++){let D=new Set(),W=new Set();for(let j=0;j<others.length;j++)((mask>>j)&1?D:W).add(others[j]);tests++;
 function check(){for(let x of D)for(let d of [2,6,14])if(d<n&&D.has((x+d)%n))return false;for(let x of W)if(W.has((x+1)%n))return false;return true;}
 if(!check())continue;
 if(open<0){survivors.push({root,D:[...D],W:[...W],mark:null});assignments++;continue;}
 D.add(open);if(check()){survivors.push({root,D:[...D],W:[...W],mark:"D"});assignments++;}D.delete(open);
 W.add(open);if(check()){survivors.push({root,D:[...D],W:[...W],mark:"W"});assignments++;}W.delete(open);
 for(let h of shapes){
  shapeTests++;
  if(h.w&&W.has((open+1)%n)&&W.has((open+n-1)%n))continue;
  let ok=true;for(let d of h.depths)for(let i of D){let arc=(i-open+n)%n;if([2,6,14].includes(d+1+arc)||[2,6,14].includes(d+1+n-arc))ok=false;}
  if(ok){survivors.push({root,D:[...D],W:[...W],mark:h.shape});assignments++;}
 }
 }}
 if(survivors.length)patterns.push({parts,n,count:survivors.length,sample:survivors[0]});
 }
 function rec(parts,s){if(parts.length>=3)classify(parts);for(let l of lengths)if(s+l<=max)rec([...parts,l],s+l)}
 rec([],0);return{lengths,tests,assignments,shapeTests,allPatterns,patterns};
}
function literalCycleAudit(shapes){
 function treeParse(shape){let pos=0,vs=[],edges=[];function rec(p){let d=+shape[pos++],w=+shape[pos++];pos++;let x=vs.length;vs.push({d,w});if(p>=0)edges.push([p,x]);while(shape[pos]!==')'){rec(x);if(shape[pos]===',')pos++}pos++}rec(-1);return{vs,edges}}
 const trees=shapes.map(h=>treeParse(h.shape)),ban=new Set([2,6,14]);let patterns=[],tests=0,valid=0;
 function check(n,marks,anti,tree){
  let N=n+(tree?tree.vs.length:0),adj=Array.from({length:N},()=>[]),D=new Set,W=new Set;
  const link=(u,v)=>{adj[u].push(v);adj[v].push(u)};for(let i=0;i<n;i++)link(i,(i+1)%n);
  for(let [i,m] of marks){if(m==="D")D.add(i);if(m==="W")W.add(i)}
  if(tree){link(anti,n);for(let [u,v] of tree.edges)link(n+u,n+v);for(let i=0;i<tree.vs.length;i++){if(tree.vs[i].d)D.add(n+i);if(tree.vs[i].w)W.add(n+i)}}
  for(let i=0;i<N;i++){let ws=adj[i].filter(v=>W.has(v));if(ws.length>2||W.has(i)&&ws.length)return false}
  for(let x of D){let seen=new Set([x]);function dfs(i,l){if(l&&ban.has(l)&&D.has(i))return true;if(l===14)return false;for(let j of adj[i])if(!seen.has(j)){seen.add(j);if(dfs(j,l+1))return true;seen.delete(j)}return false}if(dfs(x,0))return false;}
  return true
 }
 function test(parts){let n=parts.reduce((a,b)=>a+b,0);if([4,8].includes(n))return;let branches=[0];for(let l of parts.slice(0,-1))branches.push(branches.at(-1)+l);let count=0;
  for(let root of branches){let anti=n%2===0?(root+n/2)%n:-1,inside=Array.from({length:n},(_,i)=>i).filter(i=>!branches.includes(i));
   if(!inside.includes(anti))anti=-1;let rest=inside.filter(i=>i!==anti);
   for(let m=0;m<1<<rest.length;m++){
    let marks=rest.map((i,j)=>[i,(m>>j)&1?"D":"W"]);
    if(anti<0){tests++;if(check(n,marks,anti,null))count++}
    else{for(let lab of ["D","W"]){tests++;if(check(n,[...marks,[anti,lab]],anti,null))count++}
     for(let tr of trees){tests++;if(check(n,marks,anti,tr))count++}
    }
   }
  }if(count){patterns.push({parts,count});valid+=count}
 }
 function rec(ls,s){if(ls.length>=3)test(ls);for(let l=3;s+l<=14;l++)rec([...ls,l],s+l)}rec([],0);return{patterns,tests,valid}
}
function strandPropagation(banned,lengths,maxDepth=20,actualShapes=null){
 const lim=Math.max(...banned),CAP=(1<<(lim+1))-1,maskCache=new Int32Array(CAP+1);maskCache.fill(-1);const f=m=>{if(maskCache[m]>=0)return maskCache[m];let q=0;for(let j=0;j<=lim;j++)if(banned.some(d=>d>=j&&(m&(1<<(d-j)))))q|=1<<j;return maskCache[m]=q};
 const enc=(m,w,c)=>(m<<2)|(w?2:0)|(c?1:0),dec=s=>[s>>2,!!(s&2),!!(s&1)];
 function one(d,w,t){let [m,a,b]=dec(t);if(w&&(a||b))return -1;let z=(m<<1)&CAP;if(d&&(z&f(1)))return -1;return enc(z|d,w,0)}
 function two(l,r){let a=dec(l),b=dec(r),m=(a[0]<<1)&CAP,n=(b[0]<<1)&CAP;if(f(m)&n)return -1;return enc(m|n,0,a[1]&&b[1])}
 function up(S){let R=new Set();for(let t of S)for(let d of [0,1]){let k=one(d,1-d,t);if(k>=0)R.add(k)}return R}
 function pairs(S){let R=new Set(),A=[...S];for(let i=0;i<A.length;i++)for(let j=i;j<A.length;j++){let k=two(A[i],A[j]);if(k>=0)R.add(k)}return R}
 let H=new Set([enc(1,1,0)]);if(actualShapes)H=new Set(actualShapes.map(h=>enc(h.depths.reduce((m,i)=>i<=lim?m|(1<<i):m,0),h.w,h.wc===2)));
 else for(let i=0;i<20;i++){let M=new Set([...H,...up(H),...pairs(H)]);if(M.size===H.size)break;H=M}
 function step(S){let R=up(S);for(let t of S)for(let h of H){let k=two(t,h);if(k>=0)R.add(k)}return R}
 let S=new Set([enc(0,0,0)]),out=[];
 for(let depth=1;depth<=maxDepth;depth++){let E=new Set(),U=S;for(let l=2;l<=Math.max(...lengths);l++){U=step(U);if(lengths.includes(l))for(let v of U)E.add(v);if(!U.size)break}S=pairs(E);out.push([E.size,S.size]);if(!S.size)break;if(out.length>1&&out.at(-1)[1]===out.at(-2)[1]&&out.at(-1)[0]===out.at(-2)[0]&&lim<=6)break}
 return {banned,lengths,h:H.size,out,last:S.size}
}
function localStarLengths(shapes){
 const cap=(1<<15)-1,banned=[2,6,14],F=Array.from({length:1<<15},(_,m)=>{let o=0;for(let j=0;j<=14;j++)if(banned.some(d=>d>=j&&(m&(1<<(d-j)))))o|=1<<j;return o;});
 const enc=(d,w,c)=>(d<<2)|(w?2:0)|(c?1:0),D=s=>s>>2,W=s=>(s>>1)&1,C=s=>s&1;
 const H=[...new Set(shapes.map(h=>enc(h.depths.reduce((m,d)=>m|(1<<d),0),h.w,h.wc===2)))];
 function one(s,d,w){if(w&&(W(s)||C(s)))return -1;let m=(D(s)<<1)&cap;if(d&&(m&F[1]))return -1;return enc(m|d,w,0)}
 function two(s,t){let a=(D(s)<<1)&cap,b=(D(t)<<1)&cap;if(F[a]&b)return -1;return enc(a|b,0,W(s)&&W(t))}
 function step(S){let R=new Set();for(let s of S){for(let d=0;d<=1;d++){let k=one(s,d,1-d);if(k>=0)R.add(k)}for(let t of H){let k=two(s,t);if(k>=0)R.add(k)}}return R}
 let lists={},S=new Set([0]),all=new Map();
 for(let l=2;l<=17;l++){S=step(S);lists[l]=[...S];for(let s of S){if(!all.has(s))all.set(s,[]);all.get(s).push(l)}}
 let states=[...all.keys()],n=states.length,ok=states.map(s=>states.map(t=>two(s,t)>=0)),pair=new Set,trip=new Set,quadExist=false,tests=0,valid=0;
 function key(ls){return ls.slice().sort((a,b)=>a-b).join(",")}
 for(let i=0;i<n;i++)for(let j=i;j<n;j++)if(ok[i][j]){
  for(let a of all.get(states[i]))for(let b of all.get(states[j]))pair.add(key([a,b]));
  for(let k=j;k<n;k++){tests++;if(!ok[i][k]||!ok[j][k]||W(states[i])+W(states[j])+W(states[k])>2)continue;valid++;
   for(let a of all.get(states[i]))for(let b of all.get(states[j]))for(let c of all.get(states[k]))trip.add(key([a,b,c]));
   if(!quadExist)for(let l=k;l<n;l++)if(ok[i][l]&&ok[j][l]&&ok[k][l]&&W(states[i])+W(states[j])+W(states[k])+W(states[l])<=2){quadExist=true;break}
  }
 }
 let pairs=[],triples=[];for(let a=2;a<=17;a++)for(let b=a;b<=17;b++){if(!pair.has(key([a,b])))pairs.push([a,b]);for(let c=b;c<=17;c++)if(trip.has(key([a,b,c])))triples.push([a,b,c]);}
 const caps=[];
 for(let L=2;L<=17;L++){
  const eligible=states.map((s,i)=>({i,weight:Math.max(...all.get(s))})).filter(x=>x.weight>=L);
  if(eligible.some(x=>ok[x.i][x.i]&&!W(states[x.i]))){caps.push({L,max:"unbounded"});continue;}
  let best=0,bestWeight=0,witness=[],calls=0;
  function grow(list,chosen,w,weight){calls++;if(chosen.length>best){best=chosen.length;witness=chosen.slice()}bestWeight=Math.max(bestWeight,weight);
   for(let idx=0;idx<list.length;idx++){let x=list[idx],add=W(states[x.i]);if(w+add>2)continue;let rest=list.slice(idx+1).filter(y=>ok[x.i][y.i]);if(add&&w+add<2&&ok[x.i][x.i])rest.unshift(x);grow(rest,[...chosen,x.i],w+add,weight+x.weight)}
  }
  grow(eligible,[],0,0);caps.push({L,max:best,maxSum:bestWeight,witness:witness.map(i=>({state:states[i],maxLength:Math.max(...all.get(states[i]))})),calls})
 }
 return {caps,states:n,counts:Object.fromEntries(Object.entries(lists).map(([l,s])=>[l,s.length])),tests,valid,forbiddenPairs:pairs,allowedTriples:triples,quadExist};
}
function triangleArmScreen(shapes){
 const cap=(1<<15)-1,ban=[2,6,14],enc=(d,w,c)=>(d<<2)|(w?2:0)|(c?1:0),D=s=>s>>2,W=s=>(s>>1)&1,C=s=>s&1;
 const H=[...new Set(shapes.map(h=>enc(h.depths.reduce((m,d)=>m|(1<<d),0),h.w,h.wc===2)))];
 const forbidden=(a,b,offset=0)=>{for(let i=0;i<=14;i++)if(a>>i&1)for(let j=0;j<=14;j++)if(b>>j&1&&ban.includes(i+j+offset))return true;return false}
 const one=(s,d,w)=>{if(w&&(W(s)||C(s)))return -1;let m=(D(s)<<1)&cap;if(d&&forbidden(1,m))return -1;return enc(m|d,w,0)};
 const two=(s,t)=>{let a=(D(s)<<1)&cap,b=(D(t)<<1)&cap;if(forbidden(a,b))return -1;return enc(a|b,0,W(s)&&W(t))};
 let S=new Set([0]),T=new Set([0]),lists={},plain={};
 for(let l=2;l<=16;l++){let U=new Set(),P=new Set();for(let s of S){for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)U.add(k);}for(let h of H){let k=two(s,h);if(k>=0)U.add(k)}}for(let s of T)for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)P.add(k)}S=U;T=P;if(l%4===0){lists[l]=[...S];plain[l]=[...T]}}
 let surv=[],tries=0,validCycle=0;
 // Cycle slots 1,2,3,5,6,7,9,10,11; entry root at 0.
 const ports=[0,4,8],slots=[1,2,3,5,6,7,9,10,11];
 for(let mask=0;mask<1<<9;mask++){const d=new Set(slots.filter((_,i)=>mask>>i&1)),w=new Set(slots.filter((_,i)=>!(mask>>i&1)));let good=true;for(let i of d)for(let k of [2,6])if(d.has((i+k)%12))good=false;for(let i of w)if(w.has((i+1)%12))good=false;if(!good)continue;validCycle++;
   let opts=ports.map((p,j)=>Object.entries(j===0?lists:plain).flatMap(([length,ss])=>ss.map(s=>({length:+length,s,dep:(D(s)<<1)&cap}))).filter(o=>{
     if(W(o.s)&&w.has((p+11)%12)&&w.has((p+1)%12))return false;
     for(let i of d){let arc=(i-p+12)%12;for(let t=0;t<=14;t++)if(o.dep>>t&1&&(ban.includes(t+arc)||ban.includes(t+12-arc)))return false}return true;
   }));
   if(opts.some(a=>!a.length))continue;
   for(let a of opts[0])for(let b of opts[1]){if(forbidden(a.dep,b.dep,4)||forbidden(a.dep,b.dep,8))continue;for(let c of opts[2]){tries++;if(forbidden(a.dep,c.dep,4)||forbidden(a.dep,c.dep,8)||forbidden(b.dep,c.dep,4)||forbidden(b.dep,c.dep,8))continue;surv.push({D:[...d],W:[...w],lens:[a.length,b.length,c.length],arms:[a,b,c]});}}
 }
 return {validCycle,tries,surv};
}
function triangleExtraScreen(shapes,extra=-1,entry=0){
 const cap=(1<<15)-1,ban=[2,6,14],enc=(d,w,c)=>(d<<2)|(w?2:0)|(c?1:0),D=s=>s>>2,W=s=>(s>>1)&1,C=s=>s&1;
 const H=[...new Set(shapes.map(h=>enc(h.depths.reduce((m,d)=>m|(1<<d),0),h.w,h.wc===2)))];
 const forbidden=(a,b,offset=0)=>{for(let i=0;i<=14;i++)if(a>>i&1)for(let j=0;j<=14;j++)if(b>>j&1&&ban.includes(i+j+offset))return true;return false}
 const one=(s,d,w)=>{if(w&&(W(s)||C(s)))return -1;let m=(D(s)<<1)&cap;if(d&&forbidden(1,m))return -1;return enc(m|d,w,0)};
 const two=(s,t)=>{let a=(D(s)<<1)&cap,b=(D(t)<<1)&cap;if(forbidden(a,b))return -1;return enc(a|b,0,W(s)&&W(t))};
 let S=new Set([0]),T=new Set([0]),lists={},plain={};
 for(let l=2;l<=16;l++){let U=new Set(),P=new Set();for(let s of S){for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)U.add(k);}for(let h of H){let k=two(s,h);if(k>=0)U.add(k)}}for(let s of T)for(let d of [0,1]){let k=one(s,d,1-d);if(k>=0)P.add(k)}S=U;T=P;if(l%4===0){lists[l]=[...S];plain[l]=[...T]}}
 let surv=[],tries=0,validCycle=0;
 // Cycle slots 1,2,3,5,6,7,9,10,11; entry root at 0.
 const ports=extra<0?[0,4,8]:[0,4,8,extra],slots=[1,2,3,5,6,7,9,10,11];
 for(let mask=0;mask<1<<9;mask++){const d=new Set(slots.filter((_,i)=>mask>>i&1)),w=new Set(slots.filter((_,i)=>!(mask>>i&1)));let good=true;for(let i of d)for(let k of [2,6])if(d.has((i+k)%12))good=false;for(let i of w)if(w.has((i+1)%12))good=false;if(!good)continue;validCycle++;
   let opts=ports.map((p,j)=>Object.entries(p===entry?lists:plain).flatMap(([length,ss])=>ss.map(s=>({length:+length,s,dep:(D(s)<<1)&cap}))).filter(o=>{
     if(W(o.s)&&w.has((p+11)%12)&&w.has((p+1)%12))return false;
     for(let i of d){let arc=(i-p+12)%12;for(let t=0;t<=14;t++)if(o.dep>>t&1&&(ban.includes(t+arc)||ban.includes(t+12-arc)))return false}return true;
   }));
   if(opts.some(a=>!a.length))continue;
   function extend(i,ch){if(i===opts.length){tries++;surv.push({D:[...d],W:[...w],lens:ch.map(o=>o.length),arms:ch.slice()});return}let p=ports[i];for(let a of opts[i]){
 let wcount=Number(w.has((p+11)%12))+Number(w.has((p+1)%12))+W(a.s);
 for(let j=0;j<i;j++)if(ports[j]===p)wcount+=W(ch[j].s);
 if(wcount>2)continue;let ok=true;for(let j=0;j<i;j++){
 let offsets=ports[j]===p?[0]:[4,8];if(offsets.some(o=>forbidden(a.dep,ch[j].dep,o)))ok=false;
 }if(ok)extend(i+1,[...ch,a])
}}extend(0,[]);
 }
 return {validCycle,tries,surv};
}
function triangleNodePropagation(){
 const cap=(1<<15)-1,ban=[2,6,14],enc=(d,w,c)=>(d<<2)|(w?2:0)|(c?1:0),D=s=>s>>2,W=s=>(s>>1)&1,C=s=>s&1;
 const F=Array.from({length:1<<15},(_,m)=>{let o=0;for(let j=0;j<=14;j++)if(ban.some(d=>d>=j&&(m&(1<<(d-j)))))o|=1<<j;return o;});
 const shift=(m,d)=>(m<<d)&cap;
 const one=(s,d,w)=>{if(w&&(W(s)||C(s)))return -1;let m=shift(D(s),1);if(d&&(m&F[1]))return -1;return enc(m|d,w,0)};
 const two=(s,t)=>{let a=shift(D(s),1),b=shift(D(t),1);if(F[a]&b)return -1;return enc(a|b,0,W(s)&&W(t))};
 let patterns=[],slots=[1,2,3,5,6,7,9,10,11];for(let mask=0;mask<1<<9;mask++){let d=slots.filter((_,i)=>mask>>i&1),w=slots.filter((_,i)=>!(mask>>i&1));
  if(d.some(x=>[2,6].some(k=>d.includes((x+k)%12)))||w.some(x=>w.includes((x+1)%12)))continue;
  let Dp=[],Cw=[];for(let p of [0,4,8]){let m=0;for(let i of d){let a=(i-p+12)%12;m|=(1<<a)|(1<<(12-a))}Dp.push(m);Cw.push(w.includes((p+11)%12)&&w.includes((p+1)%12));}patterns.push({d,w,Dp,Cw})
 }
 function triangle(s,t,p){let a=shift(D(s),1),b=shift(D(t),1);
  if(p.Cw[1]&&W(s)||p.Cw[2]&&W(t))return -1;
  if(F[p.Dp[1]]&a||F[p.Dp[2]]&b||F[shift(a,4)]&b||F[shift(a,8)]&b)return -1;
  let m=p.Dp[0]|shift(a,4)|shift(a,8)|shift(b,4)|shift(b,8);
  return enc(m,0,p.Cw[0]);
 }
 function step(S){let U=new Set();for(let s of S)for(let d=0;d<=1;d++){let z=one(s,d,1-d);if(z>=0)U.add(z)}return U}
 let S=new Set([0]),rows=[];
 for(let k=0;k<12;k++){
  let E=S;for(let i=0;i<3;i++)E=step(E);
  let arr=[...E],O=new Set(),T=new Set();for(let i=0;i<arr.length;i++)for(let j=i;j<arr.length;j++){let a=two(arr[i],arr[j]);if(a>=0)O.add(a);for(let p of patterns){let a=triangle(arr[i],arr[j],p);if(a>=0)T.add(a)}}
  S=new Set([...O,...T]);rows.push({height:k+1,arms:E.size,ordinary:O.size,triangles:T.size,total:S.size});if(!S.size)break;
 }
 return {patterns:patterns.length,rows,last:S.size};
}
const shapes=[{"shape":"11()","d":1,"w":1,"wc":0,"depths":[0],"height":0,"order":1,"leaves":1,"D":1,"W":1,"branch":0,"maxChildren":0},{"shape":"10(11())","d":1,"w":0,"wc":1,"depths":[0,1],"height":1,"order":2,"leaves":1,"D":2,"W":1,"branch":0,"maxChildren":1},{"shape":"01(10(11()))","d":0,"w":1,"wc":0,"depths":[1,2],"height":2,"order":3,"leaves":1,"D":2,"W":2,"branch":0,"maxChildren":1},{"shape":"00(01(10(11())),11())","d":0,"w":0,"wc":2,"depths":[1,2,3],"height":3,"order":5,"leaves":2,"D":3,"W":3,"branch":1,"maxChildren":2},{"shape":"00(01(10(11())),10(11()))","d":0,"w":0,"wc":1,"depths":[1,2,3],"height":3,"order":6,"leaves":2,"D":4,"W":3,"branch":1,"maxChildren":2},{"shape":"00(00(01(10(11())),11()),11())","d":0,"w":0,"wc":1,"depths":[1,2,3,4],"height":4,"order":7,"leaves":3,"D":4,"W":4,"branch":2,"maxChildren":2},{"shape":"00(00(01(10(11())),10(11())),11())","d":0,"w":0,"wc":1,"depths":[1,2,3,4],"height":4,"order":8,"leaves":3,"D":5,"W":4,"branch":2,"maxChildren":2},{"shape":"01(00(01(10(11())),10(11())))","d":0,"w":1,"wc":0,"depths":[2,3,4],"height":4,"order":7,"leaves":2,"D":4,"W":4,"branch":1,"maxChildren":2},{"shape":"01(00(00(01(10(11())),11()),11()))","d":0,"w":1,"wc":0,"depths":[2,3,4,5],"height":5,"order":8,"leaves":3,"D":4,"W":5,"branch":2,"maxChildren":2},{"shape":"01(00(00(01(10(11())),10(11())),11()))","d":0,"w":1,"wc":0,"depths":[2,3,4,5],"height":5,"order":9,"leaves":3,"D":5,"W":5,"branch":2,"maxChildren":2},{"shape":"10(01(00(01(10(11())),10(11()))))","d":1,"w":0,"wc":1,"depths":[0,3,4,5],"height":5,"order":8,"leaves":2,"D":5,"W":4,"branch":1,"maxChildren":2},{"shape":"01(10(01(00(01(10(11())),10(11())))))","d":0,"w":1,"wc":0,"depths":[1,4,5,6],"height":6,"order":9,"leaves":2,"D":5,"W":5,"branch":1,"maxChildren":2},{"shape":"00(01(10(01(00(01(10(11())),10(11()))))),01(10(11())))","d":0,"w":0,"wc":2,"depths":[2,3,5,6,7],"height":7,"order":13,"leaves":3,"D":7,"W":7,"branch":2,"maxChildren":2},{"shape":"00(00(01(10(01(00(01(10(11())),10(11()))))),01(10(11()))),11())","d":0,"w":0,"wc":1,"depths":[1,3,4,6,7,8],"height":8,"order":15,"leaves":4,"D":8,"W":8,"branch":3,"maxChildren":2},{"shape":"01(00(00(01(10(01(00(01(10(11())),10(11()))))),01(10(11()))),11()))","d":0,"w":1,"wc":0,"depths":[2,4,5,7,8,9],"height":9,"order":16,"leaves":4,"D":8,"W":9,"branch":3,"maxChildren":2}];
if(typeof module!=="undefined")module.exports={exactCycleScreen,literalCycleAudit,strandPropagation,localStarLengths,triangleArmScreen,triangleExtraScreen,triangleNodePropagation,shapes};
