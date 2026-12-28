// Pass 397: signed-three compression, marked pendant cuts, and shallow
// contact-tree directions. Self-contained synthetic checks; no graph witness claim.
'use strict';
function A(x,m){if(!x)throw Error(m)}
let seed=0x397bca1;
function rand(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
function sum(a){return a.reduce((s,x)=>s+x,0)}
function unique(a){return [...new Set(a)].sort((a,b)=>a-b)}
function range(a,b){return Array.from({length:b-a+1},(_,i)=>a+i)}
function gen(rows,key,indices){
 let chosen=[],S=new Map([[0,[]]]),omitted=[];
 for(let i of indices){let x=rows[i][key],witness=null;
   for(let [s,I] of S){if(S.has(s+x)){witness=[S.get(s+x),I];break}}
   if(witness){omitted.push(i);continue}
   let old=[...S];for(let [s,I] of old){A(!S.has(s+x),'generator doubles');S.set(s+x,[...I,i])}chosen.push(i)
 }
 return {chosen,S,omitted};
}
function repr(S,x,rows,key){for(let [s,I] of S)if(S.has(s+x)){
 let pos=S.get(s+x),neg=I,coef=new Map;for(let i of pos)coef.set(i,(coef.get(i)||0)+1);for(let i of neg)coef.set(i,(coef.get(i)||0)-1);
 for(let [i,c] of [...coef])if(c===0)coef.delete(i);A([...coef].every(([i,c])=>Math.abs(c)===1),'signed coeff');A(sum([...coef].map(([i,c])=>rows[i][key]*c))===x,'representation');return coef}
 throw Error('missing generator representation')}
function bank(rows,P,counts){
 let indices=range(0,rows.length-1),Q=gen(rows,0,indices),rem=indices.filter(i=>!Q.chosen.includes(i)),R=gen(rows,1,rem),j=rem.find(i=>!R.chosen.includes(i));
 A(j!==undefined,'leftover row');
 let X=repr(Q.S,rows[j][0],rows,0),Y=repr(R.S,rows[j][1],rows,1);
 A(Q.chosen.length<=Math.floor(Math.log2(rows.length*P+1))&&R.chosen.length<=Math.floor(Math.log2(rows.length*P+1)),'log generators');
 let use=[...X].map(([i,s])=>[i,0,s]).concat([...Y].map(([i,s])=>[i,1,s]),[[j,2,1]]);
 A(new Set(use.map(x=>x[0])).size===use.length,'disjoint comparison rows');
 A(sum(use.map(([i,k,s])=>rows[i][k]*s))===2,'step two');
 counts.generatorRows++;counts.maxChosen=Math.max(counts.maxChosen,use.length);return use
}
const counts={generatorRows:0,maxChosen:0,orderedRows:0,projectionRows:0,costRows:0,pendantGraphs:0,pendantPairs:0,markedCharges:0,darkRows:0,darkDirections:0,rootOrientations:0,weightedDarkRows:0,prefixRows:0,prefixEscapes:0,periodRows:0,paidBanks:0,paidPatches:0,cheapBaseline:0,privateStarFixtures:0,oddRepair:0};
for(let r=0;r<1200;r++){
 let P=6+rand(3000),q=8*Math.ceil(Math.log2(P+2)),rows=[];
 for(let i=0;i<q;i++){let a=rand(2*P+1)-P,b=rand(2*P+1)-P,c=2-a-b;while(Math.abs(c)>P){b=rand(2*P+1)-P;c=2-a-b}rows.push([a,b,c])}
 bank(rows,P,counts);
}
for(let r=0;r<1000;r++){
 let P=4+rand(1500),q=8*Math.ceil(Math.log2(P+2)),rows=[];
 for(let i=0;i<q;i++){let a=rand(P),b=rand(P+2-a);if(a+b<2)b=2-a;rows.push([a,b,2-a-b])}
 let use=bank(rows,P,counts),lo=0,hi=0;
 for(let [i,k,s] of use){let price=k===2?-rows[i][k]:rows[i][k];let sign=k===2?-s:s;if(sign>0){hi+=price}else{lo+=price}}
 A(hi-lo===2,'ordered physical choices');counts.orderedRows++;
 // Weight of a selected group no larger than total actual bounded gain budget.
 let total=sum(rows.map(([a,b,c])=>Math.max(a,b,-c)));A(lo<=total&&hi<=total+2,'group gain cap');counts.costRows++;
}
// Marked pendant components disjoint for different contact names >=3.
function graph(n){let G=Array.from({length:n},()=>[]);function add(i,j){if(!G[i].includes(j)){G[i].push(j);G[j].push(i)}}for(let i=1;i<n;i++)add(i,rand(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(5)===0)add(i,j);return G}
function reach(G,s,ban){let S=new Set([s]),q=[s];for(let i of q)for(let j of G[i])if(j!==ban&&!S.has(j)){S.add(j);q.push(j)}return S}
for(let r=0;r<16000;r++){
 let n=3+rand(13),G=graph(n),k=3+rand(6),C=Array.from({length:k},()=>unique(Array.from({length:1+rand(3)},()=>rand(n)))),Z=new Set(range(0,n-1).filter(()=>rand(3)===0)),pend=[];
 for(let b=0;b<k;b++){
  let v=C[b][0];for(let w=0;w<n;w++)if(w!==v){let S=reach(G,v,w);if(C.every((a,j)=>j===b||a.every(u=>!S.has(u)))){pend.push({b,w,S});break}}
 }
 let debt=0;
 for(let i=0;i<pend.length;i++){
   if([...pend[i].S].some(v=>Z.has(v)))debt++;
   for(let j=i+1;j<pend.length;j++){A([...pend[i].S].every(v=>!pend[j].S.has(v)),'private branches disjoint');counts.pendantPairs++}
 }
 A(debt<=Z.size,'distinct marked charge');counts.markedCharges+=debt;counts.pendantGraphs++;
}
function branchingTree(t){
 let G=[[]]; // recursive finite full branching construction, root later a leaf
 G.push([]);G[0].push(1);G[1].push(0);let leaves=[1];
 for(let r=0;r<t;r++){let p=rand(leaves.length),v=leaves.pop();if(p<leaves.length){let x=leaves[p];leaves[p]=v;v=x}let k=2+rand(4);for(let j=0;j<k;j++){let w=G.length;G.push([v]);G[v].push(w);leaves.push(w)}}
 return G;
}
function nearest(G,u,v){let q=[[v,1]],S=new Set([u,v]);for(let [x,d] of q){if(G[x].length===1)return d;for(let z of G[x])if(!S.has(z)){S.add(z);q.push([z,d+1])}}return Infinity}
for(let r=0;r<5000;r++){
 let G=branchingTree(1+rand(80)),n=G.length,t=G.filter(x=>x.length===1).length,parent=new Map([[0,-1]]),Q=[0];
 for(let v of Q)for(let w of G[v])if(!parent.has(w)){parent.set(w,v);Q.push(w)}
 let radius=2+rand(9),down=0,up=0,prev=0,total=0;
 for(let u=0;u<n;u++)for(let v of G[u]){
   let d=nearest(G,u,v),isDown=parent.get(v)===u;
   if(d>radius){total++;if(isDown)down++;else up++}
   if(isDown&&d>radius-1)prev++;
 }
 A(down*2**(radius-1)<=n,'downward binary charge');
 A(up<=prev&&prev*2**(radius-2)<=n,'upward sibling charge');
 A(total*2**radius<=12*t,'dark direction bound');
 counts.darkRows++;counts.darkDirections+=total;counts.rootOrientations+=n-1;
}
// Targeted many disjoint private contact branches; degree license is not
// presumed for these bare synthetic trees.
for(let t=0;t<1000;t++){
 let k=3+rand(12),Y=[[]],C=[],branches=[];
 for(let j=0;j<k;j++){let p=0,S=new Set;for(let l=0,n=1+rand(6);l<n;l++){let v=Y.length;Y.push([p]);Y[p].push(v);p=v;S.add(v)}C.push([p]);branches.push(S)}
 for(let j=0;j<k;j++){let S=reach(Y,C[j][0],0);A(S.size===branches[j].size&&C.every((c,i)=>i===j||c.every(v=>!S.has(v))),'targeted pendant branch')}
 counts.privateStarFixtures++;
}
// Weighted far-center averaging, just the exact Markov arithmetic.
for(let r=0;r<5000;r++){let C=1+rand(5000),T=1+rand(10000),B=Math.ceil(T/C),a=1+rand(100),q=Math.ceil(Math.log2(12*C*a));let dark=Math.floor(12*T/2**q);A(dark*a<=B,'far arity weighted charge');counts.weightedDarkRows++}
function sumset(M){let S=new Set([0]);for(let z of M){let Q=new Set;for(let s of S)for(let a of z)Q.add(s+a);S=Q}return unique([...S])}
function noPower(A){return !A.some(x=>x>=4&&(x&(x-1))===0)}
for(let r=0;r<3000;r++){
 let d=1+rand(80),alpha=1+rand(80),w=1+rand(50),beta=alpha+w,sigma=alpha-w,N=1+rand(7);
 let M=Array.from({length:N},()=>unique([0,...range(1+rand(140),1+rand(1))].slice(0,1).concat(Array.from({length:1+rand(6)},()=>rand(180)))));
 // generate explicit increasing menus and initial components
 M=Array.from({length:N},()=>unique([0,...Array.from({length:1+rand(6)},()=>rand(180))]));
 let pref=M.map(Q=>{let j=0;while(j+1<Q.length&&Q[j+1]-Q[j]<=w+1)j++;if(j+1<Q.length)counts.prefixEscapes++;return Q.slice(0,j+1)});
 let s=sum(pref.map(Q=>Q.at(-1))),lo=d+alpha,hi=d+beta+s;
 let S=sumset([range(0,w),...pref]).map(x=>lo+x);
 A(S[0]===lo&&S.at(-1)===hi&&S.length===hi-lo+1,'prefix absorption exact');
 if(noPower(S))A(s<=d+sigma-3,'return paid prefix');
 counts.prefixRows++;
 let h=1+rand(20),even=range(0,h).map(x=>2*x),J=sumset([even,range(alpha,beta)]);A(J.length===w+2*h+1,'outside even bank contiguous');counts.periodRows++;
}
// Paid patches: choose lowest total group weight, then compress independent
// triples, regardless of signatures; no dyadic-free graph is claimed.
for(let t=0;t<180;t++){
 let P=8+rand(140),q=8*Math.ceil(Math.log2(P+2)),m=q*(3+rand(4)),rows=[];
 for(let i=0;i<m;i++){let a=1+rand(P-2),b=1+rand(P-a+1);rows.push([a,b,2-a-b])}
 let span=rows.map(()=>1+rand(6)),cost=rows.map(([a,b,c],i)=>Math.max(a,b,-c)+span[i]),groups=[];
 for(let i=0;i<m;i+=q)groups.push({at:i,w:sum(cost.slice(i,i+q))});
 groups.sort((a,b)=>a.w-b.w);let h=1+rand(groups.length),chosen=groups.slice(0,h);
 A(sum(chosen.map(x=>x.w))*groups.length<=h*sum(cost),'cheapest banks');
 let totalLo=0,totalHi=0;
 for(let g of chosen){let sub=rows.slice(g.at,g.at+q),use=bank(sub,P,counts);
  let lo=0,hi=0;
  for(let [i,k,s] of use){let v=k===2?-sub[i][k]:sub[i][k],sig=k===2?-s:s;if(sig>0)hi+=v;else lo+=v;}
  A(hi-lo===2,'bank actual alternatives');totalLo+=lo;totalHi+=hi;
 }
 A(totalHi-totalLo===2*h&&totalLo<=sum(chosen.map(x=>x.w)),'cost-controlled reservoir');
 counts.paidBanks+=h;counts.paidPatches+=m;counts.cheapBaseline+=totalLo;
}
// Residual odd singleton: one disjoint fixed odd excursion gives even base;
 // charge both dropped tiles and its odd cost before claiming a gain.
for(let r=0;r<5000;r++){
 let k=3+rand(30),H=k+rand(4*k),d=2+rand(10000),span=1+rand(Math.min(d,20)),eta=1+2*rand(10),ell=span+eta;
 let touched=Math.ceil(span/k)+2,loss=H*touched+eta;
 A(loss<=H*(span/k+3)+ell,'parity repair cost');
 let alpha=1+rand(30);if((d+alpha)%2===0)alpha++;
 let base=d+alpha+eta;A(base%2===0,'fixed odd repair parity');
 let width=2*Math.ceil(base/2)+2,S=range(0,width/2).map(i=>base+2*i);
 A(S.some(x=>x>=4&&(x&(x-1))===0),'even interval after repair');counts.oddRepair++;
}
console.log(JSON.stringify(counts,null,2));
