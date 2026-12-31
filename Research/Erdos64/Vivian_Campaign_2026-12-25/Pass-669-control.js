// Pass 669 independent actual series-class and arithmetic controls.
const result=(function(){
let seed=0x669feed;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function chk(a,m){if(!a)throw Error(m)}const seq=n=>Array.from({length:n},(_,i)=>i),key=(a,b)=>[Math.min(a,b),Math.max(a,b)].join(",");
function graph(n,E){let A=Array.from({length:n},()=>new Set());for(let [u,v] of E){A[u].add(v);A[v].add(u)}return A}
function es(A){let E=[];for(let i=0;i<A.length;i++)for(let j of A[i])if(i<j)E.push([i,j]);return E}
function reach(A,s,U=null,ban=new Set()){let q=[s],V=new Set(q);for(let i=0;i<q.length;i++)for(let v of A[q[i]])if(!V.has(v)&&(!U||U.has(v))&&!ban.has(key(q[i],v))){V.add(v);q.push(v)}return V}
function paths(A,s,t,U){if(s===t)return [[s]];let out=[],used=new Set([s]),P=[s];function dfs(u){if(u===t){out.push(P.slice());return}for(let v of A[u])if(U.has(v)&&!used.has(v)){used.add(v);P.push(v);dfs(v);P.pop();used.delete(v)}}dfs(s);return out}
function menu(A,S,r){return new Set(paths(A,r[0],r[1],S).map(p=>p.length-1))}
function cut(A,S){return es(A).filter(([u,v])=>S.has(u)!==S.has(v))}
function sub(S,T){return [...S].every(x=>T.has(x))}function same(S,T){return S.size===T.size&&sub(S,T)}

let stat={graphs:0,defectGraphs:0,highGraphs:0,seriesClasses:0,components:0,ordinaryBlocks:0,exceptionBlocks:0,rootSingleton:0,rootBridge:0,bridgeFreeComponents:0,identificationRings:0,offsetMinusOne:0,ringEqualities:0,componentEqualities:0,priceBounds:0,seedCases:0,intervalCases:0,exceptionCases:0,absorptionCases:0,algebraCases:0};
const plus=(A,B)=>new Set([...A].flatMap(x=>[...B].map(y=>x+y))),mn=A=>Math.min(...A),mx=A=>Math.max(...A);
function tarjan(A,U){let d=new Map(),low=new Map(),stack=[],bs=[],time=0;function dfs(x,p){d.set(x,++time);low.set(x,time);for(let y of A[x])if(U.has(y)&&y!==p){if(!d.has(y)){stack.push([x,y]);dfs(y,x);low.set(x,Math.min(low.get(x),low.get(y)));if(low.get(y)>=d.get(x)){let e,E=[],V=new Set();do{e=stack.pop();E.push(e);e.forEach(v=>V.add(v))}while(e[0]!==x||e[1]!==y);bs.push({E,V});}}else if(d.get(y)<d.get(x)){stack.push([x,y]);low.set(x,Math.min(low.get(x),d.get(y)));}}}dfs([...U][0],-1);return bs;}
function inspect(A,root){stat.graphs++;if(A[root].size===2)stat.defectGraphs++;if(A.some(x=>x.size>3))stat.highGraphs++;let E=es(A),U=new Set(seq(A.length)),R=seq(E.length);function get(x){while(R[x]!==x){R[x]=R[R[x]];x=R[x]}return x}
for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++)if(reach(A,root,null,new Set([key(...E[i]),key(...E[j])])).size<A.length)R[get(i)]=get(j);
let g=new Map();for(let i=0;i<E.length;i++){let a=get(i);if(!g.has(a))g.set(a,[]);g.get(a).push(E[i]);}
for(let Q of g.values()){if(Q.length<2)continue;stat.seriesClasses++;let n=0,b=0,exception=0,P=0,sets=[],ban=new Set(Q.map(e=>key(...e))),left=new Set(U),C=[];while(left.size){let D=reach(A,[...left][0],U,ban);for(let v of D)left.delete(v);C.push(D);}chk(C.length===Q.length,"quotient order");stat.components+=C.length;
for(let S of C){let bd=cut(A,S),p=bd.map(e=>e.find(v=>S.has(v)));chk(bd.length===2,"component ports");if(p[0]===p[1]){chk(S.size===1&&S.has(root)&&A[root].size===2,"root singleton");stat.rootSingleton++;continue;}
let bs=tarjan(A,S);chk(bs.every(v=>v.E.length>1),"internal bridge belongs to Q");stat.bridgeFreeComponents++;let path=paths(A,p[0],p[1],S)[0],cs=new Set([0]),k=0,j=0,def=false;
for(let B of bs){let hits=path.filter(v=>B.V.has(v));chk(hits.length>=2,"off-chain block");if(B.E.length===1){b++;j++;cs=plus(cs,new Set([1]));if(B.V.has(root)&&A[root].size===2)stat.rootBridge++;continue;}
let a=hits[0],z=hits[hits.length-1],L=menu(graph(A.length,B.E),B.V,[a,z]),X=new Set([...L].map(v=>v+1));let q=B.V.has(root)&&A[root].size===2&&a!==root&&z!==root;if(q){exception++;def=true;stat.exceptionBlocks++;}else{stat.ordinaryBlocks++;P+=mx(X)}
n++;k++;sets.push(X);cs=plus(cs,L);
for(let x of B.V)if(x!==a&&x!==z)chk(B.E.filter(e=>e.includes(x)).length===A[x].size,"lost nonroot degree");}
chk(k>=1,"nontrivial comp no nonbridge");chk(same(cs,menu(A,S,p)),"component exact block sum");stat.componentEqualities++;if(!S.has(root)||A[root].size!==2)chk(j<=k-1,"ordinary bridge count");else chk(j<=k,"root bridge count");
}
chk(exception<=1,"multiple exceptional blocks");let shift=n-Q.length-b;chk(shift>=-1&&shift<=n-2,"ring shift bound");if(shift===-1)stat.offsetMinusOne++;if(shift>0)stat.identificationRings++;
let expected=new Set([...sets.reduce(plus,new Set([0]))].map(v=>v-shift)),[a,z]=Q[0],B=graph(A.length,E.filter(e=>key(...e)!==key(a,z))),real=new Set(paths(B,a,z,U).map(p=>p.length));chk(same(expected,real),"charged block ring price");stat.ringEqualities++;chk(P<=2*mx(real),"total maxima versus actual cycle");stat.priceBounds++;
}}
function append(E,n,a,b,k,ident){let prev=a;for(let i=0;i<k;i++){let p=i&&ident?prev:n++,q=n++,r=n++,s=n++;if(!(i&&ident))E.push([prev,p]);E.push([p,r],[p,s],[q,r],[q,s],[r,s]);prev=q;}E.push([prev,b]);return n;}
for(let t=0;t<90;t++){let E=[],n=t%4===0?6:4;if(n===6){for(let i=0;i<5;i++)E.push([i,(i+1)%5],[i,5]);}else for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)E.push([i,j]);for(let k=0;k<2+t%3;k++){let j=Math.floor(rnd()*E.length),[a,b]=E.splice(j,1)[0];n=append(E,n,a,b,k===0?2+t%3:1,t%7===0&&k===0);}let root=0;if(t%3===0){let j=Math.floor(rnd()*E.length),[a,b]=E.splice(j,1)[0];root=n++;E.push([a,root],[root,b]);}inspect(graph(n,E),root);}
const gap=A=>{let a=[...A].sort((x,y)=>x-y);return a.reduce((b,x,i)=>i?Math.max(b,x-a[i-1]):b,0)};
function smallPair(A,d){let a=[...A].find(x=>A.has(x+d));return a===undefined?null:[a,a+d]}
function oddPair(A){let a=[...A].sort((x,y)=>x-y);for(let i=1;i<a.length;i++)if((a[i]-a[i-1])%2)return [a[i-1],a[i]];throw Error("no odd gap")}
function makeSeed(A,T){chk(A.length===T+1,"seed q");let reserve=A[A.length-1],ps=A.slice(0,-1).map(x=>smallPair(x,1)||smallPair(x,2));chk(ps.every(Boolean),"small pair");let start=ps.reduce((s,p)=>s+p[0],0),I;if(ps.some(p=>p[1]-p[0]===1)){let w=ps.reduce((s,p)=>s+p[1]-p[0],0);I=[start+mn(reserve),start+mn(reserve)+w]}else{let [a,b]=oddPair(reserve);I=[start+b,start+a+2*T]}chk(I[1]-I[0]>=T,"seed width");return I;}
function gen(T,a,delta=.2){let A=new Set([a,a+1+(T>1&&rnd()<.5?1:0)]),x=mx(A);while(x-2*a<Math.max(2,delta*x)||![...A].some(v=>v%2!==a%2)){x+=1+Math.floor(rnd()*T);A.add(x)}return A;}
function verify(A,I){for(let x=I[0];x<=I[1];x++)chk(A.has(x),"interval missing "+x)}
// Exact verification of selective sumset absorption with arbitrary signed interval proxies and actual join shift.
for(let t=0;t<30;t++){let T=2+t%3,q=T+1,d=.2,m=Math.ceil(2*(1+d)*q/d)+4,goods=seq(m).map(()=>gen(T,2+Math.floor(rnd()*4))).sort((a,b)=>mx(a)-mx(b)),bad=seq(1+t%2).map(i=>{let a=400+20*t+50*i;return new Set([a,a+1,3*a,3*a+1,3*a+2])}),all=[...goods,...bad],I=makeSeed(goods.slice(0,q),T),rem=[...goods.slice(q),...bad],cost=goods.slice(0,q).reduce((s,x)=>s+mx(x),0),Pabs=cost;stat.seedCases++;
while(true){let i=rem.findIndex(X=>gap(X)<=I[1]-I[0]+1);if(i<0)break;let X=rem.splice(i,1)[0];I=[I[0]+mn(X),I[1]+mx(X)];Pabs+=mx(X);}
chk(I[1]-2*I[0]>=d*Pabs/2-1e-8,"bank surplus");chk(I[1]-I[0]>=Pabs/4,"bank width");for(let X of rem){chk(mx(X)>=Pabs/4,"large leftover maximum");let x=mx(X);I=[I[0]+x-2,I[1]+x];}
let e=t%3===0?new Set([15,16,30]):null;if(e){stat.exceptionCases++;I=[I[0]+mn(e),I[1]+mn(e)];all.push(e)}let z=t%2===0?-1:Math.floor(m/3);I=[I[0]-z,I[1]-z];let S=new Set([...all.reduce(plus,new Set([0]))].map(v=>v-z));verify(S,I);stat.intervalCases++;
chk(I[0]>=4,"physical min after shift");stat.absorptionCases++;}
for(let m=8;m<=20000;m+=7){let P=20*m,B=Math.ceil(2*P/m);let beta=.03,S=2**(beta*Math.sqrt(Math.log2(m/8)));chk(S*S<=Math.max(2,m),"subpower");let p=m/8;chk(2**(beta*Math.sqrt(Math.log2(p)))>=S-1e-10,"leftover scale");chk(4*P/m<=4*P/(S*S)+1e-9,"number error absorption");let N=m*m*4,pe=Math.min(N-1,m*10),R=1+Math.ceil(Math.log2(1+pe/Math.max(1,m/8)));chk(R<=2+Math.ceil(Math.log2(1+N)),"exception logarithmic loss");stat.algebraCases++;}
return stat;
})();
console.log(JSON.stringify(result,null,2));
