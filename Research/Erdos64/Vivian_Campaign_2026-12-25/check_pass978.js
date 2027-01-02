// Pass 978: arbitrary path trimming and literal three-contact restored tails.
const ck=(b,m)=>{if(!b)throw Error(m)};
let state=0x852af;function rand(){state=(Math.imul(state,1664525)+1013904223)>>>0;return state}
let hosts=0,pieces=0,paths=0,retained=0,trim=0,through=0,restore=0;
for(let trial=0;trial<240;trial++){
 const n=6,s=n,t=n+1,adj=Array.from({length:n+2},()=>[]);
 const E=(a,b)=>{if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}};
 E(s,0);E(n-1,t);for(let i=0;i+1<n;i++)E(i,i+1);E(s,t);
 for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rand()%7===0)E(i,j);
 for(let i=1;i<n;i++)if(rand()%10===0)E(s,i);
 for(let i=0;i<n-1;i++)if(rand()%10===0)E(t,i);
 const V=new Set(Array.from({length:n+2},(_,i)=>i));
 const allPaths=(a,b,S)=>{let out=[];const dfs=(v,p)=>{if(v===b){out.push(p);return}for(let w of adj[v])if(S.has(w)&&!p.includes(w)&&!(v===s&&w===t)&&!(v===t&&w===s))dfs(w,[...p,w])};dfs(a,[a]);return out};
 let ST=allPaths(s,t,V),P=Math.max(...ST.map(p=>p.length-1)),U=[];
 for(let mask=1;mask<1<<n;mask++){
  let S=new Set([...V].filter(v=>v<n&&(mask>>v&1)));
  if([...S].some(v=>adj[v].includes(t)))continue;
  let q=[[...S][0]],seen=new Set(q);for(let i=0;i<q.length;i++)for(let w of adj[q[i]])if(S.has(w)&&!seen.has(w)){seen.add(w);q.push(w)}
  if(seen.size!==S.size)continue;let B=[...new Set([...S].flatMap(v=>adj[v].filter(w=>!S.has(w))))];
  if(B.length===2)U.push({S,B,mask});
 }
 U=U.filter(a=>!U.some(b=>a.mask!==b.mask&&(a.mask&b.mask)===a.mask));
 const A=new Set([...V].filter(w=>!U.some(u=>u.S.has(w))));
 function trimPath(Q){let j=Q.findIndex(v=>A.has(v)),k=Q.findLastIndex(v=>A.has(v));if(j<0){ck(U.some(u=>Q.every(v=>u.S.has(v))),"single open piece");trim++;return}
  ck(Q.slice(j,k+1).length-1<=48*P,"retained path cap");if(j>0){let u=U.find(u=>u.S.has(Q[0]));ck(Q.slice(0,j).every(v=>u.S.has(v))&&u.B.includes(Q[j]),"initial tail");trim++}
  if(k<Q.length-1){let u=U.find(u=>u.S.has(Q.at(-1)));ck(Q.slice(k+1).every(v=>u.S.has(v))&&u.B.includes(Q[k]),"final tail");trim++}
  if(j===0&&k===Q.length-1)retained++;
 }
 for(let a=0;a<n+2;a++)for(let b=a+1;b<n+2;b++)for(let Q of allPaths(a,b,V)){paths++;trimPath(Q)}
 for(let u of U){pieces++;let ref=ST.find(p=>p.some(v=>u.S.has(v)));ck(ref,"actual through occurrence");
  for(let w of u.S){let Q=ST.find(p=>p.includes(w));ck(Q,"through marked site");let i=Q.findIndex(v=>u.S.has(v)),j=Q.findLastIndex(v=>u.S.has(v));ck(Q.slice(i,j+1).every(v=>u.S.has(v))&&u.B.includes(Q[i-1])&&u.B.includes(Q[j+1]),"through private set");ck(j+1-(i-1)<P,"strict price below root max if nontrivial remainder");through++;
    // New private x-spoke with disjoint support; its two paths to actual ports are literal.
    let a=Q.slice(i-1,Q.indexOf(w)+1),b=Q.slice(Q.indexOf(w),j+2);ck(a.at(-1)===w&&b[0]===w,"marked approaches");
    let x=-100,w1=-101,w2=-102;let p=[x,w1,w2,w,...a.slice(0,-1).reverse()],q=[x,w1,w2,w,...b.slice(1)];ck(new Set(p).size===p.length&&new Set(q).size===q.length,"restored original spoke path");restore++;
  }
 }
 hosts++;
}
console.log(JSON.stringify({hosts,pieces,paths,retained,trim,through,restore}));
