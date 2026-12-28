// Pass 396 synthetic checks: ordered contact fan/cut, even reserves and cover.
'use strict';
function A(x,m){if(!x)throw Error(m)}
let seed=0x3961c0de;
function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
function uniq(a){return [...new Set(a)].sort((x,y)=>x-y)}
function range(a,b){return Array.from({length:b-a+1},(_,i)=>a+i)}
function sum(a){return a.reduce((s,x)=>s+x,0)}
function paths(G,s,t){let out=[];function dfs(v,p,S){if(v===t){out.push(p);return}for(let w of G[v])if(!S.has(w)){S.add(w);dfs(w,[...p,w],S);S.delete(w)}}dfs(s,[s],new Set([s]));return out}
function reachable(G,s,w){if(s===w)return new Set;let S=new Set([s]),q=[s];for(let i of q)for(let j of G[i])if(j!==w&&!S.has(j)){q.push(j);S.add(j)}return S}
function bip(G){let c=Array(G.length).fill(-1);for(let s=0;s<G.length;s++)if(c[s]<0){c[s]=0;let q=[s];for(let i of q)for(let j of G[i]){if(c[j]<0){c[j]=1-c[i];q.push(j)}else if(c[j]===c[i])return false}}return true}
function graph(n){let G=Array.from({length:n},()=>[]);function add(i,j){if(!G[i].includes(j)){G[i].push(j);G[j].push(i)}}for(let i=1;i<n;i++)add(i,rand(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(3)===0)add(i,j);return G}
function fan(G,C,b,v){let L=[],R=[];for(let i=0;i<C.length;i++)if(i!==b)for(let w of C[i])for(let p of paths(G,v,w))(i<b?L:R).push({i,p});for(let l of L)for(let r of R)if(l.p.slice(1).every(x=>!r.p.slice(1).includes(x)))return [l,r];return null}
function cut(G,C,b,v){for(let w=0;w<G.length;w++)if(w!==v){let S=reachable(G,v,w);if(C.every((a,i)=>i===b||a.every(x=>!S.has(x))))return {w,S}}return null}
let nct={fan:0,cut:0,tripod:0,nonnegative:0,fullPrivate:0,oddToggle:0,rigid:0,rigidBipartite:0,rigidOddCut:0,evenBank:0,oddBank:0,evenCycles:0,cover:0,tiles:0,margin:0};
for(let t=0;t<2400;t++){
 let n=2+rand(5),G=graph(n),k=3+rand(4),C=Array.from({length:k},()=>uniq(Array.from({length:1+rand(2)},()=>rand(n)))),b=1+rand(k-2),v=C[b][rand(C[b].length)],F=fan(G,C,b,v);
 if(F){nct.fan++;let [a,c]=F,x=a.p.length+1-(b-a.i),y=c.p.length+1-(c.i-b),z=a.p.length+c.p.length-(c.i-a.i);A(x+y-z===2,'tripod');nct.tripod++;if(Math.min(x,y,z)>=0)nct.nonnegative++}
 else{let Q=cut(G,C,b,v);A(Q,'colored fan cut');nct.cut++;A([...Q.S].every(u=>G[u].every(w=>Q.S.has(w)||w===Q.w)),'branch closed');if([...Q.S].every(u=>G[u].length+C.filter(c=>c.includes(u)).length>=3))nct.fullPrivate++}
 let odd=false;for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)for(let u of C[i])for(let v of C[j])if(paths(G,u,v).some(p=>(p.length+1-(j-i))%2!==0))odd=true;
 if(odd){nct.oddToggle++;continue}nct.rigid++;
 if(bip(G)){let P=G.map(a=>a.slice());for(let i=0;i<k;i++){let v=P.length;P.push([]);for(let u of C[i]){P[u].push(v);P[v].push(u)}}for(let i=0;i<k-1;i++){P[n+i].push(n+i+1);P[n+i+1].push(n+i)}A(bip(P),'parity compatible');nct.rigidBipartite++}
 else {let found=false;for(let w=0;w<n;w++){let Q=new Set(range(0,n-1));Q.delete(w);while(Q.size){let u=[...Q][0],S=reachable(G,u,w);for(let v of S)Q.delete(v);if(!C.some(a=>a.some(x=>S.has(x))))found=true}}A(found,'odd cycle behind contact-free cut');nct.rigidOddCut++}
}
function sums(M){let S=new Set([0]);for(let a of M){let N=new Set;for(let q of S)for(let z of a)N.add(q+z);S=N}return uniq([...S])}
for(let r=0;r<10000;r++){
 let K=3+rand(20),a=1+rand(K),c=1+rand(K),g=1+rand(a+1),h=1+rand(c+1),x=a+1-g,y=c+1-h,z=a+c-g-h;if(z<0)continue;A(x+y-z===2,'repeat tripod');let H=2+rand(20),m=H+K,ev=range(0,m).map(i=>z*m+2*i);A(ev.at(-1)-ev[0]===2*m,'even bank');nct.evenBank++;
 let o=1+2*rand(K),L=ev[0]+o,U=ev.at(-1),S=new Set(sums([ev,[0,o]]));if(L<=U){for(let j=L;j<=U;j++)A(S.has(j),'odd overlap');nct.oddBank++}
 let F=2*(2+rand(30)),S2=sums([ev.map(x=>x-ev[0]),...Array.from({length:rand(8)},()=>[0,2*rand(H)])]).map(a=>a+F);A(S2.every((a,i)=>i===0||a-S2[i-1]===2),'even absorption');if(S2.at(-1)>=2*F){A(S2.some(x=>x>=4&&(x&(x-1))===0),'even dyadic');nct.evenCycles++}
}
for(let r=0;r<5000;r++){
 let d=40+rand(180),B=2+rand(10),C=Array.from({length:d+rand(d)},()=>{let a=rand(d),l=1+rand(Math.min(B,d-a));return uniq([a,a+l,...Array.from({length:rand(B)},()=>a+rand(l+1))])}),all=new Set(C.flat()),loss=new Map;
 for(let Q of C)for(let x of Q)loss.set(x,(loss.get(x)||0)+1);let kept=[];for(let Q of C){if(Q.every(x=>loss.get(x)>=2)){for(let x of Q)loss.set(x,loss.get(x)-1)}else kept.push(Q)}
 A(kept.length<=all.size&&kept.every(Q=>Q.some(x=>loss.get(x)===1)),'private witness');nct.cover++;
 let k=B+1+rand(40),M=range(0,k-1).map(o=>sum(kept.filter(Q=>Math.floor((Q[0]-o)/k)!==Math.floor((Q.at(-1)-o)/k)).map(Q=>Q.length)));
 A(Math.min(...M)*k<=sum(kept.map(Q=>Q.length*(Q.at(-1)-Q[0]))),'span cut');let o=M.indexOf(Math.min(...M)),T=new Map;for(let Q of kept)if(Math.floor((Q[0]-o)/k)===Math.floor((Q.at(-1)-o)/k)){let i=Math.floor((Q[0]-o)/k);T.set(i,(T.get(i)||0)+1)}
 A([...T.values()].every(n=>n<=k+1),'tile volume cap');nct.tiles++;
}
for(let r=0;r<10000;r++){let k=2+rand(50),n=2+rand(20),K=2+rand(20),H=(K+1)*(k+1),def=rand(20),d=n*k,margin=.1*d-5*3*def,cap=n*H;A(cap>=d&&margin<=cap-2*d,'margin ledger');nct.margin++}
console.log(JSON.stringify(nct,null,2));
