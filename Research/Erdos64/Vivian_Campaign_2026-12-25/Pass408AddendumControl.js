"use strict";
let seed=0x408caffe;function r(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n;}
function ok(x,m){if(!x)throw Error(m);}
function graph(n){return Array.from({length:n},()=>new Set());}
function add(G,a,b){G[a].add(b);G[b].add(a);}
let out={forestFixtures:0,lowComponents:0,tokens:0,pairedPaths:0,freeHighPaths:0,unusedTokens:0,excludedTokens:0};
for(let i=0;i<2500;i++){
 let n=4+r(100),G=graph(n);
 for(let v=1;v<n;v++)if(r(7)!==0)add(G,v,r(v));
 // Treat any high-degree site, and some other sites, as a free high label.
 let H=new Set([...G.keys()].filter(u=>G[u].size>3||r(5)===0)),F=new Set([...G.keys()].filter(u=>!H.has(u))),used=new Set(),seen=new Set(),pro=graph(n);
 let tokens=0,pairs=0,comp=0,high=0,excluded=0;
 for(let u of F){if(seen.has(u))continue;comp++;let q=[u],par=new Map([[u,-1]]),direct=new Map(),done=new Map();seen.add(u);
  for(let j=0;j<q.length;j++){let v=q[j],a=[];for(let w of G[v])if(H.has(w))a.push({end:w,s:[v]});else if(!seen.has(w)){seen.add(w);par.set(w,v);q.push(w);}
   // Fill residual degree to three by adding distinct excluded boundary labels.
   for(let k=G[v].size;k<3;k++){a.push({end:n+3*v+k,s:[v]});excluded++;}
   direct.set(v,a);tokens+=a.length;
  }
  for(let j=q.length-1;j>=0;j--){let v=q[j],a=[...direct.get(v)];
   for(let w of G[v])if(par.get(w)===v&&done.get(w)){let t=done.get(w);a.push({end:t.end,s:[...t.s,v]});}
   ok(a.length<=(j===0?3:2),"token branching");
   if(a.length>=2){let x=a[0],y=a[1],ss=new Set([...x.s,...y.s]);for(let z of ss){ok(!used.has(z),"private path support");used.add(z);}ok(x.end!==y.end,"excluded loop in full forest");
    if(H.has(x.end)&&H.has(y.end)){ok(!pro[x.end].has(y.end),"no parallel forest paths");add(pro,x.end,y.end);high++;}
    pairs++;done.set(v,null);
   }else done.set(v,a[0]||null);
  }
 }
 ok(2*pairs>=tokens-comp,"pair count");
 // Any actual projection among free high labels must be a forest (including isolated labels).
 let seenH=new Set(),c=0;for(let v of H)if(!seenH.has(v)){c++;let q=[v];seenH.add(v);for(let j=0;j<q.length;j++)for(let u of pro[q[j]])if(!seenH.has(u)){seenH.add(u);q.push(u);}}
 ok(high===H.size-c,"acyclic high projection");
 ok(tokens===F.size+2*comp,"full-degree ledger");
 out.forestFixtures++;out.lowComponents+=comp;out.tokens+=tokens;out.pairedPaths+=pairs;out.freeHighPaths+=high;out.unusedTokens+=tokens-2*pairs;out.excludedTokens+=excluded;
}
console.log(JSON.stringify(out,null,2));
