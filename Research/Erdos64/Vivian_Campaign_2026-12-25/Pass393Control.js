// Pass 393: compact unary menu expansion and two-bank/shared-bank controls.
// Self-contained synthetic arithmetic and tree realizations; no external code.
'use strict';
function assert(x,m){if(!x)throw Error(m)}
let state=0x3930d07;
function rand(n){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)%n}
function unique(a){return [...new Set(a)].sort((x,y)=>x-y)}
function range(a,b){return Array.from({length:b-a+1},(_,i)=>a+i)}
function sum(A){return A.reduce((s,x)=>s+x,0)}
function sumset(A){let S=new Set([0]);for(const Q of A){const R=new Set;for(const x of S)for(const y of Q)R.add(x+y);S=R}return unique([...S])}
function tail(x){return x.A.filter(a=>a>=x.base)}
function maxgap(A){let g=0;for(let i=1;i<A.length;i++)g=Math.max(g,A[i]-A[i-1]);return g}
function failW(A){for(let i=0;i<A.length;){let j=i;while(j+1<A.length&&A[j+1]===A[j]+1)j++;if(A[j]-2*A[i]>=3)return false;i=j+1}return true}
function unary(T){let u=1+rand(T-1),delta=1+rand(Math.min(2,T-u)),f=u+delta+rand(T-u-delta+1);return {type:'advance',base:u,delta,A:unique([u,u+delta,f])}}
function raw(T,frozen=false){let base=1+rand(Math.max(1,Math.floor((T-3)/2))),upper=2*base+3;assert(upper<=T,'raw fixture T');let A=unique([...range(base,upper),...(!frozen?Array.from({length:rand(8)},()=>base+rand(4*T)):[])]);let B=[A[0]];for(let i=1;i<A.length;i++){while(A[i]-B.at(-1)>T)B.push(B.at(-1)+T);B.push(A[i])}return {type:'raw',base,delta:1,A:B}}
const counts={banks:0,bankIntervals:0,bankRows:0,failedWBankRows:0,sharedRows:0,failedWSharedRows:0,treeRows:0,treeExpansions:0,treeInitialUnary:0,treeTwoBank:0,treeFrozen:0,treeOnlyUnary:0,treeFailedW:0,treeSubset:0,numericalRows:0,delayedBranchFixtures:0,wideTreeFixtures:0,extremalEars:0,lowSmallEars:0,highSmallArcs:0,flexCharges:0,mixedClock:0};
function price(A){return A.at(-1)}
function chooseBanks(terms,J,shared=false){
 let raws=terms.map((x,i)=>x.type==='raw'?i:-1).filter(i=>i>=0),used=new Set(),A=[raws[0]],B=[shared?raws[0]:raws[1]];
 assert(A[0]!==undefined&&B[0]!==undefined,'raw anchor');
 used.add(A[0]);used.add(B[0]);
 for(let bank of [A,B])for(let i=0;i<terms.length&&bank.length<J;i++)if(!used.has(i)){bank.push(i);used.add(i)}
 assert(A.length===J&&B.length===J,'bank size');
 assert(A.filter(i=>B.includes(i)).length===(shared?1:0),'bank overlap');
 return [A,B];
}
function testBank(terms,F,J,bank,all,sumD){
 let R=new Set(bank);
 assert(bank.some(i=>terms[i].delta===1),'unit reserve');
 let reserveSum=sum(bank.map(i=>terms[i].delta));
 assert(reserveSum>=J,'reserve width');
 let choices=terms.map((x,i)=>R.has(i)?[x.base,x.base+x.delta]:tail(x));
 for(let x of choices)assert(maxgap(x)<=J||x.length===2,'bank step');
 let U=sumset(choices).map(x=>x+F),gain=sum(terms.map((x,i)=>R.has(i)?0:price(x.A)-x.base));
 let expected=sumD+gain+reserveSum;
 assert(U[0]===sumD&&U.at(-1)===expected&&U.length===expected-sumD+1,'entire bank interval');
 if(all){let S=new Set(all);for(let x of U)assert(S.has(x),'root subset')}
 counts.banks++;counts.bankIntervals+=U.length;
 return gain;
}
function testTwo(terms,F,J,shared=false){
 let all=sumset(terms.map(x=>x.A)).map(x=>x+F);
 let D=F+sum(terms.map(x=>x.base)),p=F+sum(terms.map(x=>price(x.A)));
 assert(p===all.at(-1),'maximum exact');
 const banks=chooseBanks(terms,J,shared);
 for(let bank of banks)testBank(terms,F,J,bank,all,D);
 if(failW(all)){
   let omitted=shared?price(terms[banks[0][0]].A)-terms[banks[0][0]].base:0;
   assert(p<=3*D+4+omitted,'two bank bound');
   if(shared)counts.failedWSharedRows++;else counts.failedWBankRows++;
 }
 return {D,p};
}
for(let r=0;r<1500;r++){
 let J=6+rand(8),n=2*J+rand(6),F=rand(4*n*J);
 let terms=[raw(J),raw(J)];while(terms.length<n)terms.push(rand(4)===0?raw(J):unary(J));
 // Mix ordering so the raw anchors are not always adjacent.
 for(let i=terms.length-1;i>0;i--){let j=rand(i+1);[terms[i],terms[j]]=[terms[j],terms[i]]}
 testTwo(terms,F,J,false);counts.bankRows++;
}
for(let r=0;r<1000;r++){
 let J=6+rand(8),F=rand(8*J*J),n=2*(J-1)+rand(6),terms=[raw(J,true)];
 while(terms.length<n+1)terms.push(unary(J));
 testTwo(terms,F,J,true);counts.sharedRows++;
}
// Synthetic finite maximizing trees. Raw proper bodies acquire [1,5] if
// necessary via an extra synthetic option; fill large gaps by extra values.
// This is a numerical test of menu containment and maximum retention, NOT
// a claimed physical realization.
function fill(A,T){let B=[A[0]];for(let i=1;i<A.length;i++){while(A[i]-B.at(-1)>T)B.push(B.at(-1)+T);B.push(A[i])}return B}
let id=0;
function tree(T,depth,proper=true,forceUnary=0){
 let k=depth===0?0:forceUnary>0?1:rand(10)<5?1:rand(3),children=[];
 if(k>Math.min(3,T-1))k=1;
 for(let i=0;i<k;i++)children.push(tree(T,depth-1,true,Math.max(0,forceUnary-1)));
 let U=null,F=0,A;
 if(k===0){A=range(1,5+rand(T-4))}
 else if(k===1){U=unary(T);A=sumset([U.A,children[0].A])}
 else{F=rand(T-k+1);A=sumset(children.map(c=>c.A)).map(x=>x+F);}
 if(proper){assert(A.at(-1)>=5,'proper max');A=fill(unique([...A,...range(1,5)]),T)}
 const p=price(A);return {id:id++,children,U,F,A,p,base:proper?1:null};
}
function simulate(root,T,check=false){
 // Root exception: selected max route is all bare.
 if(!root.children.length){assert(root.p<=T,'root leaf');return}
 let F=0,adv=[],raws=[],cur=root,initial=0;
 const addUnary=()=>{assert(cur.children.length===1,'unary');adv.push(cur.U);cur=cur.children[0];initial++};
 while(cur.children.length===1)addUnary();
 counts.treeInitialUnary+=initial;
 if(cur.children.length===0){
   raws=[cur];counts.treeOnlyUnary++;
 }else{
   F+=cur.F;raws=cur.children.slice();
   while(adv.length+raws.length<2*T){
     let idx=raws.findIndex(c=>c.children.length);
     if(idx<0)break;
     let q=raws[idx];raws.splice(idx,1);
     if(q.children.length===1)adv.push(q.U);else F+=q.F;
     raws.push(...q.children);counts.treeExpansions++;
   }
 }
 let terms=[...adv,...raws.map(c=>({type:'raw',base:c.base,delta:1,A:c.A}))];
 let p=F+sum(terms.map(t=>price(t.A))),D=F+sum(terms.map(t=>t.base));
 assert(p===root.p,'maximizing choice exact maximum');
 assert(D<=134*T*T,'compact baseline cap');
 if(check){let actual=sumset(terms.map(t=>t.A)).map(x=>x+F),S=new Set(root.A);for(let x of actual)assert(S.has(x),'root subset');counts.treeSubset+=actual.length;}
 if(raws.length>=2&&terms.length>=2*T){
   counts.treeTwoBank++;
   for(let bank of chooseBanks(terms,T,false)){
     // Avoid enumerating every finite tree's full sum again. Verify
     // gaps, unit reserve and resulting exact bounds by interval addition.
     let reserve=new Set(bank),width=sum(bank.map(i=>terms[i].delta));
     assert(width>=T&&bank.some(i=>terms[i].delta===1),'tree reserve');
     assert(terms.every((term,i)=>reserve.has(i)||maxgap(tail(term))<=T),'tree absorption');
     let gain=sum(terms.map((t,i)=>reserve.has(i)?0:price(t.A)-t.base));
     if(failW(root.A))assert(gain+width<=D+2,'failed root excess');
   }
   if(failW(root.A))assert(p<=3*D+4,'tree two-bank bound');
 }else if(raws.length===1&&adv.length>=2*(T-1)){
   assert(raws[0].children.length===0&&raws[0].p<=T,'shared frozen leaf');
   if(failW(root.A))assert(p<=3*D+4+T,'shared tree bound');
 }else{
   assert(raws.every(c=>c.children.length===0),'frozen frontier');
   assert(terms.length<=2*T,'small complete frontier');
   assert(p<=D+2*T*T,'complete-tree bound');
   counts.treeFrozen++;
 }
 if(failW(root.A)){assert(p<=512*T*T,'final upper bound');counts.treeFailedW++}
 counts.treeRows++;
}
for(let r=0;r<1600;r++){
 let T=6+rand(8),depth=1+rand(7),root=tree(T,depth,false,rand(depth+1));
 simulate(root,T,r%3===0);
}
for(let T=6;T<=18;T++){
 // Long unary prefix followed by a branch; root itself not augmented.
 let root=tree(T,3,false);
 if(root.children.length<2){let c1=tree(T,0,true),c2=tree(T,0,true),F=T-2;
 root={children:[c1,c2],F,p:0,A:sumset([c1.A,c2.A]).map(x=>x+F),base:1};root.p=price(root.A)}
 // Ensure this embedded proper branching body has the requested unit interval.
 root.A=fill(unique([...root.A,...range(1,5)]),T);root.base=1;
 for(let i=0;i<3*T;i++){let U={type:'advance',base:T-2,delta:2,A:[T-2,T]},A=sumset([U.A,root.A]);if(i+1<3*T)A=fill(unique([...A,...range(1,5)]),T);root={children:[root],U,F:0,A,p:price(A),base:1};}
 simulate(root,T,true);counts.delayedBranchFixtures++;
}
// Branch-rich fixtures: ensure a two-bank stop occurs after several
// real expansions rather than just a long initial unary prefix.
function wide(T,depth,proper=true){
 if(!depth)return tree(T,0,true);
 let children=[wide(T,depth-1),wide(T,depth-1)],F=rand(T-1);
 let A=sumset(children.map(c=>c.A)).map(x=>x+F);
 if(proper)A=fill(unique([...A,...range(1,5)]),T);
 return {children,F,A,p:price(A),base:proper?1:null};
}
for(let T=6;T<=15;T++)for(let r=0;r<10;r++){
 let root=wide(T,4+rand(2),false);simulate(root,T,r===0);counts.wideTreeFixtures++;
}
// Actual route price classes in small synthetic graphs: extremal ears
// are constrained on the same route and pay the exact common-flank flexibility.
function paths(G,a,b,ban=new Set){let out=[];function dfs(v,P,S){if(v===b){out.push(P);return}for(let w of G[v])if(!S.has(w)&&!ban.has(w)){S.add(w);dfs(w,[...P,w],S);S.delete(w)}}dfs(a,[a],new Set([a]));return out}
function ek(a,b){return a<b?a+','+b:b+','+a}
function edges(P){return P.slice(1).map((x,i)=>ek(x,P[i]))}
for(let r=0;r<1400;r++){
 let n=4+rand(4),G=Array.from({length:n},()=>[]),A=new Map,h=1+rand(4);
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rand(5)<2){G[a].push(b);G[b].push(a);let d=1+rand(25),menu=[d];for(let k=rand(4);k;k--)menu.push(menu.at(-1)+1+rand(h));A.set(ek(a,b),menu)}
 let P=paths(G,0,n-1);if(P.length<2)continue;
 let data=P.map(q=>{let m=sumset(edges(q).map(e=>A.get(e)));return {q,m,d:m[0],p:m.at(-1)}});
 let U=unique(data.flatMap(t=>t.m));
 for(let i=1;i<U.length;i++)if(U[i]-U[i-1]>h){
   let x=U[i-1],y=U[i],g=y-x,L=data.find(t=>t.p===x),H=data.find(t=>t.d===y);
   assert(L&&H,'extreme routes');
   for(let [tag,q] of [['low',L.q],['high',H.q]])for(let a=0;a<q.length;a++)for(let b=a+1;b<q.length;b++){
     let B=new Set(q);B.delete(q[a]);B.delete(q[b]);let Epaths=paths(G,q[a],q[b],B),old=q.slice(a,b+1),flank=[...edges(q.slice(0,a+1)),...edges(q.slice(b))];
     let dF=sum(flank.map(e=>A.get(e)[0])),pF=sum(flank.map(e=>price(A.get(e))));
     let dA=sum(edges(old).map(e=>A.get(e)[0])),pA=sum(edges(old).map(e=>price(A.get(e))));
     for(let E of Epaths){if(E.join()===old.join())continue;
       let dE=sum(edges(E).map(e=>A.get(e)[0])),pE=sum(edges(E).map(e=>price(A.get(e))));
       counts.extremalEars++;
       if(tag==='low'){
         if(dE<g+pA+pF-dF){assert(pE<=pA,'low max ear');counts.lowSmallEars++}
         else if(pE>pA){assert(dE-pA>=g+pF-dF,'low flex');counts.flexCharges++}
       }else{
         if(dA-dE<g||dA<=g){assert(dE>=dA,'high min ear');counts.highSmallArcs++}
         if(dE<dA){assert(dA-dE>=g+(pF-dF)+(pE-dE),'high flex');counts.flexCharges++}
       }
     }
   }
 }
}
for(let i=0;i<25000;i++){
 let T=1n+BigInt(rand(100000)),D=128n*T*T+2n*T+4n*T*T;
 assert(D<=134n*T*T,'baseline arithmetic');
 assert(3n*D+4n+T<=512n*T*T,'price arithmetic');
 counts.numericalRows++;
 let S=1n+BigInt(rand(Number(T))),G=1n+BigInt(rand(Number(T))),J=S>G?S:G,P=1n;
 while(P<32n*S*T)P*=2n;
 assert(P<64n*S*T,'mixed first power');
 const steps=(P-5n*T)/S-1n;
 assert(steps>=27n*T-1n&&steps>=11n*T,'mixed available even subsums');
 const Dmixed=128n*S*T+S+T+4n*J*T;
 assert(Dmixed<=134n*J*T&&3n*Dmixed+4n+T<=512n*J*T,'mixed compact ledger');
 counts.mixedClock++;
}
console.log(JSON.stringify(counts,null,2));
