const assert=x=>{if(!x)throw Error("failed")};const powers=[1,2,4,8],isPow=x=>x>=4&&(x&(x-1))===0;
let tiePaths=0,tieCases=0,turns=0,mateTests=0,bills=0;
const key=(a,b)=>[a,b].sort().join(",");
function checkTie(rec){
 // Rec = four powered ears with one tied tip. Sorting includes formal inversion tie break.
 const X=rec.slice().sort((a,b)=>a.x-b.x||b.y-a.y),Y=rec.slice().sort((a,b)=>a.y-b.y||b.x-a.x);
 assert(X.map(r=>Y.indexOf(r)+1).join("")==="3412");
 let a=X[2].x-X[1].x,b=Y[2].y-Y[1].y;
 assert((a===0)!==(b===0));let xs=[...new Set(X.map(r=>r.x))],ys=[...new Set(Y.map(r=>r.y))];
 const xn=x=>"x"+x,yn=y=>"y"+y;
 let next=0,edges=new Map(),add=(u,v,p)=>{assert(u!==v);edges.set(key(u,v),p);};
 for(let i=1;i<xs.length;i++)add(xn(xs[i-1]),xn(xs[i]),xs[i]-xs[i-1]);
 for(let i=1;i<ys.length;i++)add(yn(ys[i-1]),yn(ys[i]),ys[i]-ys[i-1]);
 add(xn(xs.at(-1)),yn(ys.at(-1)),1000);
 // Expanded physical ears have private interiors. Encode a weighted rail interval as its actual length.
 const routes=new Map();for(let r of rec){let t=[xn(r.x)];for(let k=1;k<r.p;k++)t.push("e"+(next++));t.push(yn(r.y));for(let k=1;k<t.length;k++)add(t[k-1],t[k],1);routes.set(r,t);}
 let path=[xn(X[0].x)],len=0;
 function step(t){for(let v of t.slice(1)){assert(edges.has(key(path.at(-1),v)));len+=edges.get(key(path.at(-1),v));path.push(v);}}
 function ear(r,reverse=false){let t=routes.get(r).slice();if(reverse)t.reverse();assert(t[0]===path.at(-1));step(t);}
 function rail(axis,from,to){let arr=(axis==="x"?xs:ys).filter(v=>v>=Math.min(from,to)&&v<=Math.max(from,to));if(from>to)arr.reverse();let t=arr.map(axis==="x"?xn:yn);assert(t[0]===path.at(-1));step(t);}
 ear(X[0]);rail("y",Y[2].y,Y[1].y);ear(X[3],true);
 step([xn(X[3].x),yn(Y[3].y)]);ear(X[1],true);rail("x",X[1].x,X[2].x);ear(X[2]);
 assert(path.at(-1)===yn(Y[0].y));assert(new Set(path).size===path.length);
 let orig=xs.at(-1)-xs[0]+ys.at(-1)-ys[0]+1000;
 assert(len-orig===2*(a+b));tiePaths++;
}
for(let p of powers)for(let q of powers)for(let r of powers)for(let s of powers){
 // U1 and D2 at same x; D1 strictly right, U2 strictly left.
 for(let u=1;u<r+s;u++)for(let d=1;d<p+q;d++){
  const R=[{x:0,y:p,p},{x:d,y:d-q,p:q},{x:-u,y:-u+r,p:r},{x:0,y:-s,p:s}];
  const inv=(a,b)=>(a.x-b.x)*(a.y-b.y)<0;
  if(!inv(R[1],R[2])||inv(R[0],R[2])||inv(R[1],R[3]))continue;
  if(R.some((a,i)=>R.slice(i+1).some(b=>isPow(a.p+b.p+Math.abs(a.x-b.x)+Math.abs(a.y-b.y)))))continue;
  // Equal powered prices at the exact same two tips cannot be distinct direct chords.
  if(new Set(R.map(a=>a.x+","+a.y+","+a.p)).size!==4)continue;
  tieCases++;checkTie(R);
  // Swapping x and y reverses inversion orientation and realizes target-tie counterpart.
  checkTie(R.map(a=>({x:a.y,y:a.x,p:a.p})));
 }
}
for(const swap of [false,true]){
 const E=[[0,2,1],[1,0,2],[2,1,2]].map(([x,y,p])=>swap?[y,x,p]:[x,y,p]);
 let g=Array.from({length:6},()=>[]),add=(a,b,p)=>{g[a].push([b,p]);g[b].push([a,p]);};
 add(0,1,1);add(1,2,1);add(3,4,1);add(4,5,1);for(let [x,y,p] of E)add(x,y+3,p);
 for(let [s,t] of [[0,3],[2,5]]){let S=new Set();function dfs(v,seen,l){if(v===t){S.add(l);return;}for(let [w,p] of g[v])if(!(seen>>w&1))dfs(w,seen|1<<w,l+p);}dfs(s,1<<s,0);for(let p of [3,5,7])assert(S.has(p));turns+=S.size;}
 for(let p of [3,5,7]){assert([3,5,7].some(q=>isPow(p+q-4)));mateTests++;}
}
for(let A=1;A<=10;A++)for(let C=1;C<=100;C++){
 let M=Math.max(7,Math.ceil(1000*A*(C+1))),K=1000*(C+1)*(M+1);
 for(let h=0;h<=16;h++){let m=K*(1+h),e=7*h+4*M+2*A*m/M;assert(m-e>m/2&&C*(1+h+e)<m-e);bills++;}
}
let packingLists=0,packingSurvivors=0,sharedBoundaryLists=0;
for(let pat=0;pat<64;pat++)for(let offsets=0;offsets<81;offsets++){
  let a=pat,b=offsets,x=0,y=0,B=[],shared=false;
  for(let j=0;j<3;j++){
    let t=a%4;a=Math.floor(a/4);
    let p=t===3?[3,5,7]:[1<<t],d=t===3?2:0;
    B.push({x,y,u:x+d,v:y+d,p});
    if(j<2){let dx=b%3;b=Math.floor(b/3);let dy=b%3;b=Math.floor(b/3);if(dx===0||dy===0)shared=true;x+=d+dx;y+=d+dy;}
  }
  packingLists++;let safe=true;
  for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){
    let a=B[i],b=B[j];for(let r of a.p)for(let l of b.p){
      let d=b.x+b.y-a.u-a.v+r+l;
      if(d===2||isPow(d))safe=false;
    }
  }
  if(!safe)continue;packingSurvivors++;if(shared)sharedBoundaryLists++;
  let L=[],R=[];for(let a of B)for(let p of a.p){L.push(a.u+a.v-p);R.push(a.x+a.y+p);}
  assert(new Set(L).size===L.length&&new Set(R).size===R.length);assert(R.every(x=>!L.includes(x-16)));
  let n=B.at(-1).u+B.at(-1).v+2;assert(2*L.length<=n+28);
}
console.log(JSON.stringify({tieCases,tiePaths,turns,mateTests,bills,packingLists,packingSurvivors,sharedBoundaryLists}));