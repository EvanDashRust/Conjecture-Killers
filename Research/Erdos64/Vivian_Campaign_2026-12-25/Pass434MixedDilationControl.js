// Pass 434: independent physical dilation and boundary-charge controls.
// Random cubic bag expansions need not be dyadic-free; topology only.
let seed=4342026;const assert=(b,m)=>{if(!b)throw Error(m)};
function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
const key=(a,b)=>a<b?a+','+b:b+','+a;
function make(type,independent){let E,adj;for(let it=0;it<60000;it++){let stubs=shuffle(type.flatMap((v,i)=>Array(v==="E"?4:3).fill(i))),used=new Set();E=[];let good=true;for(let k=0;k<stubs.length;k+=2){let [a,b]=[stubs[k],stubs[k+1]];if(a===b||used.has(key(a,b))||(independent&&type[a]!=="T"&&type[b]!=="T")){good=false;break}used.add(key(a,b));E.push([a,b])}if(good)break;E=null}assert(E,'configuration');adj=type.map(()=>[]);E.forEach(([a,b],i)=>{adj[a].push([b,i]);adj[b].push([a,i])});
let n=0,bag=type.map(v=>Array.from({length:v==="T"?3:v==="E"?2:1},()=>n++)),physical=new Set(),ports=type.map(()=>new Map());type.forEach((v,i)=>{let B=bag[i];if(v==="T")for(let j=0;j<3;j++)physical.add(key(B[j],B[(j+1)%3]));if(v==="E")physical.add(key(...B));let order=shuffle(adj[i].map(x=>x[1]));for(let j=0;j<order.length;j++)ports[i].set(order[j],B[v==="T"?j:v==="E"?Math.floor(j/2):0])});E.forEach(([a,b],i)=>physical.add(key(ports[a].get(i),ports[b].get(i))));
return {type,E,adj,bag,ports,physical}}
function cycles(G,fn){let n=G.type.length;for(let s=0;s<n;s++){let V=[s],I=[],vis=new Set(V);function go(x){for(let [y,i] of G.adj[x]){if(y===s&&V.length>=3&&V[1]<V.at(-1))fn([...V],[...I,i]);else if(y>s&&!vis.has(y)){vis.add(y);V.push(y);I.push(i);go(y);I.pop();V.pop();vis.delete(y)}}}go(s)}}
const def=(G,v,e,f)=>G.type[v]==="T"?0:G.ports[v].get(e)===G.ports[v].get(f)?1:0;
function charge(G){let B=[];G.E.forEach(([a,b],i)=>{if((G.type[a]==="T")!==(G.type[b]==="T"))B.push({e:i,t:G.type[a]==="T"?a:b,u:G.type[a]==="T"?b:a})});
let n=B.length,N=2*n,w=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?0:Infinity)),constraints=[];
const arc=(a,b,c)=>{w[a][b]=Math.min(w[a][b],c)};for(let i=0;i<n;i++)arc(2*i,2*i+1,0);
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let a=B[i],b=B[j];let d=-Infinity,vis=new Set([a.u]);function go(x,p,c){if(x===b.u){d=Math.max(d,c+def(G,x,p,b.e));return}for(let [v,e] of G.adj[x])if(G.type[v]!=="T"&&!vis.has(v)){vis.add(v);go(v,e,c+def(G,x,p,e));vis.delete(v)}}go(a.u,a.e,0);if(d>-Infinity){arc(2*j,2*i+1,-d);arc(2*i,2*j+1,-d);constraints.push([i,j,d,1])}
let ds=new Map([[a.t,0]]),q=[a.t];for(let k=0;k<q.length;k++)for(let [v] of G.adj[q[k]])if(G.type[v]==="T"&&!ds.has(v)){q.push(v);ds.set(v,ds.get(q[k])+1)}if(ds.has(b.t)){let l=1+ds.get(b.t);arc(2*j+1,2*i,l);arc(2*i+1,2*j,l);constraints.push([i,j,l,-1])}}
for(let k=0;k<N;k++)for(let i=0;i<N;i++)for(let j=0;j<N;j++)w[i][j]=Math.min(w[i][j],w[i][k]+w[k][j]);
if(w.some((a,i)=>a[i]<0))return false;
let y=Array.from({length:N},(_,j)=>Math.min(0,...w.map(a=>a[j]))),x=B.map((_,i)=>(y[2*i]-y[2*i+1])/2);assert(x.every(a=>a>=0),'nonnegative charge');for(let [i,j,v,s] of constraints)assert(s*(x[i]+x[j]-v)>=0,'signed feasibility');return true}
let fixtures=0,cyc=0,lifts=0,charged=0,chargeCycles=0,eligible=0,odd=0;
for(let iter=0;iter<100;iter++){let ind=iter<25,type=ind?["T","T","T","T","T","T","T","T","E","E"]:["T","T","T","T","E","E","U","U"];let G=make(type,ind),ok=charge(G);if(ok)charged++;fixtures++;
cycles(G,(V,I)=>{let k=V.length,t=V.filter(v=>G.type[v]==="T").length,b=V.reduce((x,v,i)=>x+def(G,v,I[(i+k-1)%k],I[i]),0),lengths=new Set();cyc++;
if(t>0&&t<k&&ok){assert(b<=t,'charge certificate mixed cycle');chargeCycles++}
if(b<=t&&((k&(k-1))===0))eligible++;
function go(j,W){if(j===k){assert(new Set(W).size===W.length,'physical lift repeats vertex');for(let i=0;i<W.length;i++)assert(G.physical.has(key(W[i],W[(i+1)%W.length])),'physical missing edge');lengths.add(W.length);lifts++;return}
let v=V[j],a=G.ports[v].get(I[(j+k-1)%k]),z=G.ports[v].get(I[j]);if(G.type[v]==="T"){assert(a!==z,'triangle port');go(j+1,[...W,a,z]);let c=G.bag[v].find(w=>w!==a&&w!==z);go(j+1,[...W,a,c,z])}else go(j+1,a===z?[...W,a]:[...W,a,z])}go(0,[]);
assert(lengths.size===t+1&&Math.min(...lengths)===2*k-b&&Math.max(...lengths)===2*k-b+t,'wrong interval');if(b<=t)assert(lengths.has(2*k),'missing doubled length');
})}
for(let r=5;r<2000;r+=2){let p=(r+1)/2,m=(r-1)/2;if((p&(p-1))===0)m--;let size=r-m;assert((size&(size-1))!==0,'odd ring still dyadic');assert(r-2*m===1||r-2*m===3,'matching');odd++}
let result={fixtures,cyc,lifts,charged,chargeCycles,eligible,odd,scope:"synthetic real bag expansion and exact physical lifting, not a dyadic-free census"};if(typeof text==="function")text(result);else console.log(JSON.stringify(result));