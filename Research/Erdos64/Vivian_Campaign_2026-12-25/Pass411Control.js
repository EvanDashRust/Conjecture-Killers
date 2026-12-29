"use strict";
function* perms(A){if(!A.length){yield [];return;}for(let i=0;i<A.length;i++)for(let B of perms(A.slice(0,i).concat(A.slice(i+1))))yield [A[i],...B];}
function comb(A,k,fn){let C=[];function go(v){if(C.length===k)return fn(C);for(let i=v;i<=A.length-(k-C.length);i++){C.push(A[i]);if(go(i+1))return true;C.pop();}return false;}return go(0);}
function codePair(a,b){return Math.min(a,b)*16+Math.max(a,b);}
function code(A,shift=0){let n=A.length,p=[];for(let i=0;i<n;i+=2)p.push(codePair(A[(i+shift)%n],A[(i+shift+1)%n]));p.sort((a,b)=>a-b);return p.reduce((a,b)=>a*256+b,0);}
function witness(P,k,linear){let A=Array.from({length:P.length},(_,i)=>i);return comb(A,2*k,B=>{let S=new Set(B),C=P.filter(x=>S.has(x)),a=code(B),b=linear?-1:code(B,1),c=code(C),d=code(C,1);return a===c||a===d||b===c||b===d;});}
let out=[];
for(let n=4;n<=9;n++){
 let total=0,pair3=0,linear2=0,example3=null,example2=null;
 for(let R of perms(Array.from({length:n-1},(_,i)=>i+1))){if(R[0]>R[R.length-1])continue;let P=[0,...R];total++;
 if(n>=6&&!witness(P,3,false)){pair3++;example3??=P;}
 if(!witness(P,2,true)){linear2++;example2??=P;}
 }
 out.push({n,total,pair3,example3,linear2,example2});
}

// Independent graph-girth checks on the extremal cyclic order examples.
function girth(n,E){let G=Array.from({length:n},()=>[]);for(let i=0;i<E.length;i++){let [a,b]=E[i];G[a].push([b,i]);G[b].push([a,i]);}let best=Infinity;for(let k=0;k<E.length;k++){let [a,b]=E[k],Q=[a],dist=new Map([[a,0]]);for(let j=0;j<Q.length&&!dist.has(b);j++)for(let [v,i] of G[Q[j]])if(i!==k&&!dist.has(v)){dist.set(v,dist.get(Q[j])+1);Q.push(v);}if(dist.has(b))best=Math.min(best,dist.get(b)+1);}return best;}
function twoCycles(P){let m=P.length,E=[];for(let i=0;i<m;i++){E.push([i,(i+1)%m],[m+P[i],m+P[(i+1)%m]],[i,m+i]);}return {m,girth:girth(2*m,E)};}
let extreme=[twoCycles([0,3,6,1,4,7,2,5]),twoCycles([0,2,4,1,3])];if(extreme[0].girth!==6||extreme[1].girth!==5)throw Error("sharp core girth");
// Forest clipping ledger: synthetic packed cycles with high/low contacts and an outside forest.
let state=0x411d22;function rng(n){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)%n;}
function graph(n){return Array.from({length:n},()=>new Set());}
function add(G,a,b){G[a].add(b);G[b].add(a);}
function comps(G,S){let seen=new Set(),c=0;for(let u of S)if(!seen.has(u)){c++;let q=[u];seen.add(u);for(let j=0;j<q.length;j++)for(let v of G[q[j]])if(S.has(v)&&!seen.has(v)){seen.add(v);q.push(v);}}return c;}
let ctl={clipFixtures:0,freeSites:0,packedHighTokens:0,clippedSurplus:0,pureForestHandshakes:0};
for(let z=0;z<1800;z++){
 let q=3+rng(6),b=8*q,f=5+rng(50),G=graph(b+f),H_p=new Set(),H_f=new Set(),W=new Set();
 for(let i=0;i<q;i++){for(let j=0;j<8;j++)add(G,8*i+j,8*i+(j+1)%8);H_p.add(8*i);if(rng(2))H_p.add(8*i+4);}
 for(let i=b;i<b+f;i++){W.add(i);if(i>b&&rng(5)){let u;do{u=b+rng(i-b);}while(G[u].size>=3);add(G,u,i);}}
 let c=comps(G,W);
 for(let i of W)if(rng(4)===0&&[...G[i]].every(v=>!H_f.has(v)))H_f.add(i);
 let slots=[...Array(b).keys()].filter(v=>!H_p.has(v)),S_f=0;
 for(let i of W){if(H_f.has(i)){let target=4+rng(3);while(G[i].size<target&&slots.length){let t=rng(slots.length),v=slots[t];slots.splice(t,1);add(G,i,v);}if(G[i].size<4){H_f.delete(i);}}
 if(!H_f.has(i))while(G[i].size<3){let candidates=[...H_p].filter(v=>!G[i].has(v));let v=candidates[rng(candidates.length)];add(G,i,v);}
 else S_f+=G[i].size-3;}
 let bH=0,kept=0;let J=G.map(x=>new Set(x));
 for(let h of H_p){let Wn=[...G[h]].filter(v=>W.has(v));bH+=Wn.length;if(Wn.length)kept++;
 for(let v of Wn.slice(1)){J[h].delete(v);J[v].delete(h);}}
 for(let h of H_f){while(J[h].size>3){let v=[...J[h]][0];J[h].delete(v);J[v].delete(h);}}
 let cj=comps(J,new Set(J.keys())),e=J.reduce((a,x)=>a+x.size,0)/2,mu=e-J.length+cj;
 if(J.some(x=>x.size>3)||mu!==f+c-bH+kept+cj)throw Error("clip ledger");
 ctl.clipFixtures++;ctl.freeSites+=f;ctl.packedHighTokens+=bH;ctl.clippedSurplus+=S_f;
}
for(let i=0;i<3000;i++){let n=2+rng(100),T=graph(n);for(let v=1;v<n;v++){let u;do{u=rng(v);}while(T[u].size>=3);add(T,v,u);}let z=T.filter(x=>x.size===3).length,s=T.filter(x=>x.size===1).length;if(z-s!==-2)throw Error("forest handshake");ctl.pureForestHandshakes++;}
console.log(JSON.stringify({orders:out,extreme,controls:ctl},null,2));