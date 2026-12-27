// Native finite controls for the local radius-two proof; synthetic wiring, not counterexamples.
function graph(n){return Array.from({length:n},()=>new Set())}
function edge(g,a,b){if(a===b)throw Error('loop');g[a].add(b);g[b].add(a)}
function simple(g,p){return new Set(p).size===p.length&&p.slice(1).every((v,i)=>g[p[i]].has(v))}
function cycle(g,p){return simple(g,p)&&g[p[p.length-1]].has(p[0])}
let logs=[];
for(let n=5;n<=200;n++){if(n===8)continue;let v=0,f=4%n,b=(n-4)%n;if(new Set([v,f,b]).size!==3)throw Error('cycle endpoint equality')}
logs.push('unmarked cycle length test: 195 lengths 5..200 except 8');
let state=27964;function rand(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n}
let c4=0,c8=0,p14=0;
for(let trial=0;trial<12000;trial++){
  let m=2+2*rand(10),g=graph(6*m),adj=Array.from({length:m},()=>[]),ports=Array.from({length:3*m},(_,i)=>i);
  const u=(t,i)=>6*t+i, z=(t,i)=>6*t+3+i;
  for(let t=0;t<m;t++){for(let i=0;i<3;i++){edge(g,u(t,i),u(t,(i+1)%3));edge(g,u(t,i),z(t,i))}}
  for(let j=ports.length-1;j>0;j--){let i=rand(j+1);[ports[i],ports[j]]=[ports[j],ports[i]]}
  for(let j=0;j<ports.length;j+=2){let a=ports[j],b=ports[j+1],t=Math.floor(a/3),s=Math.floor(b/3),i=a%3,k=b%3;edge(g,z(t,i),z(s,k));adj[t].push([s,i,k]);adj[s].push([t,k,i])}
  let loop=adj.findIndex((xs,t)=>xs.some(([s])=>s===t));
  if(loop>=0){let [,i,j]=adj[loop].find(([s])=>s===loop);if(!cycle(g,[z(loop,i),u(loop,i),u(loop,j),z(loop,j)]))throw Error('C4');c4++;continue}
  let a=adj.findIndex(xs=>new Set(xs.map(x=>x[0])).size>=2);
  if(a<0){let [b,i,j]=adj[0][0],[b2,k,l]=adj[0][1];if(b!==b2||!cycle(g,[z(0,i),u(0,i),u(0,k),z(0,k),z(b,l),u(b,l),u(b,j),z(b,j)]))throw Error('C8');c8++;continue}
  let [b,i,j]=adj[a][0],[c,k,l]=adj[a].find(x=>x[0]!==b);
  let j0=(j+1)%3,l0=(l+1)%3;
  function long(t,s,e){return[z(t,s),u(t,s),u(t,3-s-e),u(t,e),z(t,e)]}
  const p=[...long(b,j0,j),...long(a,i,k),...long(c,l,l0)];
  if(p.length!==15||!simple(g,p))throw Error('P14');p14++;
}
logs.push('triangle pairing controls '+JSON.stringify({trials:12000,c4,c8,p14}));
// two triangles sharing a mark: length-six between others
let h=graph(11);for(const o of [0,3]){edge(h,o,o+1);edge(h,o+1,o+2);edge(h,o+2,o)}
edge(h,0,6);edge(h,3,6);edge(h,1,7);edge(h,2,8);edge(h,4,9);edge(h,5,10);
if(!simple(h,[7,1,0,6,3,4,9]))throw Error('P6');logs.push('shared-mark P6 control passed');
// forest triple counting: components and degree-two chains by traversal
for(let n=1;n<=100;n++)for(let t=0;t<40;t++){
 let g=graph(n);for(let i=1;i<n;i++)if(rand(4)>0){let j=rand(i);if(g[j].size<3)edge(g,i,j)}
 const l=g.filter(x=>x.size<=1).length,b=g.filter(x=>x.size>=3).length;
 let seen=new Set(),p=0,q=0,d2=0;
 for(let v=0;v<n;v++)if(g[v].size===2&&!seen.has(v)){let todo=[v],c=0;seen.add(v);while(todo.length){let w=todo.pop();c++;for(let y of g[w])if(g[y].size===2&&!seen.has(y)){seen.add(y);todo.push(y)}}p++;q+=Math.floor(c/3);d2+=c}
 if(b>l||p>2*l||d2>3*q+2*p)throw Error('forest count')
}
logs.push('4000 subcubic forest controls passed');console.log(logs.join('\n'));
