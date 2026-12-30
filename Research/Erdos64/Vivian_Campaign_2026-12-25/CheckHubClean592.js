// Independent clean-layer controls for the physical equal-power projections.
// Synthetic graphs are not assumed dyadic-free; confirm actual cycles on
// repeated endpoint pairs or equal-hub links.
let st=443592;function rnd(n){st=(Math.imul(st,1664525)+1013904223)>>>0;return st%n;}function ck(x,m){if(!x)throw Error(m);}
let graphs=0,orig=0,surv=0,twoneighbors=0,middles=0,external=0,removed=0,links=0,repeated=0,loopCycles=0,conditionalGood=0;
for(let t=0;t<1000;t++){
 let h=1+rnd(12),nU=12+rnd(45),n=h+nU+2*nU,A=Array.from({length:n},()=>new Set()),H=new Set(Array.from({length:h},(_,i)=>i)),B=Array.from({length:nU},(_,i)=>h+i);
 function add(u,v){if(u!==v){A[u].add(v);A[v].add(u);}}
 for(let u of B){add(u,rnd(h));if(h>1&&rnd(6)===0)add(u,rnd(h));}
 for(let u of B)if(A[u].size<3&&rnd(3)===0){let v=B[rnd(B.length)];if(A[v].size<3)add(u,v);}
 for(let u of B)while(A[u].size<3)add(u,h+nU+rnd(2*nU));
 function checkPath(p){ck(new Set(p).size===p.length,"repeated");for(let i=1;i<p.length;i++)ck(A[p[i-1]].has(p[i]),"false edge");}
 function proj(arms,anchors,length){let seen=new Set(),pairs=new Map(),good=true;
  for(let p of arms){links++;ck(p.length===length+1,"length");ck(anchors.has(p[0])&&anchors.has(p.at(-1)),"terminal");
   let loop=p[0]===p.at(-1),path=loop?p.slice(0,-1):p;checkPath(path);
   if(loop){ck(length>=4&&A[path.at(-1)].has(path[0]),"closed path");loopCycles++;good=false;}
   for(let v of p.slice(1,-1)){ck(!anchors.has(v)&&!seen.has(v),"interior privacy");seen.add(v);}
   if(loop)continue;
   let key=[p[0],p.at(-1)].sort((a,b)=>a-b).join(","),other=pairs.get(key);
   if(other){if(other[0]!==p[0])other=other.slice().reverse();let cycle=[...p,...other.slice(1,-1).reverse()];checkPath(cycle);ck(A[cycle.at(-1)].has(cycle[0])&&cycle.length===2*length,"real repeated pair cycle");repeated++;good=false;}else pairs.set(key,p);
  }
  return good&&arms.length<=2*anchors.size;
 }
 const multi=B.filter(u=>[...A[u]].filter(v=>H.has(v)).length>=2),M=new Set(multi);
 let ok=proj(multi.map(u=>{let a=[...A[u]].filter(v=>H.has(v));return [a[0],u,a[1]];}),H,2);
 const U=B.filter(u=>!M.has(u)),S=new Set(U),owner=new Map(U.map(u=>[u,[...A[u]].find(v=>H.has(v))]));
 const mids=U.filter(u=>[...A[u]].filter(v=>S.has(v)).length===2),used=new Set(),paths=[];
 for(let m of mids){let [a,b]=[...A[m]].filter(v=>S.has(v));if([a,m,b].some(v=>used.has(v)))continue;
  paths.push([owner.get(a),a,m,b,owner.get(b)]);for(let v of [a,m,b])used.add(v);}
 ck(mids.length<=9*paths.length,"segment cover");ok=proj(paths,H,4)&&ok;
 const X=[];for(let x=0;x<n;x++)if(!H.has(x)&&!S.has(x)&&[...A[x]].filter(v=>S.has(v)).length>=2)X.push(x);
 const chosen=X.map(x=>{let [a,b]=[...A[x]].filter(v=>S.has(v));return [owner.get(a),a,x,b,owner.get(b)];});
 let colors=[];
 for(let p of chosen){let usedColor=new Set();for(let j=0;j<colors.length;j++)if(colors[j].some(q=>q.slice(1,-1).some(x=>p.slice(1,-1).includes(x))))usedColor.add(j);
  let c=0;while(usedColor.has(c))c++;ck(c<3,"color");if(!colors[c])colors[c]=[];colors[c].push(p);}
 let best=colors.sort((a,b)=>b.length-a.length)[0]||[];ck(X.length<=3*best.length,"color cover");ok=proj(best,H,4)&&ok;
 const XS=new Set(X),touch=U.filter(u=>[...A[u]].some(x=>XS.has(x)));
 ok=proj(touch.map(u=>[owner.get(u),u,[...A[u]].find(x=>XS.has(x))]),new Set([...H,...X]),2)&&ok;
 const bad=new Set([...mids,...touch]),remain=U.filter(u=>!bad.has(u)),arms=[];
 for(let u of remain){let v=[...A[u]].find(v=>!H.has(v)&&!S.has(v));ck(v!==undefined&&!XS.has(v),"no fresh end");arms.push([owner.get(u),u,v]);}
 const V=new Set();for(let p of arms){checkPath(p);ck(!V.has(p[2])&&![...S].includes(p[2]),"endpoint collision");V.add(p[2]);}
 if(ok){ck(remain.length>=B.length-34*h,"linear cleaning");conditionalGood++;}
 graphs++;orig+=B.length;surv+=remain.length;twoneighbors+=multi.length;middles+=mids.length;external+=X.length;removed+=touch.length;
}
console.log(JSON.stringify({graphs,orig,surv,twoneighbors,middles,external,removed,links,repeated,loopCycles,conditionalGood}));