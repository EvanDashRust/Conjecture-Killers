// Independent checker for Mabel's pinned circuit certificate and sharpness example.
// Usage: node Check-597-Mabel.js abelian_circuit_witnesses.json
"use strict";
function audit(bank) {
 const ok=(b,s)=>{if(!b)throw Error(s)};
 function frame(n,d){let e=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(d(j-i))e.push([i,j]);return e;}
 function ladder(n,mode){let e=[];for(let i=0;i<n;i++){e.push([i,n+i]);if(i+1<n){e.push([i,i+1]);e.push([n+i,n+i+1]);}}if(mode===1)e.push([0,n-1],[n,2*n-1]);if(mode===2)e.push([0,2*n-1],[n,n-1]);return e;}
 const frames={K4:frame(4,()=>true),theta:[[0,1],[0,1],[0,1]],double_pair:[[0,1],[0,1],[1,2],[1,2]],parallel:ladder(2,1),prism3:ladder(3,1),mob3:ladder(3,2),cube:ladder(4,1),mob4:ladder(4,2),line2:frame(7,d=>d===1||d===2),line4:frame(8,d=>d===1||d===4),ladder5:ladder(5,0)};
 const sig=e=>e.map(x=>x.slice().sort((a,b)=>a-b).join(",")).sort().join(";");
 const lex=(a,b)=>{for(let i=0;i<a.length;i++)if(a[i]!==b[i])return a[i]<b[i]?-1:1;return 0;};
 const counts={}; let total=0,collisions=0;
 ok(Object.keys(bank).length===Object.keys(frames).length,"frame count");
 for(let [name,expected] of Object.entries(frames)){
   let [edges,root]=bank[name];ok(sig(edges)===sig(expected),"edge frame "+name);
   let n=edges.length,stat={2:0,4:0,8:0,16:0,32:0};
   const zero=()=>Array(n).fill(0n);
   function rec(node,rel){
      let [word,coef,children]=node,k=word.length;
      ok(k in stat,"length");if(name==="theta")ok(k<=16,"subdivision cap");
      ok(coef.length===rel.length&&coef.every(Number.isSafeInteger),"coefficients");
      stat[k]++;total++;
      let states=[],v0=null,v=null,vectors=[zero()];
      for(let i=0;i<k;i++){
        let a=word[i];ok(Number.isSafeInteger(a)&&a!==0&&Math.abs(a)<=n,"edge index");
        let [u,w]=edges[Math.abs(a)-1];if(a<0)[u,w]=[w,u];
        if(i===0){v0=u;v=u;}
        ok(v===u&&word[(i+k-1)%k]!==-a,"cyclic incidence");
        states.push(u);v=w;
        let p=vectors[i].slice();p[Math.abs(a)-1]+=a>0?1n:-1n;vectors.push(p);
      }
      ok(v===v0,"closed");
      let pred=zero();for(let r=0;r<rel.length;r++)for(let j=0;j<n;j++)pred[j]+=BigInt(coef[r])*rel[r][j];
      ok(lex(pred,vectors[k])===0,"integer identity");
      let splits=new Map();
      for(let j=0;j<k;j++)for(let i=0;i<j;i++)if(states[i]===states[j]){
         collisions++;
         let x=vectors[j].map((v,p)=>v-vectors[i][p]), x0=x.find(v=>v!==0n);
         ok(x0!==undefined,"nonzero segment");if(x0<0n)x=x.map(v=>-v);
         splits.set(x.join(","),x);
      }
      let sorted=[...splits.values()].sort(lex);ok(sorted.length===children.length,"all collisions");
      children.forEach((c,i)=>rec(c,[...rel,sorted[i]]));
   }
   rec(root,[]);counts[name]=stat;
 }
 // Independently construct the Cayley graph, enumerate all nonrepeating
 // rooted paths through 15 edges; left translations cover every cycle.
 const mod=(x,m)=>(x%m+m)%m, key=v=>v.join(",");
 let p43=[1];for(let i=1;i<=12;i++)p43.push(p43[i-1]*43%65);ok(p43[12]===1,"action order");
 const mul=([a,i,f],[b,j,g])=>[mod(a+(f?-1:1)*p43[i]*b,65),mod(i+j,12),f^g];
 const gens=[[0,1,0],[0,11,0],[1,0,1]], id=[0,0,0], root=key(id),adj=new Map();
 for(let a=0;a<65;a++)for(let i=0;i<12;i++)for(let f=0;f<2;f++){
   let v=[a,i,f], s=new Set(gens.map(g=>key(mul(v,g))));
   ok(s.size===3&&!s.has(key(v)),"simple cubic");adj.set(key(v),s);
 }
 for(let [u,s]of adj)for(let v of s)ok(adj.get(v).has(u),"undirected");
 let seen=new Set([root]),todo=[root];for(let i=0;i<todo.length;i++)for(let v of adj.get(todo[i]))if(!seen.has(v)){seen.add(v);todo.push(v);}
 ok(seen.size===1560,"connected");
 let plen=0,cycleCounts={};seen=new Set([root]);
 function dfs(u,d){plen++;if(d>=2&&adj.get(u).has(root))cycleCounts[d+1]=(cycleCounts[d+1]||0)+1;if(d===15)return;for(let v of adj.get(u))if(!seen.has(v)){seen.add(v);dfs(v,d+1);seen.delete(v);}}
 dfs(root,0);ok(Object.keys(cycleCounts).join(",")==="12,14","short cycle lengths");
 const cyc=[[0,0,0],...[11,10,9,8,7,6,5,4,3,2].map(i=>[0,i,0]),...[2,3,4,5,6,7,8,9,10].map(i=>[29,i,1]),...[10,9,8,7,6,5].map(i=>[20,i,0]),...[5,4,3,2,1].map(i=>[43,i,1]),[0,1,0]].map(key);
 ok(cyc.length===32&&new Set(cyc).size===32,"32 distinct sites");
 ok(cyc.every((v,i)=>adj.get(v).has(cyc[(i+1)%32])),"actual 32 edges");
 return {total,collisions,counts,vertices:adj.size,rootedPaths:plen,cycleCounts,cycle32:cyc};
}
if(typeof module!=="undefined"&&require.main===module){
  console.log(JSON.stringify(audit(JSON.parse(require("fs").readFileSync(process.argv[2],"utf8"))),null,2));
}
