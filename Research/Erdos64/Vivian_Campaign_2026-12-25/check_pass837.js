// Pass837: deterministic gap/tail inheritance and physical descent controls.
// Synthetic examples check geometry; no dyadic-free minimum is asserted.
const assert=(x,s)=>{if(!x)throw Error(s)};
const uniq=a=>[...new Set(a)].sort((a,b)=>a-b);
const sums=(A,B)=>uniq(A.flatMap(a=>B.map(b=>a+b)));
function inheritance(menus,a,b,P){
 let S=menus.reduce(sums,[0]);assert(S.at(-1)===P&&S.includes(a)&&S.includes(b)&&!S.some(x=>a<x&&x<b),"gap premise");
 let ans=null;function rec(i,left,rep){if(i===menus.length){if(left===0)ans=rep;return}for(let x of menus[i]){if(ans)return;if(x<=left)rec(i+1,left-x,[...rep,x])}}
 rec(0,b,[]);assert(ans,"representation");
 let j=ans.findIndex((x,i)=>x>menus[i][0]);assert(j>=0,"nonminimum");
 let A=menus[j],B=ans[j],aa=A[A.indexOf(B)-1],pp=A.at(-1);
 assert(B-aa>=b-a&&pp-B<=P-b&&aa<=a,"gap/tail inheritance");return {j,a:aa,b:B,P:pp};
}
function graph(n){return Array.from({length:n},()=>new Set())}
function edge(G,a,b){assert(a!==b,"loop");G[a].add(b);G[b].add(a)}
function addPath(G,a,b,len){let p=[a];for(let k=1;k<len;k++){p.push(G.length);G.push(new Set())}p.push(b);for(let k=1;k<p.length;k++)edge(G,p[k-1],p[k]);return p}
function paths(G,s,t,V=null){let out=[];function dfs(v,p,seen){if(v===t){out.push(p);return}for(let w of G[v])if((!V||V.has(w))&&!seen.has(w)){seen.add(w);dfs(w,[...p,w],seen);seen.delete(w)}}dfs(s,[s],new Set([s]));return out}
function menu(G,s,t,V){return uniq(paths(G,s,t,V).map(p=>p.length-1))}
function comps(G,V){let left=new Set(V),out=[];for(let root of V){if(!left.has(root))continue;let A=new Set([root]),q=[root];left.delete(root);for(let i=0;i<q.length;i++)for(let w of G[q[i]])if(left.has(w)){left.delete(w);A.add(w);q.push(w)}out.push(A)}return out}
function blocks(G,V){
 let timer=0,disc=new Map(),low=new Map(),stack=[],out=[];
 function dfs(v,p){disc.set(v,++timer);low.set(v,timer);for(let w of G[v])if(V.has(w)){if(w===p)continue;if(!disc.has(w)){stack.push([v,w]);dfs(w,v);low.set(v,Math.min(low.get(v),low.get(w)));if(low.get(w)>=disc.get(v)){let A=new Set();while(stack.length){let e=stack.pop();A.add(e[0]);A.add(e[1]);if(e[0]===v&&e[1]===w)break}out.push(A)}}else if(disc.get(w)<disc.get(v)){stack.push([v,w]);low.set(v,Math.min(low.get(v),disc.get(w)))}}}
 dfs([...V][0],-1);assert(disc.size===V.size,"connected");return out;
}
let chainCases=0,sumCases=0,geometry=0,parallel=0,highOnly=0,mixed=0,closed=0;
function blockInherit(G,V,s,t,a,b,P){let ps=paths(G,s,t,V),Q=ps.reduce((x,y)=>x.length>y.length?x:y),on=new Set(ps.flat());assert(on.size===V.size,"all sites on paths");let Bs=blocks(G,V),terms=[];for(let C of Bs){let inds=Q.map((v,i)=>C.has(v)?i:-1).filter(i=>i>=0);assert(inds.length>=2,"block on chain");let x=Q[inds[0]],y=Q[inds.at(-1)];terms.push({C,x,y,M:menu(G,x,y,C)})}
 let M=terms.map(o=>o.M).reduce(sums,[0]);assert(M.join()==uniq(ps.map(p=>p.length-1)).join(),"block chain exact");let z=inheritance(terms.map(t=>t.M),a,b,P);assert(terms[z.j].C.size>=3,"nonbridge variable");chainCases++;return z;
}
let seed=837;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
for(let z=0;z<1500;z++){
 let A=Array.from({length:2+z%5},()=>uniq(Array.from({length:1+Math.floor(rnd()*5)},()=>1+Math.floor(rnd()*35))));let S=A.reduce(sums,[0]);for(let i=1;i<S.length;i++){inheritance(A,S[i-1],S[i],S.at(-1));sumCases++}
}
for(let z=0;z<180;z++){
 // Two to four true parallel branches, each a chain of choices.
 let G=graph(2);let Bnum=2+z%3;
 for(let k=0;k<Bnum;k++){
  let L=G.length;G.push(new Set());let R=G.length;G.push(new Set());edge(G,0,L);edge(G,R,1);
  let u=L;for(let j=0;j<1+(z+k)%2;j++){let v=j===0&&(z+k)%2===0?R:(j===1?R:G.length);if(v===G.length)G.push(new Set());let a=2+Math.floor(rnd()*5),b=a+1+Math.floor(rnd()*9);addPath(G,u,v,a);addPath(G,u,v,b);u=v}
 }
 let all=new Set(G.keys()),M=menu(G,0,1,all),P=M.at(-1),C=comps(G,new Set([...all].filter(v=>v>1)));
 for(let j=1;j<M.length;j++){let a=M[j-1],b=M[j],W=P-b,g=b-a;if(g<W+3)continue;for(let X of C){let V=new Set([...X,0,1]),L=menu(G,0,1,V);if(!L.includes(b))continue;if(!L.some(x=>x<=a)){assert(L[0]===b,"high-only");assert(L.at(-1)<2*L[0]-3,"must fail finite comparison");highOnly++;continue}let aa=L.filter(x=>x<=a).at(-1),bb=L.find(x=>x>=b);assert(bb-aa>=g&&L.at(-1)-bb<=W,"parallel transfer");blockInherit(G,V,0,1,aa,bb,L.at(-1));parallel++}}
 // Every longest path in this fixture supplies only genuine components/ears.
 let Q=paths(G,0,1,all).reduce((x,y)=>x.length>y.length?x:y),idx=new Map(Q.map((v,i)=>[v,i]));
 let off=comps(G,new Set([...all].filter(v=>!idx.has(v))));
 for(let Z of off){let ct=uniq([...Z].flatMap(v=>[...G[v]].filter(w=>idx.has(w)).map(w=>idx.get(w))));
  if(ct.length!==2)continue;let [i,j]=ct,V=new Set([...Z,Q[i],Q[j]]),L=menu(G,Q[i],Q[j],V),span=j-i;
  for(let k=1;k<M.length;k++){let a=M[k-1],b=M[k],W=P-b,H=P-a;let lo=L.filter(x=>x<=span-H),hi=L.filter(x=>x>=span-W);if(!lo.length||!hi.length)continue;assert(!L.some(x=>span-H<x&&x<span-W),"mixed translated gap");let aa=lo.at(-1),bb=hi[0];assert(bb-aa>=b-a&&L.at(-1)-bb<=W&&V.size<G.length,"mixed strict");blockInherit(G,V,Q[i],Q[j],aa,bb,L.at(-1));mixed++}
 }
 geometry++;
}
for(let z=0;z<80;z++){
 // Long outer rail, interior shortcut(s), same-end closing edge.
 let G=graph(2),Q=addPath(G,0,1,12+z%13);edge(G,0,1);let i=2+z%3,j=Q.length-3;addPath(G,Q[i],Q[j],2+z%2);
 let all=new Set(G.keys()),M=menu(G,0,1,all),P=M.at(-1);assert(P===Q.length-1,"longest rail");
 let idx=new Map(Q.map((v,k)=>[v,k])),off=comps(G,new Set([...all].filter(v=>!idx.has(v))));
 for(let l=0;l<Q.length;l++)for(let r=l+1;r<Q.length;r++){
  if(l===0&&r===Q.length-1)continue;
  let V=new Set(Q.slice(l,r+1));for(let Z of off){let ct=uniq([...Z].flatMap(v=>[...G[v]].filter(w=>idx.has(w)).map(w=>idx.get(w))));if(ct.every(t=>l<=t&&t<=r))for(let v of Z)V.add(v)}
  if([...V].some(v=>v!==Q[l]&&v!==Q[r]&&[...G[v]].some(w=>!V.has(w))))continue;
  let L=menu(G,Q[l],Q[r],V),span=r-l;assert(L.at(-1)===span,"closed max");
  for(let k=1;k<M.length;k++){let a=M[k-1],b=M[k],W=P-b,H=P-a;let lo=L.filter(x=>x<=span-H),hi=L.filter(x=>x>=span-W);if(!lo.length||!hi.length)continue;let aa=lo.at(-1),bb=hi[0];assert(!L.some(x=>span-H<x&&x<span-W)&&bb-aa>=b-a&&L.at(-1)-bb<=W&&V.size<G.length&&aa<a,"closed strict");blockInherit(G,V,Q[l],Q[r],aa,bb,L.at(-1));closed++}
 }
 geometry++;
}
console.log(JSON.stringify({sumCases,geometry,chainCases,parallel,highOnly,mixed,closed}));

let windows=0,earPairs=0,boxTests=0,maxRank=0,nestedCycles=0;
function boxAudit(G,Q){
 let all=new Set(G.keys()),P=Q.length-1,M=menu(G,Q[0],Q[P],all);if(M.at(-1)!==P)return;
 let idx=new Map(Q.map((v,j)=>[v,j])),off=comps(G,new Set([...all].filter(v=>!idx.has(v))));
 let bodies=off.map(C=>({C,ct:uniq([...C].flatMap(v=>[...G[v]].filter(w=>idx.has(w)).map(w=>idx.get(w))))}));
 for(let k=1;k<M.length;k++){
  let H=P-M[k-1],W=P-M[k],L=Math.floor((H+1)/2);if(L<1)continue;
  let limit=Math.floor(W/2)+2,ears=[];
  for(let B of bodies){
   for(let i=0;i<=P;i+=H+2){assert(B.ct.filter(j=>i<=j&&j<=i+H+1).length<=limit,"local contacts");windows++}
   let chosen=null;
   for(let i of B.ct)for(let j of B.ct)if(i<j){let V=new Set([...B.C,Q[i],Q[j]]),A=paths(G,Q[i],Q[j],V).filter(p=>p.length>2);if(A.length){let p=A.reduce((x,y)=>x.length<=y.length?x:y);if(j-i-(p.length-1)>=H)chosen={i,j,p:p.length-1,path:p}}}
   if(chosen)ears.push(chosen);
  }
  for(let i=0;i<=P;i++)for(let j=i+2;j<=P;j++)if(G[Q[i]].has(Q[j])&&j-i-1>=H)ears.push({i,j,p:1,path:[Q[i],Q[j]]});
  let boxes=new Map();
  for(let e of ears){let key=[Math.floor(e.i/L),Math.floor(e.j/L)].join(",");if(!boxes.has(key))boxes.set(key,[]);boxes.get(key).push(e)}
  for(let E of boxes.values()){
   E.sort((a,b)=>a.i-b.i||b.j-a.j);let rank=[];
   for(let i=0;i<E.length;i++){
    let z=1;
    for(let j=0;j<i;j++){
     let a=E[j],b=E[i];if(a.i<b.i&&a.j<b.j){assert(b.i<a.j,"overlap");let s=b.i-a.i+b.j-a.j-a.p-b.p;assert(0<=s&&s<=W&&M.includes(P-s),"reversal");z=Math.max(z,rank[j]+1);earPairs++}
     if(a.i<=b.i&&b.j<=a.j){let cc=a.p+b.p+(b.i-a.i)+(a.j-b.j);assert(cc>=3,"nested cycle geometry");let vv=[...a.path,...Q.slice(b.j+1,a.j).reverse(),...b.path.slice().reverse(),...Q.slice(a.i+1,b.i)]; // check the sum with a direct edge-walk instead
      let walk=[...a.path];for(let x=a.j-1;x>=b.j;x--)walk.push(Q[x]);walk.push(...b.path.slice(b.i===a.i?1:0,-1).reverse());for(let x=b.i-1;x>a.i;x--)walk.push(Q[x]);
      assert(walk.length===cc&&new Set(walk).size===cc&&walk.every((v,k)=>G[v].has(walk[(k+1)%walk.length])),"nested physical cycle");nestedCycles++;
     }
    }
    rank.push(z);
   }
   assert(rank.every(z=>z<=limit),"box rank");maxRank=Math.max(maxRank,...rank);boxTests++;
  }
 }
}
for(let z=0;z<40;z++){
 let G=graph(2),Q=addPath(G,0,1,12+z%9);for(let j=0;j<2+z%4;j++){let v=G.length;G.push(new Set());for(let t=j;t<Q.length;t+=4+z%3)edge(G,v,Q[t])}boxAudit(G,Q)
}
for(let z=0;z<30;z++){
 let G=graph(2),Q=addPath(G,0,1,12+z%9);for(let j=0;j<Math.floor(Q.length/3);j++)edge(G,Q[j],Q[Q.length-1-j]);boxAudit(G,Q)
}
for(let z=0;z<30;z++){
 let G=graph(2),Q=addPath(G,0,1,14+z%13),v=G.length;G.push(new Set());for(let t=0;t<Q.length;t+=3+z%3)edge(G,v,Q[t]);boxAudit(G,Q)
}
for(let z=0;z<30;z++){
 let G=graph(2),Q=addPath(G,0,1,20+z%11),a=z%3,b=10+z%3;edge(G,Q[a],Q[b]);edge(G,Q[a+1],Q[b+1]);boxAudit(G,Q)
}
console.log(JSON.stringify({windows,earPairs,boxTests,maxRank,nestedCycles}));
