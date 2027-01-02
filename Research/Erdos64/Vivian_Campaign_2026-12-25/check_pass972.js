// Pass 972: synthetic physical through-core, boundary and exterior pairing controls.
const ck=(b,m)=>{if(!b)throw Error(m)};
let state=0x53af01;function rnd(){state=(Math.imul(state,1664525)+1013904223)>>>0;return state}
let hosts=0,components=0,pairs=0,cycles=0,transfer=0,closures=0;
const range=n=>Array.from({length:n},(_,i)=>i);
for(let trial=0;trial<1200;trial++){
 const n=6,Y=6,W=7,X=8,Z=9,adj=Array.from({length:10},()=>[]);
 const edge=(a,b)=>{if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}};
 const vert=()=>{adj.push([]);return adj.length-1};
 const path=(a,b,len)=>{let p=[a];for(let i=1;i<len;i++){let v=vert();edge(p.at(-1),v);p.push(v)}edge(p.at(-1),b);p.push(b);return p};
 // Base chain ensures all original open vertices lie on true Y,W paths.
 edge(Y,0);edge(n-1,W);for(let i=0;i+1<n;i++)edge(i,i+1);
 for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rnd()%7===0)edge(i,j);
 for(let i=1;i<n;i++)if(rnd()%9===0)edge(Y,i);
 for(let i=0;i<n-1;i++)if(rnd()%9===0)edge(W,i);
 let M=new Set();for(let i=0;i<n;i++)if(adj[i].length===2&&!adj[i].some(v=>M.has(v))&&rnd()%3!==0)M.add(i);
 if(M.size<2)continue;
 const arms=new Map();for(let v of M)arms.set(v,path(X,v,3+rnd()%3));
 const hull=path(X,Y,2);path(W,Z,2);
 let C=[],seen=new Set();
 for(let i=0;i<n;i++)if(!M.has(i)&&!seen.has(i)){
   let q=[i];seen.add(i);for(let j=0;j<q.length;j++)for(let u of adj[q[j]])if(u<n&&!M.has(u)&&!seen.has(u)){seen.add(u);q.push(u)}
   let S=new Set(q),L=[...new Set(q.flatMap(v=>adj[v].filter(u=>!S.has(u))))];
   ck(L.length>=2,"through-core one label");ck(L.every(v=>M.has(v)||v===Y||v===W),"true boundary");
   C.push({S,L});components++;
 }
 const proper=(a,b,S)=>{let out=[];function dfs(v,p){if(v===b){out.push(p);return}for(let w of adj[v])if(!p.includes(w)&&(S.has(w)||w===b))dfs(w,[...p,w])}dfs(a,[a]);return out};
 const join=(...p)=>p.reduce((a,b)=>{if(!a.length)return [...b];ck(a.at(-1)===b[0],"join");return a.concat(b.slice(1))},[]);
 const rev=p=>[...p].reverse();
 const signedExterior=(a,b)=>M.has(a)&&M.has(b)?join(rev(arms.get(a)),arms.get(b)):a===Y?join(rev(hull),arms.get(b)):join(rev(arms.get(a)),hull);
 function validate(p,S,a,b){ck(p[0]===a&&p.at(-1)===b,"ends");ck(new Set(p).size===p.length,"simple");ck(p.slice(1,-1).every(v=>!S.has(v)),"exterior disjoint");ck(p.every((v,i)=>i===0||adj[p[i-1]].includes(v)),"actual edges")}
 for(let c of C)for(let i=0;i<c.L.length;i++)for(let j=i+1;j<c.L.length;j++){
   let a=c.L[i],b=c.L[j];pairs++;
   if(a!==W&&b!==W){let p=signedExterior(a,b);validate(p,c.S,a,b);closures++}
   if(M.has(a)&&M.has(b))for(let P of proper(a,b,c.S)){
    let cycle=join(arms.get(a),P,rev(arms.get(b)));ck(new Set(cycle.slice(0,-1)).size===cycle.length-1,"literal hub cycle");
    // Z approach to first ordinary cycle hit, excluding other old labels Y and X and hull.
    let set=new Set(cycle.slice(1,-1)),q=[[Z]],seen2=new Set([Z]),p2;
    for(let i=0;i<q.length&&!p2;i++){let p=q[i],v=p.at(-1);if(set.has(v)){p2=p;break}for(let u of adj[v])if(u!==Y&&u!==X&&!seen2.has(u)){seen2.add(u);q.push([...p,u])}}
    ck(p2,"actual ordinary approach");let k=cycle.indexOf(p2.at(-1)),r1=cycle.slice(0,k+1),r2=rev(cycle.slice(k)),Pz=join(r1.length>=r2.length?r1:r2,rev(p2));
    ck(new Set(Pz).size===Pz.length,"long lifted proper path");ck(Pz[0]===X&&Pz.at(-1)===Z&&2*(Pz.length-1)>=cycle.length-1,"half cycle cap");cycles++;
   }
 }
 for(let i=0;i<C.length;i++)if(C[i].L.includes(W))for(let t of C[i].L.filter(z=>z!==W)){
  let I=proper(W,t,C[i].S)[0];ck(I,"witness path");
  for(let j=0;j<C.length;j++)if(i!==j&&C[j].L.includes(W))for(let r of C[j].L.filter(z=>z!==W)){
   let p=r===t?I:t===Y?join(I,rev(hull),arms.get(r)):r===Y?join(I,rev(arms.get(t)),hull):join(I,rev(arms.get(t)),arms.get(r));
   validate(p,C[j].S,W,r);transfer++;
  }
 }
 hosts++;
}
console.log(JSON.stringify({hosts,components,pairs,cycles,transfer,closures}));
