// Pass 668: independent ring and arithmetic controls.
const result=(function(){
let seed=0x668feed;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function chk(a,m){if(!a)throw Error(m)}const seq=n=>Array.from({length:n},(_,i)=>i),key=(a,b)=>[Math.min(a,b),Math.max(a,b)].join(",");
function graph(n,E){let A=Array.from({length:n},()=>new Set());for(let [u,v] of E){A[u].add(v);A[v].add(u)}return A}
function es(A){let E=[];for(let i=0;i<A.length;i++)for(let j of A[i])if(i<j)E.push([i,j]);return E}
function reach(A,s,U=null,ban=new Set()){let q=[s],V=new Set(q);for(let i=0;i<q.length;i++)for(let v of A[q[i]])if(!V.has(v)&&(!U||U.has(v))&&!ban.has(key(q[i],v))){V.add(v);q.push(v)}return V}
function paths(A,s,t,U){if(s===t)return [[s]];let out=[],used=new Set([s]),P=[s];function dfs(u){if(u===t){out.push(P.slice());return}for(let v of A[u])if(U.has(v)&&!used.has(v)){used.add(v);P.push(v);dfs(v);P.pop();used.delete(v)}}dfs(s);return out}
function menu(A,S,r){return new Set(paths(A,r[0],r[1],S).map(p=>p.length-1))}
function cut(A,S){return es(A).filter(([u,v])=>S.has(u)!==S.has(v))}
function sub(S,T){return [...S].every(x=>T.has(x))}function same(S,T){return S.size===T.size&&sub(S,T)}

let stat={graphs:0,defectGraphs:0,highGraphs:0,classes:0,components:0,rootSingleton:0,rootNontrivialDefect:0,shoreChecks:0,nestedChecks:0,ringEqualities:0,seedChecks:0,ringIntervalChecks:0,greedyChecks:0,syntheticStop:0,marginChecks:0};
const plus=(A,B)=>new Set([...A].flatMap(x=>[...B].map(y=>x+y))),mn=A=>Math.min(...A),mx=A=>Math.max(...A);
function inspect(A,root){stat.graphs++;if(A[root].size===2)stat.defectGraphs++;if(A.some(x=>x.size>3))stat.highGraphs++;let E=es(A),U=new Set(seq(A.length)),R=seq(E.length);function get(x){while(R[x]!==x){R[x]=R[R[x]];x=R[x]}return x}
for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++)if(reach(A,root,null,new Set([key(...E[i]),key(...E[j])])).size<A.length)R[get(i)]=get(j);
let g=new Map();for(let i=0;i<E.length;i++){let a=get(i);if(!g.has(a))g.set(a,[]);g.get(a).push(E[i]);}
for(let Q of g.values()){if(Q.length<2)continue;stat.classes++;let ban=new Set(Q.map(e=>key(...e))),left=new Set(U),C=[];while(left.size){let D=reach(A,[...left][0],U,ban);for(let v of D)left.delete(v);C.push(D);}chk(C.length===Q.length,"quotient order");stat.components+=C.length;let menus=[],ci=new Map();C.forEach((S,i)=>S.forEach(v=>ci.set(v,i)));for(let S of C){let bd=cut(A,S);chk(bd.length===2&&bd.every(e=>ban.has(key(...e))),"component degree");let p=bd.map(e=>e.find(v=>S.has(v)));if(p[0]===p[1]){chk(S.size===1&&S.has(root)&&A[root].size===2,"repeated port");stat.rootSingleton++;menus.push(new Set([1]));}else{if(S.has(root)&&A[root].size===2)stat.rootNontrivialDefect++;menus.push(new Set([...menu(A,S,p)].map(x=>x+1)));}}
for(let [a,b] of Q)chk(ci.get(a)!==ci.get(b),"class edge loop");let expected=menus.reduce(plus,new Set([0])),[a,b]=Q[0],B=graph(A.length,E.filter(e=>key(...e)!==key(a,b))),real=new Set(paths(B,a,b,U).map(p=>p.length));chk(same(expected,real),"ring prices");stat.ringEqualities++;
let shores=[];for(let i=0;i<Q.length;i++)for(let j=i+1;j<Q.length;j++){let V=reach(A,root,null,new Set([key(...Q[i]),key(...Q[j])])),S=new Set([...U].filter(x=>!V.has(x)));for(let D of C)chk(sub(D,S)||[...D].every(v=>!S.has(v)),"partial class component");shores.push(S);stat.shoreChecks++;}for(let S of shores)for(let T of shores)if(S.size<T.size&&sub(S,T)){chk(C.filter(D=>sub(D,T)).length>C.filter(D=>sub(D,S)).length,"same-class strict depth");stat.nestedChecks++;}
}}
function append(E,n,a,b,k,ident){let prev=a;for(let i=0;i<k;i++){let p=i&&ident?prev:n++,q=n++,r=n++,s=n++;if(!(i&&ident))E.push([prev,p]);E.push([p,r],[p,s],[q,r],[q,s],[r,s]);prev=q;}E.push([prev,b]);return n;}
for(let t=0;t<80;t++){let E=[],n=t%4===0?6:4;if(n===6){for(let i=0;i<5;i++)E.push([i,(i+1)%5],[i,5]);}else for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)E.push([i,j]);for(let k=0;k<2+t%3;k++){let j=Math.floor(rnd()*E.length),[a,b]=E.splice(j,1)[0];n=append(E,n,a,b,k===0?2+t%3:1,t%7===0&&k===0);}let root=0;if(t%3===0){let j=Math.floor(rnd()*E.length),[a,b]=E.splice(j,1)[0];root=n++;E.push([a,root],[root,b]);}inspect(graph(n,E),root);}
const gap=A=>{let a=[...A].sort((x,y)=>x-y);return a.reduce((b,x,i)=>i?Math.max(b,x-a[i-1]):b,0)};
function pair(A,d){let a=[...A].find(x=>A.has(x+d));return a===undefined?null:[a,a+d]}
function oddPair(A){let a=[...A].sort((x,y)=>x-y);for(let i=1;i<a.length;i++)if((a[i]-a[i-1])%2)return [a[i-1],a[i]];throw Error("no odd gap")}
function makeSeed(A,T){chk(A.length===T+1,"seed q");let reserve=A[A.length-1],ps=A.slice(0,-1).map(x=>pair(x,1)||pair(x,2));chk(ps.every(Boolean),"small pair");let start=ps.reduce((s,p)=>s+p[0],0),I;if(ps.some(p=>p[1]-p[0]===1)){let w=ps.reduce((s,p)=>s+p[1]-p[0],0);I=[start+mn(reserve),start+mn(reserve)+w]}else{let [a,b]=oddPair(reserve);I=[start+b,start+a+2*T]}chk(I[1]-I[0]>=T,"seed width");return I;}
function gen(T,a,delta=0.2){let A=new Set([a,a+1+(T>1&&rnd()<.5?1:0)]),x=mx(A);while(x-2*a<Math.max(2,delta*x)||![...A].some(v=>v%2!==a%2)){x+=1+Math.floor(rnd()*T);A.add(x)}return A;}
function verify(A,I){for(let x=I[0];x<=I[1];x++)chk(A.has(x),"interval missing "+x)}
for(let T=1;T<=8;T++)for(let t=0;t<70;t++){let A=seq(T+1).map(()=>gen(T,2+Math.floor(rnd()*8))),I=makeSeed(A,T);verify(A.reduce(plus,new Set([0])),I);stat.seedChecks++;}
for(let T=2;T<=15;T++){let A=seq(T).map(i=>new Set([2+i,4+i,6+i]));A.push(new Set([2,4,4+(T%2?T:T-1)]));verify(A.reduce(plus,new Set([0])),makeSeed(A,T));stat.seedChecks++;}
for(let T=1;T<=4;T++)for(let t=0;t<5;t++){let delta=.2,k=Math.ceil(2*(1+delta)*(T+1)/delta)+1,A=seq(k).map(()=>gen(T,2+Math.floor(rnd()*4)));A.sort((a,b)=>mx(a)-mx(b));let total=A.reduce((s,x)=>s+mx(x),0),I=makeSeed(A.slice(0,T+1),T);for(let X of A.slice(T+1)){chk(gap(X)<=I[1]-I[0]+1,"append");I=[I[0]+mn(X),I[1]+mx(X)]}let root=new Set([2,3]);I=[I[0]+2,I[1]+3];chk(I[1]-2*I[0]>=delta*total/2-1-1e-8,"signed");let menu=[...A,root].reduce(plus,new Set([0]));verify(menu,I);chk([...menu].some(x=>x>=4&&(x&(x-1))===0),"no power");stat.ringIntervalChecks++;}
for(let t=0;t<100;t++){let T=2+t%3,d=.2,k=Math.ceil(2*(1+d)*(T+1)/d)+1,A=seq(k).map(()=>gen(T,2+Math.floor(rnd()*3))).sort((a,b)=>mx(a)-mx(b)),I=makeSeed(A.slice(0,T+1),T),rem=A.slice(T+1),cost=A.slice(0,T+1).reduce((s,x)=>s+mx(x),0),absorbed=cost;
if(t%2===1){let a=1024+t;rem.push(new Set([a,a+1,4*a]));}while(true){let i=rem.findIndex(x=>gap(x)<=I[1]-I[0]+1);if(i<0)break;let X=rem.splice(i,1)[0];I=[I[0]+mn(X),I[1]+mx(X)];absorbed+=mx(X);}
chk(I[1]-2*I[0]>=d*absorbed-(1+d)*cost-1e-8,"absorbed signed");for(let X of rem)chk(gap(X)>I[1]-I[0]+1,"stopped gap");if(rem.length)stat.syntheticStop++;stat.greedyChecks++;}
for(let e of [.001,.01,.05,.1,.5,1,2])for(let a=1;a<=10000;a++){let b=Math.max(2*a+3,Math.ceil((2+e)*a)),delta=e/(2+e)/2;chk(b+1-2*(a+1)>=delta*(b+1)-1e-9,"charged margin");stat.marginChecks++;}
return stat;
})();
console.log(JSON.stringify(result,null,2));
