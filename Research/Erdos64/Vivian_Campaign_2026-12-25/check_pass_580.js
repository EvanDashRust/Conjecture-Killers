// Independent synthetic restoration tests; constructed graphs may contain dyadic cycles.
const result=(function(){
 let seed=580;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
 const check=(x,s)=>{if(!x)throw Error(s)};
 let stat={graphs:0,pendants:0,fullGateStars:0,directDecorations:0,branchDecorations:0,exceptionGates:0,distinctDecorations:0,privateInteriorVertices:0};
 for(let trial=0;trial<350;trial++){
   let adj=[];const node=()=>{adj.push(new Set());return adj.length-1},edge=(a,b)=>{adj[a].add(b);adj[b].add(a)};
   let y=node(),k=3+rand(6),contacts=Array.from({length:k},node);
   for(let i=0;i<k;i++)edge(contacts[i],contacts[(i+1)%k]);
   const pendants=[],marks=[],active=new Set(contacts),slots=new Set();
   function denseBranch(v,intoSlot=false,defect=false){
      if(defect){let a=node();edge(v,a);edge(a,y);return [a]}
      let a=Array.from({length:4},node);
      for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)edge(a[i],a[j]);
      edge(v,a[0]);edge(y,a[1]);if(intoSlot)a.forEach(v=>slots.add(v));return a;
   }
   for(let i=0;i<k;i++){
      let p=contacts[i],V=new Set([p]);let count=2+rand(5);
      for(let j=0;j<count;j++){
        let q=node();V.add(q);
        if(rand(2)===0)edge(p,q);
        else {for(let side=0;side<2;side++){let prev=p;for(let a=0;a<2+rand(3);a++){let u=node();V.add(u);edge(prev,u);prev=u}edge(prev,q)}}
        p=q;
      }
      marks.push(p);V.forEach(v=>active.add(v));pendants.push({V,a:contacts[i],b:p});
      denseBranch(p,true); // removed physical slot
      // Keep a separate branch guaranteeing degree at least two after deleting y/slot.
      denseBranch(p);
   }
   const markSet=new Set(marks);
   let gates=pendants.flatMap(p=>[...p.V].filter(v=>v!==p.a&&v!==p.b&&adj[v].size===2));
   let defectGate=gates.length&&rand(3)!==0?gates[rand(gates.length)]:-1;
   let defect=-1;
   for(let v of gates){
      if(v===defectGate){if(rand(2)===0){defect=v;continue;}else{defect=denseBranch(v,false,true)[0];continue}}
      if(rand(2)===0)edge(v,y);else denseBranch(v);
   }
   // Every central low site is an endpoint, not an interior gate.
   for(let v of contacts)if(adj[v].size<3)edge(v,y);
   for(let v=0;v<adj.length;v++)check(adj[v].size>=3||v===defect&&adj[v].size===2,"original degree");
   const J=v=>v!==y&&!slots.has(v),used=new Set();let ex=0;
   for(let P of pendants){
      stat.pendants++;
      const localDec=[];
      for(let v of P.V){
        if(v===P.a||v===P.b)continue;
        const degree=[...adj[v]].filter(u=>P.V.has(u)).length;
        if(degree!==2)continue;stat.fullGateStars++;
        check(!markSet.has(v),"unmarked gate");let interior;
        if(v===defect){ex++;stat.exceptionGates++;continue}
        if(adj[v].has(y)){interior=[];stat.directDecorations++}
        else{
          let w=[...adj[v]].find(u=>J(u)&&!P.V.has(u));check(w!==undefined,"missing branch");
          const Q=new Set([w]),queue=[w];
          for(let i=0;i<queue.length;i++)for(let u of adj[queue[i]])if(J(u)&&u!==v&&!Q.has(u)){Q.add(u);queue.push(u)}
          check([...Q].every(u=>!active.has(u)&&!markSet.has(u)),"inactive component");
          check([...Q].some(u=>adj[u].has(y)),"positive receiver");
          if(Q.has(defect)){ex++;stat.exceptionGates++;continue}
          interior=[...Q];stat.branchDecorations++;
        }
        const V=new Set([v,y,...interior]);
        for(let u of interior){check([...adj[u]].every(x=>V.has(x)),"lost original star");check(!used.has(u),"shared restored interiors");used.add(u);stat.privateInteriorVertices++}
        localDec.push({v,interior});
        stat.distinctDecorations++;
      }
      const restored=new Set([...P.V,y,...localDec.flatMap(d=>d.interior)]);
      check(restored.size<adj.length,"strict order");
      for(let d of localDec)check([...adj[d.v]].some(u=>u===y||d.interior.includes(u)),"positive gate");
   }
   check(ex<=(defect>=0?1:0),"too many exceptions");stat.graphs++;
 }
 return stat;
})();
console.log(JSON.stringify(result,null,2));
