// Pass 986: actual nested high-hub branch fixtures, no true-minimum claims.
const assert=(x,s)=>{if(!x)throw Error(s)};
function fixture(seed){let E=[],N=0,hubs=[],add=(a,b)=>E.push([a,b]),site=()=>N++;
 const q=site(),x=site();hubs.push(x);
 function module(a,b,depth,choice){let ring=Array.from({length:11},()=>site()),y=site();hubs.push(y);
  for(let i=0;i<ring.length;i++)add(ring[i],ring[(i+1)%ring.length]);add(a,ring[0]);add(b,ring[1]);
  for(let i=2;i<ring.length;i++){
   if(depth>0&&i===2){module(y,ring[i],depth-1,choice);}
   else if((i+choice)%4===0){let p=site(),u=site(),v=site(),w=site();for(let [j,k] of [[p,v],[p,w],[u,v],[u,w],[v,w]])add(j,k);add(y,p);add(ring[i],u)}
   else add(y,ring[i]);
  }
 }
 let C=[q,...Array.from({length:13},()=>site())];for(let i=0;i<C.length;i++)add(C[i],C[(i+1)%C.length]);
 for(let i=1;i<C.length;i++){if(i===1||i===2&&seed%3===0){module(x,C[i],seed%3,seed)}
  else if((i+seed)%3===0){let p=site(),u=site(),v=site(),w=site();for(let [j,k] of [[p,v],[p,w],[u,v],[u,w],[v,w]])add(j,k);add(x,p);add(C[i],u)}
  else add(x,C[i])}
 return {N,E,q,hubs}
}
function adj(N,E,O=new Set()){let A=Array.from({length:N},()=>[]);for(let [u,v] of E)if(!O.has(u)&&!O.has(v)){A[u].push(v);A[v].push(u)}return A}
function cc(A,O){let seen=new Set(O),res=[];for(let v=0;v<A.length;v++){if(seen.has(v))continue;let s=new Set([v]),Q=[v];seen.add(v);for(let i=0;i<Q.length;i++)for(let u of A[Q[i]])if(!seen.has(u)){seen.add(u);s.add(u);Q.push(u)}res.push(s)}return res}
function block(N,E,x,q){let C=new Set(Array.from({length:N},(_,i)=>i).filter(i=>i!==x));for(let r=0;r<N;r++){if(r===x||r===q)continue;let O=new Set([x,r]),A=adj(N,E,O),S=cc(A,O).find(s=>s.has(q));for(let u of [...C])if(u!==r&&!S.has(u))C.delete(u)}return C}
let fixtures=0,branches=0,pairs=0,nested=0,disjoint=0,exterior=0;
for(let seed=0;seed<80;seed++){
 let {N,E,q,hubs}=fixture(seed),F=adj(N,E);for(let v=0;v<N;v++)assert(v===q?F[v].length===2:F[v].length>=3,'full stars');let all=[];
 for(let x of hubs){assert(F[x].length>=7,'high');let C=block(N,E,x,q),O=new Set([x,...C]),B=cc(adj(N,E,O),O);
  for(let U of B){let contacts=new Set();for(let v of U)for(let w of F[v])if(!U.has(w))contacts.add(w);assert(contacts.size===2&&contacts.has(x),'two contacts');let a=[...contacts].find(v=>v!==x);assert(C.has(a)&&F[a].length<=4,'gate');
   let G=adj(N,E,U);assert(cc(G,U).length===1,'complement connected');for(let d=0;d<N;d++)if(!U.has(d)){let R=new Set([...U,d]);assert(cc(adj(N,E,R),R).length===1,'complement 2-connected');exterior++}
   all.push({x,a,U});branches++;
  }
 }
 for(let i=0;i<all.length;i++)for(let j=i+1;j<all.length;j++){let A=all[i],B=all[j],over=[...A.U].some(v=>B.U.has(v));pairs++;
  if(A.U.has(B.x)){assert([...B.U].every(v=>A.U.has(v)),'nested');assert(B.a===A.a||A.U.has(B.a),'nested gate');nested++}
  else if(B.U.has(A.x)){assert([...A.U].every(v=>B.U.has(v)),'nested reverse');assert(A.a===B.a||B.U.has(A.a),'nested reverse gate');nested++}
  else{assert(!over&&!A.U.has(B.a)&&!B.U.has(A.a),'disjoint supports and gates');disjoint++}
 }
 fixtures++;
}
console.log('Nested degree-valid physical fixtures: '+fixtures+'; branches '+branches);
console.log('Literal complement vertex-deletion checks: '+exterior);
console.log('Branch pair checks: '+pairs+'; proper nesting '+nested+'; disjoint '+disjoint);
// Abstract crossing contacts with actual boundary incidence conditions.
// The gate-containing union has no ordinary boundary except the two hubs.
let count=0;
for(let k=1;k<=20;k++){const x=0,y=1,a=2,b=3,q=4,N=5+k,E=[[x,b],[y,a]];let I=Array.from({length:k},(_,i)=>5+i);for(let t of I)E.push([a,t],[b,t]);let A=new Set([b,...I]),B=new Set([a,...I]),U=new Set([...A,...B]),F=adj(N,E);
 for(let v of A)for(let w of F[v])assert(A.has(w)||w===x||w===a,'boundary A');for(let v of B)for(let w of F[v])assert(B.has(w)||w===y||w===b,'boundary B');
 for(let v of U)for(let w of F[v])assert(U.has(w)||w===x||w===y,'union boundary');count++;
}
console.log('Crossing union boundary controls: '+count);
console.log('All finite controls passed. These layouts are not claimed dyadic-free minima.');
