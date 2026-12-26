function cleanFourBands(){
 const rows=[],pow=n=>n>=4&&(n&(n-1))===0,ban=[2,6,14];
 function lists(n,min=1){if(!n)return [[]];let out=[];for(let x=min;x<=n;x++)for(let t of lists(n-x,x))out.push([x,...t]);return out}
 function cycleLists(n,min=6){if(!n)return [[]];let out=[];for(let x=min;x<=n;x+=2){if(pow(4*x))continue;for(let t of cycleLists(n-x,x))out.push([x,...t])}return out}
 let stat={orientations:0,deficits:0,states:0,graphs:0,marked:0,legal:0},survivors=[];
 function solve(n,ps,cs,pdef){
  let adj=Array.from({length:n},()=>[]),inD=Array(n).fill(-1),outD=Array(n).fill(-1),base=[],id=0;
  function add(u,v,ori){adj[u].push(v);adj[v].push(u);base.push([u,v,ori]);if(ori){outD[u]=v;inD[v]=u}}
  for(let l of ps){let k=id;for(let j=0;j<l-1;j++)add(k+j,k+j+1,1);id+=l}
  for(let l of cs){let k=id;for(let j=0;j<l;j++)add(k+j,k+(j+1)%l,1);id+=l}
  stat.orientations++;
  let deficit=Array(n).fill(0),res=Array(n).fill(0);
  function dfsDef(i,left){if(i===n){if(left)return;stat.deficits++;let unleft=res.reduce((a,b)=>a+b,0);if(unleft%2)return;let sinks=res.reduce((a,b,j)=>a+(outD[j]<0?b:0),0);if(sinks<unleft/2)return;
      build(unleft/2);return}
    let min=outD[i]<0?1:0,max=Math.min(2,left,3-adj[i].length);for(let d=min;d<=max;d++){deficit[i]=d;res[i]=3-d-adj[i].length;dfsDef(i+1,left-d)}
  }
  function badPath(u,v){let seen=new Set([u]);function f(x,len){if(x===v)return len%2===0||len===3||len===7; // a new edge closes odd or logical 4/8-cycle
    if(len>=n-1)return false;for(let y of adj[x])if(!seen.has(y)){seen.add(y);if(f(y,len+1))return true;seen.delete(y)}return false}return f(u,0)}
  function edgeOK(u,v){if(u===v||adj[u].includes(v)||!res[v]||outD[u]>=0&&outD[v]>=0)return false;
   // If either endpoint is full, with non-root predecessor, its unmatched neighbor must be a root.
   if(deficit[u]===0&&inD[u]>=0&&inD[inD[u]]>=0&&inD[v]>=0)return false;
   if(deficit[v]===0&&inD[v]>=0&&inD[inD[v]]>=0&&inD[u]>=0)return false;
   return !badPath(u,v)
  }
  function markedInternalOK(){
   // D midpoints at both ends of each link; only extra D near outgoing tail contributes to forbidden residues 2 mod4 except midpoint + midpoint + multiples4=0 mod4.
   const Ds=base.filter(x=>x[2]).map(([u,v])=>({u,v}));
   // any pair of extra D can exit its own edge at near tail (1) or far head (3). Check simple full paths excluding those two edges.
   for(let i=0;i<Ds.length;i++)for(let j=i+1;j<Ds.length;j++){
    let e=Ds[i],f=Ds[j];for(let side=0;side<2;side++){
     let x=side?e.v:e.u,y=side?f.v:f.u,target=side?new Set([0,2]):new Set([0,1,3]); // path len0/2 for 3+3=>6/14; near1+1=>2/6/14
     const seen=new Set([x]);function go(v,l){if(v===y)return target.has(l);if(l>=(side?2:3))return false;for(let z of adj[v])if(!seen.has(z)&&!((v===e.u&&z===e.v)||(v===e.v&&z===e.u)||(v===f.u&&z===f.v)||(v===f.v&&z===f.u))){seen.add(z);if(go(z,l+1))return true;seen.delete(z)}return false}
     if(go(x,0))return false
    }
   }
   return true
  }
  function build(rem){stat.states++;if(!rem){stat.graphs++;let seen=new Set([0]),Q=[0];for(let i=0;i<Q.length;i++)for(let v of adj[Q[i]])if(!seen.has(v)){seen.add(v);Q.push(v)}if(Q.length!==n)return;if(!markedInternalOK())return;stat.marked++;
   survivors.push({n,pdef,base:base.map(x=>x.slice()),deficit:deficit.slice()});return;const need=[];for(let i=0;i<n;i++)for(let j=0;j<deficit[i];j++)need.push(i);
   // Split four external incidences between the terminals, distinct within each.
   for(let k=0;k<4;k++)for(let l=k+1;l<4;l++){
    let A=[need[k],need[l]],B=need.filter((_,i)=>i!==k&&i!==l);if(A[0]===A[1]||B[0]===B[1])continue;
    // Test the expanded physical pattern with all clean arm words and modulo-8 constraints.
    testArms(n,A,B,base,adj,stat,survivors)
   }
   return}
   let u=-1,best=null;for(let i=0;i<n;i++)if(res[i]>0){let opts=[];for(let j=0;j<n;j++)if(edgeOK(i,j))opts.push(j);if(opts.length<res[i])return;if(best===null||opts.length<best.length){u=i;best=opts}}
   // choose all neighbors for pivot in a batch, no multiple orders.
   const need=res[u];function choose(k,left,ls){if(!left){let old=res[u];res[u]=0;for(let v of ls){res[v]--;add(u,v,0)}build(rem-old);for(let v of ls.slice().reverse()){adj[u].pop();adj[v].pop();base.pop();res[v]++}res[u]=old;return}for(let i=k;i<=best.length-left;i++)choose(i+1,left-1,[...ls,best[i]])}
   choose(0,need,[])
  }
  dfsDef(0,pdef)
 }
 function testArms(n,A,B,base,adj,stat,survivors){
   // Exact parity classes in the band (all links length four).
   const col=Array(n).fill(-1);col[0]=0;let q=[0];for(let i=0;i<q.length;i++)for(let v of adj[q[i]])if(col[v]<0){col[v]=1-col[q[i]];q.push(v)}else if(col[v]===col[q[i]])return;
   function choices(ab){let res=[];for(let r=1;r<=8;r++){let ls=ab.map(v=>[1,2,3,4,5].filter(l=>(l-r-4*col[v])%8===0));for(let x of ls[0])for(let y of ls[1])res.push([x,y])}return res}
   const words={};for(let l=1;l<=5;l++){words[l]=[];for(let m=0;m<1<<l-1;m++){let s=Array.from({length:l-1},(_,i)=>m>>i&1?'D':'W').join('');if(!s.includes('WW')&&!Array.from(s).some((c,i)=>c==='D'&&s[i+2]==='D'))words[l].push(s)}}
   let G=Array.from({length:n+2},()=>[]),M=Array(n+2).fill('.'),N=n+2;
   function link(u,v){G[u].push(v);G[v].push(u)}
   function insert(u,v,s){let start=N,last=u;for(let c of s){G.push([]);M.push(c);link(last,N);last=N++;}link(last,v);return start}
   function pop(u,v,start){G[u].pop();G[v].pop();G.length=start;M.length=start;N=start}
   for(let [u,v,ori] of base)insert(u,v,ori?'DDW':'WDW');
   function path(u,v,lim){let seen=new Set([u]),hit=false;function go(x,l){if(x===v)return l===lim;if(l>=lim)return false;for(let y of G[x])if(!seen.has(y)){seen.add(y);if(go(y,l+1))return true;seen.delete(y)}return false}return go(u,0)}
   function bad(){for(let i=0;i<N;i++){let row=G[i];if(row.filter(v=>M[v]==='D').length>1||row.filter(v=>M[v]==='W').length>2||M[i]==='W'&&row.some(v=>M[v]==='W'))return true}
    for(let i=0;i<N;i++)if(M[i]==='D')for(let j=i+1;j<N;j++)if(M[j]==='D'&&[2,6,14].some(l=>path(i,j,l)))return true;return false}
   for(let a of choices(A))for(let b of choices(B)){let links=[[n,A[0],a[0]],[n,A[1],a[1]],[n+1,B[0],b[0]],[n+1,B[1],b[1]]];
    function go(i,ws){if(i===4){stat.legal++;if(survivors.length<100)survivors.push({n,base:base.map(x=>x.slice()),A,B,a,b,ws});return}
     let[u,v,l]=links[i];if([4,8,16,32,64].some(p=>p>l&&path(u,v,p-l)))return;for(let w of words[l]){let old=insert(u,v,w);if(!bad())go(i+1,[...ws,w]);pop(u,v,old)}
    }go(0,[])
   }
 }
 for(let p=1;p<=4;p++)for(let n=2;n<=3*p;n++){if((n-p)%2)continue;let pre={...stat};for(let m=0;m<=n;m++)for(let ps of lists(m).filter(a=>a.length<=p))for(let cs of cycleLists(n-m))solve(n,ps,cs,p);rows.push({p,n,...Object.fromEntries(Object.keys(stat).map(k=>[k,stat[k]-pre[k]]))})}
 return{stat,rows,survivors}
}
function cleanFourBandChains(k,mode="intermediate"){
 let words={};for(let l=1;l<=5;l++){words[l]=[];for(let m=0;m<1<<l-1;m++){let s=Array.from({length:l-1},(_,i)=>m>>i&1?'D':'W').join('');if(!s.includes('WW')&&!Array.from(s).some((c,i)=>c==='D'&&s[i+2]==='D'))words[l].push(s)}}
 let n=k*2+(mode==="end"?1:0),G=Array.from({length:n},()=>[]),M=Array(n).fill('.'),N=n,stats={nodes:0,cycles:0,marks:0,legal:0},examples=[];
 function link(u,v){G[u].push(v);G[v].push(u)}
 function add(u,v,s){let st=N,last=u;for(let c of s){G.push([]);M.push(c);link(last,N);last=N++;}link(last,v);return st}
 function pop(u,v,st){G[u].pop();G[v].pop();G.length=st;M.length=st;N=st}
 function path(u,v,l){let seen=new Set([u]);function go(x,d){if(x===v)return d===l;if(d>=l)return false;for(let y of G[x])if(!seen.has(y)){seen.add(y);if(go(y,d+1))return true;seen.delete(y)}return false}return go(u,0)}
 function bad(){for(let i=0;i<N;i++){let row=G[i];if(row.filter(v=>M[v]==='D').length>1||row.filter(v=>M[v]==='W').length>2||M[i]==='W'&&row.some(v=>M[v]==='W'))return true}
  for(let i=0;i<N;i++)if(M[i]==='D')for(let j=i+1;j<N;j++)if(M[j]==='D'&&[2,6,14].some(l=>path(i,j,l)))return true;return false}
 let groups=[];for(let i=0;i<k;i++)groups.push([{u:2*i,v:2*i+1,l:4}]);
 for(let i=0;i<k-1;i++)groups.push([[2*i,2*i+2],[2*i+1,2*i+3]]);
 if(mode==="end")groups.push([[n-1,0],[n-1,1]]);
 function rec(i,stack){if(i===groups.length){stats.legal++;if(examples.length<20)examples.push(stack.slice());return}
  let es=groups[i];if(es.length===1){let{u,v,l}=es[0];for(let s of words[l]){stats.nodes++;let st=add(u,v,s);if(!bad())rec(i+1,[...stack,[u,v,s]]);else stats.marks++;pop(u,v,st)}return}
  let[[a,b],[c,d]]=es;for(let l=1;l<=5;l++)for(let m=1;m<=5;m++)if((l-m)%4===0){
   if([4,8,16,32,64].some(p=>p>l&&path(a,b,p-l))){stats.cycles++;continue}
   for(let s of words[l]){stats.nodes++;let st=add(a,b,s);if(!bad()){if(![4,8,16,32,64].some(p=>p>m&&path(c,d,p-m)))for(let t of words[m]){stats.nodes++;let st2=add(c,d,t);if(!bad())rec(i+1,[...stack,[a,b,s],[c,d,t]]);else stats.marks++;pop(c,d,st2)}else stats.cycles++}else stats.marks++;pop(a,b,st)}
  }
 }
 rec(0,[]);return{k,mode,stats,examples}
}
function K4EvenAudit(){
 const ban=[2,6,14],pow=n=>n>=4&&!(n&(n-1)),rows=[];
 for(let g of [4,8]){let congruent=0,cyclePass=0,entryPass=0,choices=0,full=0,states=0;
 for(let A=1;A<=10;A++)for(let B=1;B<=10;B++)for(let C=1;C<=10;C++)for(let D=1;D<=10;D++)for(let R=1;R<=10;R++){
  if((2*R)%g||(A-B-R)%g||(C-D-R)%g||(A+C-B-D)%g)continue;congruent++;
  if([A+B+R,C+D+R,A+B+C+D].some(pow))continue;cyclePass++;
  let ls=[A,B,C,D,R],long=ls.map((a,i)=>a>=6?i:-1).filter(i=>i>=0);if(long.length>1)continue;
  const edges=[[0,2],[0,3],[1,2],[1,3],[2,3]],adj=Array.from({length:4},()=>[]),open=[],piece={};
  function link(u,v){adj[u].push(v);adj[v].push(u)}
  for(let k=0;k<5;k++){let[u,v]=edges[k],last=u;for(let i=1;i<ls[k];i++){let x=adj.length;adj.push([]);open.push(x);piece[x]=k;link(last,x);last=x}link(last,v)}
  function prices(root){let s=adj.map(()=>new Set),used=new Uint8Array(adj.length);used[root]=1;function go(u,l){s[u].add(l);for(let v of adj[u])if(!used[v]){used[v]=1;go(v,l+1);used[v]=0}}go(root,0);return s}
  let conflicts=new Map;for(let u of open){let p=prices(u);conflicts.set(u,new Set(open.filter(v=>v!==u&&ban.some(x=>p[v].has(x)))))}
  for(let root of [0,1]){let p=prices(root),F=open.filter(v=>p[v].size===1&&(!long.length||piece[v]===long[0]));if(!long.length)F.push(-1);if(!F.length)continue;entryPass++;
   for(let f of F){choices++;let v=open.filter(i=>i!==f),Dset=new Set,Wset=new Set;function go(i){states++;if(i===v.length){full++;return}let x=v[i];if(![...Dset].some(y=>conflicts.get(x).has(y))){Dset.add(x);go(i+1);Dset.delete(x)}
    if(!adj[x].some(y=>Wset.has(y))&&!adj[x].some(y=>adj[y].filter(z=>Wset.has(z)).length>=2)){Wset.add(x);go(i+1);Wset.delete(x)}}go(0)
   }
  }
 }rows.push({g,congruent,cyclePass,entryPass,choices,states,full})}
 return rows
}
if(typeof module!=='undefined')module.exports={cleanFourBands,cleanFourBandChains,K4EvenAudit};
