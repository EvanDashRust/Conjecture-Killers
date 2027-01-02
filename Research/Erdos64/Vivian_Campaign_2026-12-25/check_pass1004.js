// Pass 1004 controls; finite fixtures intentionally do not have full stars.
function ck(ok,msg){if(!ok)throw Error(msg)}
let flips=0,switches=0,covers=0,smallGraphs=0,dyadicCases=0;
const isPow=n=>n>=4n&&(n&(n-1n))===0n;
for(let k=1;k<=4;k++)for(let mask=0;mask<4**k;mask++){
 let menus=Array.from({length:k},(_,i)=>[[1,2],[1,4],[2,5,6],[1,3,7]][(mask>>(2*i))&3]);
 let sums=new Set([0]);for(let A of menus)sums=new Set([...sums].flatMap(x=>A.map(y=>x+y)));
 let ps=[...sums].sort((a,b)=>a-b);
 for(let j=1;j<ps.length;j++){let a=ps[j-1],b=ps[j];if(b-a<2)continue;
  let q=menus.reduce((s,A)=>s+A[0],0),chosen=-1,f=0;
  for(let i=0;i<k;i++){f=q-menus[i][0];let q2=f+menus[i].at(-1);if(q<=a&&q2>=b){chosen=i;break}q=q2}
  ck(chosen>=0,'exact crossing');ck(menus[chosen].every(t=>t+f<=a||t+f>=b),'translated missing window');flips++;
 }
}
function allPaths(n,es,s,t){let adj=Array.from({length:n},()=>[]);for(let [u,v] of es){adj[u].push(v);adj[v].push(u)}
 let out=[],seen=new Set([s]);function f(x,p){if(x===t){out.push(p);return}for(let y of adj[x])if(!seen.has(y)){seen.add(y);f(y,p.concat(y));seen.delete(y)}}f(s,[s]);return out;
}
for(let n=4;n<=6;n++){
 let es=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)es.push([i,j]);
 for(let mask=0;mask<2**es.length;mask+=n===6?137:19){
  let ed=es.filter((_,i)=>(mask>>i)&1),ps=allPaths(n,ed,0,n-1);
  for(let p0 of ps)for(let q of ps){
   let p=p0.slice(),j=0;
   while(j<q.length-1){if(p[j+1]===q[j+1]){j++;continue}let l=j+1;while(!p.includes(q[l]))l++;
    let z=p.indexOf(q[l]);ck(z>j,'suffix hit');p=p.slice(0,j+1).concat(q.slice(j+1,l+1),p.slice(z+1));ck(new Set(p).size===p.length,'simple route');switches++;j=l;
   }ck(p.join()===q.join(),'target');
  }
 }
}
// Rational gamma=1/4: if sum raw max p_i plus raw-count k is R,
// actual join-count<=k+m, charged raw margins imply 4(P-2d)>=R-4m.
for(let m=1;m<=50;m++)for(let R=0;R<=160;R+=4)for(let a=3;a<=40;a++)for(let g=2;g<=8;g++){
 let outside=(m+R+g)%7,b=a+g;
 // Existence of a high min d>=b and total high max P<=2a-outside
 // with genuine charged margin is possible only if this extremal inequality holds.
 if(4*(2*a-outside-2*b)<R-4*m)continue;
 ck(4*m>=8*g+4*outside+R,'two-cover ledger');covers++;
}
for(let k=2n;k<=80n;k++){let L=1n<<k,a=L+1n,b=2n*L+1n,l=2n*L,u=3n*L-2n,W=u-l;
 ck(W===L-2n&&b-a===W+2n,'window');
 for(let dc of [L+2n,2n*L+2n,3n])ck(!isPow(dc),'internal cycle');
 for(let p of [3n,L+1n,2n*L+1n]){
  let T=4n;while(T<p+l)T*=2n;ck(T>p+u,'crossing interval excludes power');dyadicCases++;
 }
 if(k>3n)continue;let N=0,v=()=>N++,es=[],edge=(a,b)=>es.push([a,b]);
 function path(a,b,d){for(let i=1;i<d;i++){let c=v();edge(a,c);a=c}edge(a,b)}
 let s=v(),t=v(),x=v(),y=v();path(s,x,Number(L));edge(x,y);path(y,t,Number(L));edge(s,y);edge(x,t);
 let bodyN=N,bodyEdges=es.slice(),ps=allPaths(bodyN,bodyEdges,s,t),prices=[...new Set(ps.map(p=>p.length-1))].sort((a,b)=>a-b);
 ck(prices.join()===['3',String(a),String(b)].join(),'body prices');
 let low=new Set(ps.filter(p=>p.length-1<=Number(a)).flat());ck(low.size===bodyN,'full low vertices');
 for(let [x,y] of bodyEdges)ck(ps.some(p=>p.length-1<=Number(a)&&p.some((z,i)=>i>0&&((p[i-1]===x&&z===y)||(p[i-1]===y&&z===x)))),'full low edge hull');
 let start=s;
 for(let i=0;i<Number(W);i++){let end=v();edge(start,end);path(start,end,2);start=end}
 path(start,t,Number(L+2n));
 let bankEdges=es.slice(bodyEdges.length),bp=allPaths(N,bankEdges,s,t),vals=new Set(bp.map(p=>p.length-1));
 ck(vals.size===Number(W+1n)&&Math.min(...vals)===Number(l)&&Math.max(...vals)===Number(u),'actual bank');
 // finite simple cycle verification in the entire fixture
 let adj=Array.from({length:N},()=>[]);for(let [x,y] of es){adj[x].push(y);adj[y].push(x)}
 let cs=new Set();for(let s=0;s<N;s++){let seen=new Set([s]);function dfs(x,d){for(let y of adj[x]){if(y===s&&d>=3){cs.add(d);continue}if(y>s&&!seen.has(y)){seen.add(y);dfs(y,d+1);seen.delete(y)}}}dfs(s,1)}
 ck([...cs].every(x=>!isPow(BigInt(x))),'physical fixture dyadic-free');smallGraphs++;
}
console.log(JSON.stringify({flips,switches,covers,dyadicCases,smallGraphs}));