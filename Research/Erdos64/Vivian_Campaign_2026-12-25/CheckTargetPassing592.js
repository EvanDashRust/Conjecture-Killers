// Clean connector hitting-set check on actual synthetic arm banks.
let state=821594;function rnd(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n;}function ck(x,m){if(!x)throw Error(m);}
let trials=600,returns=0,connectors=0,deleted=0,lost=0,checks=0;
for(let tr=0;tr<trials;tr++){
 const d=tr%2===0?2:4,h=3+rnd(5),f=6+rnd(12),n=h+d*f+25,A=Array.from({length:n},()=>new Set()),H=new Set(Array.from({length:h},(_,i)=>i)),interior=new Set(),T=new Set(),bank=new Map();
 function add(u,v){if(u!==v){A[u].add(v);A[v].add(u);}}
 for(let i=0;i<f;i++){let hub=rnd(h),p=[hub];for(let j=0;j<d;j++){let v=h+d*i+j;p.push(v);if(j<d-1)interior.add(v);else{T.add(v);bank.set(v,p);}}for(let j=1;j<p.length;j++)add(p[j-1],p[j]);}
 for(let i=0;i<120;i++){let u=rnd(n),v=rnd(n);if(!interior.has(u)&&!interior.has(v))add(u,v);}
 let S=new Set(),picked=[[],[]];
 function find(t,len,wantH){let p=[t],used=new Set(p);function dfs(u,l){if(l===len)return wantH?H.has(u):T.has(u)&&u!==t;
  if(l&& H.has(u))return false;
  for(let v of A[u])if(!used.has(v)&&!S.has(v)&&!interior.has(v)){used.add(v);p.push(v);if(dfs(v,l+1))return true;p.pop();used.delete(v);}return false;}
  return dfs(t,0)?p.slice():null;
 }
 for(let c=0;c<2;c++){let len=c?2*d:d;for(let t of T){if(S.has(t))continue;let p=find(t,len,c===0);if(!p)continue;
   for(let v of p)if(!H.has(v)){ck(!S.has(v),"overlap");S.add(v);}
   picked[c].push(p);
 }
 // Removals only prohibit paths; verify maximality on all residual targets.
 for(let t of T)if(!S.has(t)){ck(!find(t,len,c===0),"unhit connector");checks++;}
 }
 let L=[...T].filter(x=>S.has(x)).length;
 ck(L<=d*picked[0].length+(2*d+1)*picked[1].length,"targets lost");
 ck(S.size<=d*picked[0].length+(2*d+1)*picked[1].length,"separator size");
 if(picked.every(ps=>ps.length<=2*h)){ck(L<=(6*d+2)*h&&S.size<=(6*d+2)*h,"conditional bound");}
 returns+=picked[0].length;connectors+=picked[1].length;deleted+=S.size;lost+=L;
}
console.log(JSON.stringify({trials,returns,connectors,deleted,lost,checks}));
