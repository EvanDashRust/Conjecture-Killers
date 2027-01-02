// Pass 885: dirty loop localization, exact simultaneous shortcuts, bank reserve.
const A=(v,m)=>{if(!v)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
let seed=885;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let fixtures=0,dirtyPaths=0,loops=0,overlaps=0,sets=0;
function test(k,mask,extra){
 let n=0;const bands=range(k+1).map(i=>range(extra&&i>0&&i<k?3:2).map(()=>n++));
 const gates=range(k).map(i=>[n+2*i,n+2*i+1]);n+=2*k;
 const old=[],E=[],map=range(n),split=new Map(),link=new Map();
 const oldAdd=(u,v)=>old.push([u,v]);
 for(let i=0;i<=k;i++)if(extra||R(2))oldAdd(bands[i][0],bands[i][1]);
 for(let i=0;i<k;i++)for(const v of gates[i])for(const u of [...bands[i],...bands[i+1]])oldAdd(v,u);
 for(let i=0;i<k;i++)if(mask>>i&1)for(const v of gates[i]){const w=map.length;map.push(v);split.set(v,{w,i})}
 for(const [u,v] of old){
  let x=u,y=v;if(split.has(u)){const z=split.get(u);if(bands[z.i+1].includes(v))x=z.w}if(split.has(v)){const z=split.get(v);if(bands[z.i+1].includes(u))y=z.w}
  E.push({u:x,v:y,cut:-1})
 }
 for(const [v,z] of split){link.set(v,E.length);E.push({u:v,v:z.w,cut:z.i})}
 const adj=range(map.length).map(()=>[]);E.forEach((e,id)=>{adj[e.u].push([e.v,id]);adj[e.v].push([e.u,id])});
 const s=bands[0][0],t=bands[k][1],V=[s],ids=[],seen=new Set(V);
 function collapse(path){const q=[];for(const v of path){const w=map[v];if(q.at(-1)!==w)q.push(w)}return q}
 function analyze(){
  const pos=new Map(V.map((v,i)=>[v,i])),dirty=[];
  for(const [v,z] of split){
   if(!pos.has(v)||!pos.has(z.w)||ids.includes(link.get(v)))continue;
   const a=pos.get(v),b=pos.get(z.w);
   A(a<b,"earlier side first");const pp=V.slice(a,b+1),eds=ids.slice(a,b),cross=eds.filter(i=>E[i].cut>=0);
   A(cross.length===1&&E[cross[0]].cut===z.i,"dirty loop only own cut");
   const q=collapse(pp);A(q[0]===q.at(-1)&&new Set(q.slice(0,-1)).size===q.length-1,"actual simple old dirty loop");
   A(q.length-1===b-a-1,"loop saving price");dirty.push({a,b,v,c:z.i,w:b-a-1,id:link.get(v)});
  }
  if(!dirty.length)return;dirtyPaths++;loops+=dirty.length;dirty.sort((a,b)=>a.c-b.c);
  function ov(a,b){return a.a<b.b&&b.a<a.b}
  for(let i=0;i<dirty.length;i++)for(let j=i+1;j<dirty.length;j++){
   const a=dirty[i],b=dirty[j];A(a.a<b.a&&a.b<b.b,"ordered loop endpoints");
   if(ov(a,b)){A(range(k).filter(z=>mask>>z&1&&z>a.c&&z<b.c).length===0,"only consecutive selected layers overlap");overlaps++}
  }
  for(let m=1;m<(1<<dirty.length);m++){
   const choose=dirty.filter((_,i)=>m>>i&1);
   if(choose.some((a,i)=>choose.slice(i+1).some(b=>ov(a,b))))continue;
   if(dirty.some(a=>!choose.includes(a)&&!choose.some(b=>ov(a,b))))continue;
   const path=[],skip=new Map(choose.map(v=>[v.a,v.b]));
   for(let j=0;j<V.length;){path.push(V[j]);j=skip.has(j)?skip.get(j):j+1}
   A(new Set(path).size===path.length,"shortcut simple");
   for(let j=0;j+1<path.length;j++)A(adj[path[j]].some(([v])=>v===path[j+1]),"physical shortcut edge");
   const q=collapse(path);A(new Set(q).size===q.length,"maximal disjoint dirty-loop skip cleans");
   A(V.length-path.length===choose.reduce((s,x)=>s+x.w,0),"exact loop saving");
   sets++;
  }
 }
 function dfs(v){
  if(v===t){analyze();return}
  for(const [w,id] of adj[v])if(!seen.has(w)){seen.add(w);V.push(w);ids.push(id);dfs(w);ids.pop();V.pop();seen.delete(w)}
 }
 dfs(s);fixtures++;
}
for(let j=0;j<18;j++){const k=1+R(2);test(k,1+R((1<<k)-1),R(2))}
test(2,3,1);A(overlaps>0&&sets>0,"overlapping dirty controls");
// Bank seed and exact price reserve for physically arbitrary bounded menu
// choices (finite arithmetic, not claims of template realization).
let bankCases=0,restPrices=0;
function sumset(a,b){const s=new Set();for(const x of a)for(const y of b)s.add(x+y);return [...s].sort((x,y)=>x-y)}
for(let trial=0;trial<24;trial++){
 const K=8+R(4),h=K*K+1+R(5),ret=K+R(5);
 const X=range(h+ret).map(()=>{const d=2+R(Math.floor((K-2)/2)-1);const p=2*d+2+R(K-(2*d+2)+1);return [...new Set([d,d+1,p])].sort((a,b)=>a-b)});
 const J=X.slice(0,h),Q=X.slice(h),all=X.reduce(sumset,[0]),Jmenu=J.reduce(sumset,[0]),Qmenu=Q.reduce(sumset,[0]);
 const lo=X.reduce((s,p)=>s+p[0],0),hi=X.reduce((s,p)=>s+p.at(-1),0),lj=J.reduce((s,p)=>s+p[0],0),uj=J.reduce((s,p)=>s+p.at(-1),0);
 const allset=new Set(all),L=lo+K*K,U=hi-K*K;
 for(let p=L;p<=U;p++)A(allset.has(p),"complete bank middle");
 const s=lj+K*K,delta=uj-lj-2*K*K;
 A(Jmenu.includes(s),"exact split count attainable");
 A(J.reduce((z,p)=>z+p.at(-1),0)>2*s,"strict order from ordinary lower cost");
 for(const p of Qmenu){A(p+s>=L&&p+s<=U&&U-(p+s)>=delta,"uniform bank slack");restPrices++}
 bankCases++;
}
console.log("literal split fixtures "+fixtures+", dirty terminal paths "+dirtyPaths+", actual localized cycles "+loops);
console.log("overlap occurrences "+overlaps+", maximal independent cleaning choices "+sets);
console.log("bounded menu batch reserves "+bankCases+", surviving bank price checks "+restPrices);
console.log("PASS: exact dirty-loop shortening, clean projection and uniform upper-fringe reserve");
