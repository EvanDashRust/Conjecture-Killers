// Pass 982: literal complement block-chain/articulation geometry fixtures.
const ck=(b,m)=>{if(!b)throw Error(m)};
let fixtures=0,deleted=0,articulations=0,exclusive=0;
for(let n=3;n<=12;n++)for(let len=1;len<=6;len++){
 const x=0,q=1,adj=[[],[]],V=()=>{adj.push([]);return adj.length-1};
 const E=(a,b)=>{if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}};
 const P=(a,b,k)=>{let p=[a];for(let j=1;j<k;j++){let v=V();E(p.at(-1),v);p.push(v)}E(p.at(-1),b);p.push(b);return p};
 const roots=Array.from({length:n},V),marks=Array.from({length:n},V),slots=[];
 // Real cycle through q,x and every root; independent long tail to each marked endpoint.
 let C=[x,q,...roots];for(let i=0;i<C.length;i++)E(C[i],C[(i+1)%C.length]);
 for(let i=0;i<n;i++){P(roots[i],marks[i],len);slots.push(new Set(P(x,marks[i],4).slice(1,-1)))}
 const reach=(s,ban)=>{let a=[s],seen=new Set(a);for(let j=0;j<a.length;j++)for(let w of adj[a[j]])if(!ban.has(w)&&!seen.has(w)){seen.add(w);a.push(w)}return seen};
 for(let i=0;i<n;i++){let ban=slots[i];let removed= new Set(ban),allowed=Array.from({length:adj.length},(_,j)=>j).filter(v=>!ban.has(v));ck(reach(x,ban).size===allowed.length,"connected exterior");deleted++;
  for(let v of allowed){if(v===x||v===marks[i]||v===q)continue;let B=new Set([...removed,v]),side=reach(x,B);
   if(side.size===allowed.length-1)continue;articulations++;ck(side.has(q)&&!side.has(marks[i]),"q and hub same articulation side");for(let j=0;j<n;j++)if(j!==i){ck(side.has(marks[j])&&[...slots[j]].every(z=>side.has(z)),"other slot on common side");exclusive++}
  }
 }
 fixtures++;
}
console.log(JSON.stringify({fixtures,deleted,articulations,exclusive}));
