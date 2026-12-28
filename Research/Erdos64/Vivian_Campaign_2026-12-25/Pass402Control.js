// Pass402 independent geometry, difference and selection checks.
function run(){
let seed=40201;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
const rng=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i);
function paths(n,E,s,t){let A=Array.from({length:n},()=>[]);E.forEach(([u,v,w],i)=>{A[u].push([v,w,i]);A[v].push([u,w,i])});let P=[];
function dfs(v,mask,vs,price){if(v===t){P.push({vs,price});return}for(let [u,w] of A[v])if(!(mask>>u&1))dfs(u,mask|1<<u,vs.concat(u),price+w)}
dfs(s,1<<s,[s],0);return P}
let crossing=0,triples=0,stitched=0,groupRows=0,gen=0,nestedLong=0,swaps=0,detours=0,cover=0;
for(let i=0;i<6000;i++){
let [x,y,z,u,v]=rng(1,5).map(()=>1+rand(100));let P=paths(4,[[0,1,x],[1,2,y],[2,3,z],[0,2,u],[1,3,v]],0,3);let p=P.map(t=>t.price).sort((a,b)=>a-b),q=[x+y+z,u+z,x+v,u+y+v].sort((a,b)=>a-b);ok(p.join()==q.join()&&x+y+z+u+y+v-u-z-x-v===2*y,"crossing");crossing++;
let [X,Y,U,V,r,s,t]=rng(1,7).map(()=>1+rand(100));if(i%2===0)s=1;
let E=[[0,1,X],[1,2,Y],[3,4,U],[4,5,V],[0,3,r],[1,4,s],[2,5,t]],R=paths(6,E,0,5);
let a=r+U+V,b=X+s+V,c=X+Y+t,d=r+U+s+Y+t;ok(R.map(p=>p.price).sort((a,b)=>a-b).join()==[a,b,c,d].sort((a,b)=>a-b).join()&&(b-a)+(d-c)===2*s,"triple");triples++;
}
function verify(P,E){ok(new Set(P).size===P.length,"vertex repeat");for(let j=1;j<P.length;j++)ok(E.has([P[j-1],P[j]].sort().join(",")),"real edge")}
const local=[[0,3,4,5],[0,1,4,5],[0,1,2,5],[0,3,4,1,2,5]];
for(let i=0;i<2000;i++){
let g=1+2*rand(12),r=3*g,A=x=>x,B=x=>r+x,E=new Set;
function edge(a,b){E.add([a,b].sort().join(","))}
for(let j=0;j<r;j++){edge(A(j),B(j));if(j+1<r){edge(A(j),A(j+1));edge(B(j),B(j+1))}}
let P=[];
for(let j=0;j<g;j++){let t=local[rand(4)],flip=j%2;
let v=t.map(x=>{let rail=x>=3?1:0,pos=x%3;return ((rail^flip)?B:A)(3*j+pos)});P.push(...v)}
verify(P,E);ok(P[0]===A(0)&&P.at(-1)===B(r-1),"fixed endpoints");stitched++;
// Same snake in nested order; artificial bypass connects its exact ends.
let n=2+rand(40),parity=rand(2),count=parity?1+2*rand(6):2+2*rand(6),s=3*count;
let H=new Set;for(let j=0;j<s;j++){H.add([j,s+j].sort().join(","));if(j+1<s){H.add([j,j+1].sort().join(","));H.add([s+j,s+j+1].sort().join(","))}}
let Q=[];for(let j=0;j<count;j++)Q.push(...local[rand(4)].map(x=>((x>=3?1:0)^(j%2))*s+3*j+x%3));verify(Q,H);ok(Q.at(-1)===(count%2?s:0)+s-1,"nested parity");nestedLong++;
}
function compress(rows){let S=new Map([[0,[]]]),I=[];for(let j=0;j<rows.length;j++){let a=rows[j],has=false;for(let x of S.keys())if(S.has(x+a)){has=true;break}if(has)continue;
let entries=[...S];for(let [v,t] of entries)S.set(v+a,t.concat(j));I.push(j)}
let j=rng(0,rows.length-1).find(x=>!I.includes(x));ok(j!==undefined,"unused");
for(let [x,U] of S)if(S.has(x+rows[j])){let V=S.get(x+rows[j]),u=new Set(U),v=new Set(V);let q=0,chosen=new Set;for(let i of v)if(!u.has(i)){q+=rows[i];chosen.add(i)}for(let i of u)if(!v.has(i)){q-=rows[i];chosen.add(i)}
ok(q===rows[j]&&!chosen.has(j)&&q+(2-rows[j])===2,"two-role compression");return}throw Error("representation")}
for(let i=0;i<3000;i++){let P=5+rand(5000),q=4*Math.ceil(Math.log2(P+2)),A=rng(1,q).map(()=>rand(2*P+1)-P);compress(A);gen++}
for(let i=0;i<3000;i++){
let n=5+rand(15),A=x=>x,B=x=>n+x,E=new Set;
const add=(x,y)=>E.add([x,y].sort().join(","));for(let j=0;j<n;j++){add(A(j),B(j));if(j<n-1){add(A(j),A(j+1));add(B(j),B(j+1))}}
let lo=rand(n-3),hi=lo+2+rand(n-lo-2),q=lo+1+rand(hi-lo-1);add(A(lo),B(hi));
let p1=rng(0,lo).concat(rng(B(hi),B(n-1))),p2=rng(B(0),B(q)).concat(rng(q,n-1));verify(p1,E);verify(p2,E);ok(!p1.some(x=>p2.includes(x)),"swap tracks");swaps++;
// Same-rail bypass and actual B detour.
let x=0,y=n-1;add(A(x),A(y));let j=1,k=n-2;if(j===k)continue;
let a=[A(0),A(n-1)],b=rng(B(0),B(j)).concat(rng(A(j),A(k)),rng(B(k),B(n-1)));verify(a,E);verify(b,E);ok(!a.some(v=>b.includes(v)),"vacated rail");detours++;
}
for(let i=0;i<5000;i++){
let r=30+rand(300),D=2+rand(20),step=2*Math.ceil(D)+5,intervals=[];
for(let j=2;j<r;j+=step){let a=j-1-rand(D),b=j+1+rand(D);if(b-a>D){a=j-1;b=j+1}intervals.push([a,b])}
for(let j=1;j<intervals.length;j++)ok(intervals[j-1][1]+2<intervals[j][0],"separated spans");cover++;
}
for(let i=0;i<2000;i++){let n=1+rand(60),p=[];let x=0,y=2;for(let j=0;j<n;j++){x+=1+rand(4);y=Math.max(y+1+rand(5),x+1);p.push([x,y])}
let groups=[];for(let j=0;j<n;){let k=j+1;while(k<n&&p[k][0]<p[j][1])k++;groups.push(p.slice(j,k));j=k}
let w=[0,0];groups.forEach((g,j)=>w[j%2]+=g.length);let parity=w[0]>=w[1]?0:1,chosen=groups.filter((_,j)=>j%2===parity);for(let j=1;j<chosen.length;j++)ok(chosen[j-1].at(-1)[1]<chosen[j][0][0],"disjoint increasing hulls");
let rr=chosen.filter(g=>g.length>=3).reduce((s,g)=>s+g.length,0),tiles=chosen.filter(g=>g.length>=3).reduce((s,g)=>{let q=Math.floor(g.length/3);if(q%2===0)q--;return s+q},0);
ok(tiles>=rr/8&&w[parity]>=n/2,"odd groups");groupRows++;
}
return {crossing,triples,stitched,groupRows,gen,nestedLong,swaps,detours,cover,note:"Synthetic true-route identities, disjoint layouts and interval-cover tests; no new Lean proof or unrestricted ceiling."}
}
const result=run();if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));