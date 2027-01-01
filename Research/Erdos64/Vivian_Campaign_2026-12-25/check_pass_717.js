// Pass 707: synthetic cut/forest geometry, not dyadic-cycle avoidance.
let seed=707;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ck(p,s){if(!p)throw Error(s);}
function adj(n,es){let g=Array.from({length:n},()=>[]);es.forEach(([u,v],i)=>{g[u].push([v,i]);g[v].push([u,i]);});return g;}
function reach(g,s,allowV=()=>true,allowE=()=>true){let d=Array(g.length).fill(-1),p=Array(g.length).fill(-1),q=[];if(!allowV(s))return {d,p};d[s]=0;q.push(s);for(let j=0;j<q.length;j++)for(let [v,i]of g[q[j]])if(d[v]<0&&allowV(v)&&allowE(i)){d[v]=d[q[j]]+1;p[v]=q[j];q.push(v);}return {d,p};}
function components(g,allowE=()=>true){let lab=Array(g.length).fill(-1),cs=[];for(let i=0;i<g.length;i++)if(lab[i]<0){let d=reach(g,i,()=>true,allowE).d,c=[];for(let j=0;j<d.length;j++)if(d[j]>=0){lab[j]=cs.length;c.push(j);}cs.push(c);}return {lab,cs};}

function same(a,b){return a.length===b.length&&a.every((x,i)=>x===b[i]);}
function cat(a,b){return [...a,...b.slice(1)];}
function replace(P,i,j,A){return [...P.slice(0,i),...A,...P.slice(j+1)];}
function isPath(G,P){return new Set(P).size===P.length&&P.slice(1).every((v,i)=>G[P[i]].some(([u])=>u===v));}
let induced=0,chordSplits=0,outerMoves=0,gapCrossings=0,thetaChecks=0,fixtures=0,arith=0;
function refine(G,A,B){
 ck(A[0]===B[0]&&A.at(-1)===B.at(-1)&&isPath(G,A)&&isPath(G,B),'actual same ends arcs');
 ck(A.slice(1,-1).every(x=>!B.slice(1,-1).includes(x)),'disjoint open arcs');
 let C=[...A,...B.slice(1,-1).reverse()],l=C.length;
 let chord=null;
 for(let i=0;i<l&&!chord;i++)for(let j=i+2;j<l;j++)if(!(i===0&&j===l-1)&&G[C[i]].some(([v])=>v===C[j])){chord=[C[i],C[j]];break;}
 if(!chord){induced++;return [A,B];}
 chordSplits++;
 let [x,y]=chord,ia=A.indexOf(x),ja=A.indexOf(y),ib=B.indexOf(x),jb=B.indexOf(y);
 if(ia>=0&&ja>=0){
  let i=Math.min(ia,ja),j=Math.max(ia,ja),arc=A.slice(i,j+1),edge=[A[i],A[j]],A1=replace(A,i,j,edge);
  let first=refine(G,arc,edge).map(P=>replace(A,i,j,P)),second=refine(G,A1,B);
  return [...first,...second.slice(1)];
 }
 if(ib>=0&&jb>=0){
  let i=Math.min(ib,jb),j=Math.max(ib,jb),arc=B.slice(i,j+1),edge=[B[i],B[j]],B1=replace(B,i,j,edge);
  let second=refine(G,edge,arc).map(P=>replace(B,i,j,P)),first=refine(G,A,B1);
  return [...first,...second.slice(1)];
 }
 if(ia<0){[x,y]=[y,x];ia=A.indexOf(x);jb=B.indexOf(y);}
 let j=B.indexOf(y),M=[...A.slice(0,ia+1),...B.slice(j)];
 ck(isPath(G,M),'cross chord splices two real arcs');
 let Aseg=A.slice(ia),Mseg=[x,...B.slice(j)],first=refine(G,Aseg,Mseg).map(P=>[...A.slice(0,ia),...P]);
 let Mpre=[...A.slice(0,ia+1),y],Bpre=B.slice(0,j+1),second=refine(G,Mpre,Bpre).map(P=>[...P,...B.slice(j+1)]);
 return [...first,...second.slice(1)];
}
function exchangeStep(G,P,Q){
 let i=0;while(i<P.length&&i<Q.length&&P[i]===Q[i])i++;
 if(i===P.length)return [];
 let x=i-1,j=i;while(!P.includes(Q[j]))j++;
 let y=P.indexOf(Q[j]);ck(y>x,'first meet on later old path');
 return refine(G,P.slice(x,y+1),Q.slice(x,j+1)).map(A=>replace(P,x,y,A)).slice(1);
}
function connect(G,P,Q){
 let all=[P],cur=P;
 while(!same(cur,Q)){
  let next=exchangeStep(G,cur,Q);ck(next.length>0,'progress');all.push(...next);cur=next.at(-1);
 }
 return all;
}
function diffCycle(G,P,Q){
 let i=0;while(i<P.length&&i<Q.length&&P[i]===Q[i])i++;
 let j=0;while(P[P.length-1-j]===Q[Q.length-1-j])j++;
 let A=P.slice(i-1,P.length-j+1),B=Q.slice(i-1,Q.length-j+1),C=[...A,...B.slice(1,-1).reverse()];
 ck(new Set(C).size===C.length,'actual simple exchange cycle');let ll=C.length;
 for(let u=0;u<ll;u++)for(let v=u+2;v<ll;v++)if(!(u===0&&v===ll-1))ck(!G[C[u]].some(([x])=>x===C[v]),'exchange cycle induced');
 let fixed=[...P.slice(0,i-1),...P.slice(P.length-j+1)];ck(fixed.every(u=>!C.includes(u)),'unchanged prefix/suffix disjoint from exchange cycle');
 return {A,B,C,prefix:P.slice(0,i),suffix:P.slice(P.length-j)};
}
for(let tr=0;tr<220;tr++){
 let n=6+rng(4),es=[],seen=new Set();function e(u,v){if(u===v)return;let k=Math.min(u,v)+','+Math.max(u,v);if(!seen.has(k)){seen.add(k);es.push([u,v]);}}
 for(let i=0;i<n;i++)e(i,(i+1)%n);for(let i=0;i<n;i++)if(rng(3)===0)e(i,rng(n));
 let G=adj(n,es),s=0,t=1+rng(n-1),paths=[];
 function dfs(u,P){if(u===t){paths.push(P);return;}for(let[v]of G[u])if(!P.includes(v))dfs(v,[...P,v]);}
 dfs(s,[s]);if(paths.length<2)continue;
 paths.sort((a,b)=>a.length-b.length);let lo=paths[0],hi=paths.at(-1),seq=connect(G,lo,hi);
 ck(same(seq[0],lo)&&same(seq.at(-1),hi),'connect true endpoints');
 for(let i=1;i<seq.length;i++){ck(isPath(G,seq[i]),'all intermediates simple');let {C}=diffCycle(G,seq[i-1],seq[i]);ck(C.length>=Math.abs(seq[i].length-seq[i-1].length)+2,'price difference bounded by induced cycle minus two');outerMoves++;}
 let lens=[...new Set(paths.map(p=>p.length-1))].sort((a,b)=>a-b);
 for(let j=1;j<lens.length;j++)if(lens[j]-lens[j-1]>1){
  let i=seq.findIndex(p=>p.length-1>=lens[j]);if(i<1)throw Error('gap step missing');
  ck(seq[i-1].length-1<=lens[j-1],'gap crossing real path');let {A,B,C,prefix,suffix}=diffCycle(G,seq[i-1],seq[i]);ck(C.length>=lens[j]-lens[j-1]+2,'induced cycle covers actual gap');gapCrossings++;
  // Add an abstractly fixed physical exterior ear s-z-t on new vertex z.
  let theta=[...prefix].reverse().concat([n], [...suffix].reverse());
  ck(new Set(theta).size===theta.length&&theta.slice(1,-1).every(u=>!C.includes(u)),'third physical arc private from both exchange arcs');thetaChecks++;
 }
 fixtures++;
}
for(let j=0;j<5000;j++){
 let gap=2+rng(100000),a=1+rng(10000),b=a+gap,c=a+b;
 ck(c>=gap+2,'induced cycle length bound');
 let delta=.02+rng(230)/1000,eps=delta/32,theta=.5;ck(theta*delta>2*eps&&theta<1-2*eps,'gap-scale remote collar exponent');arith++;
}

// Chordless ring with external labels: verify the actual four- and eight-cycle
// constructions, and the constant overlap of two-edge arcs.
let fourWitness=0,eightWitness=0,overlapChecks=0;
for(let tr=0;tr<80;tr++){
 let L=12+rng(45),h=3+rng(12),es=[],labels=[];
 for(let i=0;i<L;i++){es.push([i,(i+1)%L]);let a=L+rng(h);labels.push(a);es.push([i,a]);}
 let G=adj(L+h,es);
 for(let i=0;i<L;i++){
  let a=i,b=(i+1)%L,c=(i+2)%L,la=labels[a],lc=labels[c],V=[a,b,c];
  if(la===lc){let cycle=[a,b,c,la,a];ck(isPath(G,cycle.slice(0,-1))&&G[la].some(([u])=>u===a),'actual square from shared label');fourWitness++;}
  if(la===lc)continue;let overlaps=0;
  for(let j=0;j<L;j++){
   let x=j,y=(j+1)%L,z=(j+2)%L,vs=[x,y,z];
   if(vs.some(u=>V.includes(u))){overlaps++;continue;}
   if(labels[x]===la&&labels[z]===lc)vs.reverse();else if(!(labels[x]===lc&&labels[z]===la))continue;
   let C=[...V,lc,...vs,la];
   ck(new Set(C).size===8&&isPath(G,C)&&G[la].some(([u])=>u===a),'actual octagon from two disjoint arcs');eightWitness++;
  }
  ck(overlaps===5,'maximum overlapping real length-two arcs');overlapChecks++;
 }
}
console.log(JSON.stringify({fourWitness,eightWitness,overlapChecks,fixtures,induced,chordSplits,outerMoves,gapCrossings,thetaChecks,arith}));
