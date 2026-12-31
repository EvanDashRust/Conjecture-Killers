// Pass 645 boundary peeling controls on abstract attachment systems.
const ck=(x,m)=>{if(!x)throw Error(m)};
let seed=645;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let success=0,stopped=0,subsets=0,fanControls=0;
for(let it=0;it<40000;it++){
 const n=1+rnd(9),h=1+rnd(5),edges=[],arms=[];
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!rnd(4))edges.push([a,b]);
 for(let i=0;i<rnd(25);i++){
  let v=rnd(n),p=1+rnd(2),a=rnd(h),b=rnd(h),labels=[a];if(a!==b&&rnd(2))labels.push(b);
  arms.push({v,p,labels});
 }
 let V=new Set(Array.from({length:n},(_,i)=>i)),T=new Set(Array.from({length:h},(_,i)=>i)),A=new Set(arms.map((_,i)=>i)),F=new Set,order=[];
 let fail=false;
 while(V.size||T.size){
  let v=[...V].find(v=>edges.filter(([a,b])=>V.has(a)&&V.has(b)&&(a===v||b===v)).length+[...A].filter(i=>arms[i].v===v).reduce((s,i)=>s+arms[i].p,0)<=2);
  if(v!==undefined){order.push(v);V.delete(v);for(let i of [...A])if(arms[i].v===v)A.delete(i);continue;}
  let t=[...T].find(t=>[...A].filter(i=>arms[i].labels.includes(t)).length<=2);
  if(t!==undefined){T.delete(t);for(let i of [...A])if(arms[i].labels.includes(t)){F.add(i);A.delete(i);}continue;}
  fail=true;break;
 }
 if(fail){stopped++;continue;}
 success++;ck(F.size<=2*h,"T peel budget");
 const w=Array(n).fill(0);for(let i=0;i<arms.length;i++)if(!F.has(i))w[arms[i].v]+=arms[i].p;
 const before=v=>order.indexOf(v),out=Array(n).fill(0);
 for(let [a,b] of edges)out[before(a)<before(b)?a:b]++;
 for(let v=0;v<n;v++)ck(out[v]+w[v]<=2,"orientation capacity");
 if(n<=7)for(let mask=1;mask<2**n;mask++){
  let s=0,j=0;for(let v=0;v<n;v++)if(mask&(1<<v)){s++;j+=w[v];}
  j+=edges.filter(([a,b])=>(mask&(1<<a))&&(mask&(1<<b))).length;
  ck(j<=2*s,"subset ledger");subsets++;
 }
 let S=Array.from({length:n},(_,i)=>i).filter(v=>w[v]>0),H=new Set(S),s=S.length,u=n-s,deg=Array(n).fill(0),cross=0;
 for(let [a,b] of edges){if(H.has(a)&&H.has(b)){deg[a]++;deg[b]++;}else if(H.has(a)||H.has(b))cross++;}
 let seen=new Set,c=0,two=0,L0=0,L1=0;
 for(let v of S){if(w[v]===2)two++;if(deg[v]===0)L0++;if(deg[v]===1)L1++;if(seen.has(v))continue;
   c++;let st=[v],vs=0,ds=0,tw=0;seen.add(v);
   while(st.length){let x=st.pop();vs++;ds+=deg[x];if(w[x]===2)tw++;
   for(let[a,b]of edges){let y=a===x?b:b===x?a:-1;if(H.has(y)&&!seen.has(y)){seen.add(y);st.push(y);}}}
   ck(ds===2*(vs-1)&&tw<=1,"served forest and one double");
 }
 ck(cross<=c-two+2*u,"external edge ledger");
 let low=0;for(let v of S)low+=Math.max(0,3-w[v]-edges.filter(([a,b])=>a===v||b===v).length);
 ck(c<=2*u+low&&L1+2*L0<=c+2*u+low,"leaf and component budget");
 fanControls++;
}
console.log(JSON.stringify({success,stopped,subsets,fanControls}));
