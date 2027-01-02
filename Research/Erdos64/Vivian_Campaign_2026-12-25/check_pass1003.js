// Pass 1003: integer/rational controls and actual private-slot path fixtures.
function ck(x,m){if(!x)throw Error(m)}
let cycleArithmetic=0,routeArithmetic=0,evenCover=0,menuChecks=0,fixtures=0;
const pow=n=>n>=4&&(n&(n-1))===0;
// gamma=1/4, eta=gamma/4=1/16, C_eta integer. L0=12*C1*H+1
for(let C1 of [1,2,4])for(let Ceta of [1,2,5])for(let m=3;m<=24;m++)for(let H=0;H<=8;H++) {
 let L0=12*C1*H+1;
 for(let P=m;P<=180;P++)for(let d=m;d<=P;d+=3){
  if(4*d>P+16*Ceta*m || P>=2*d+3*L0)continue;
  ck(P<= (16*Ceta+2)*m+72*C1*H,'cycle max cap');cycleArithmetic++;
 }
}
for(let P=100;P<=400;P+=2)for(let H=0;H<12;H++)for(let d=1;d<=P;d+=3)for(let l of [0,20,40,60]){
 let T=12*H+1;
 if(P>=2*d+l+3*T)continue;
 ck(2*d>P-l-3*T,'route minimum bill');routeArithmetic++;
}
// Verify the two edge-deletion coverage on all small actual s-t paths.
function paths(n,edges,s,t){
 let out=[],vis=new Set([s]);function f(v,pp){if(v===t){out.push(pp);return}for(let i=0;i<edges.length;i++){let [a,b]=edges[i],w=a===v?b:b===v?a:-1;if(w>=0&&!vis.has(w)){vis.add(w);f(w,pp.concat(i));vis.delete(w)}}}f(s,[]);return out;
}
for(let n=4;n<=5;n++){let es=[];for(let x=0;x<n;x++)for(let y=x+1;y<n;y++)es.push([x,y]);for(let k=0;k<(1<<es.length);k+=n===5?17:1){
 let ed=es.filter((_,i)=>(k>>i)&1),P=paths(n,ed,0,n-1);
 for(let a of P)for(let r1 of P)for(let r2 of P){
  if(r1.some(e=>r2.includes(e)))continue;
  let q1=P.find(q=>q.every(e=>!a.includes(e)||r1.includes(e))),q2=P.find(q=>q.every(e=>!a.includes(e)||r2.includes(e)));
  ck(q1&&q2,'surviving routes');let diff=q=>new Set([...a.filter(e=>!q.includes(e)),...q.filter(e=>!a.includes(e))]);
  let d1=diff(q1),d2=diff(q2);ck(a.every(e=>d1.has(e)||d2.has(e)),'two cuts cover');
  for(let d of [d1,d2]){let deg=Array(n).fill(0);for(let i of d){let [x,y]=ed[i];deg[x]++;deg[y]++}ck(deg.every(x=>x%2===0),'even difference')}
  evenCover++;
 }
}}
// Actual graph fixtures: cycle of four skeleton slots; selected slot
// has two leads to a genuine child whose open interior is omitted.
// Other slots use private serial pairs of routes; choose a bank, lift it
// and check a true exterior on the selected child ports.
for(let W=1;W<=4;W++)for(let mode=0;mode<3;mode++)for(let variant=0;variant<16;variant++){
 let adj=[],v=()=>{adj.push([]);return adj.length-1},E=(x,y)=>{ck(x!==y&&!adj[x].includes(y),'simple fixture');adj[x].push(y);adj[y].push(x)};
 function path(x,y,n){let a=x;for(let i=1;i<n;i++){let b=v();E(a,b);a=b}E(a,y)}
 let s=v(),t=v(),q=v(),r=v(),x=v(),y=v();E(s,x);E(t,y);
 // cycle g=s-t is omitted (selected child x-y); exterior t-q-r-s
 let a=t,lower=2;
 let k=mode===0?W:mode===1?W+2:W+1;
 for(let i=0;i<k;i++){let b=i===k-1?q:v(),d=2+((variant+i)%3);path(a,b,d);path(a,b,d+1);lower+=d;a=b}
 let d1=1+variant%3,d2=1+(variant>>2)%3;
 path(q,r,d1);path(r,s,d2);lower+=d1+d2;
 let seen=new Set([x]),lengths=new Set();function dfs(a,n){if(a===y){lengths.add(n);return}for(let b of adj[a])if(!seen.has(b)){seen.add(b);dfs(b,n+1);seen.delete(b)}}dfs(x,0);
 for(let j=0;j<=W;j++){ck(lengths.has(lower+j),'real external width');menuChecks++}fixtures++;
}
console.log(JSON.stringify({cycleArithmetic,routeArithmetic,evenCover,menuChecks,fixtures}));