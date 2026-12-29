/* Pass 408 finite controls: C4 fundamental components, incidence metric, forest tokens. */
"use strict";
let seed=0x408beef;function r(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n;}
function ok(v,m){if(!v)throw Error(m);}
function hit(L,C){let p=4n;while(p<L)p*=2n;let u=2n*L-C;return p<=(u>L?u:L);}
function p2(n){let d=1;while(d<n)d*=2;return d;}
let out={bipartiteBalls:0,c4BasisNo6Balls:0,c4BasisEdges:0,blockFixtures:0,pairMetricCases:0,pairMetricAvoiding:0,spacedTupleChecks:0,forestTrees:0,forestTokens:0,goodPairs:0,forbiddenPairs:0,forestLedgerChecks:0};
function graph(n){return Array.from({length:n},()=>new Set());}
function add(G,a,b){if(a!==b){G[a].add(b);G[b].add(a);}}
function edgeCount(G,S){let e=0;for(let u of S)for(let v of G[u])if(S.has(v))e++;return e/2;}
function has6(G,S){
 const V=[...S];for(let a of V){let path=[a],seen=new Set([a]);function dfs(u){if(path.length===6)return G[u].has(a);for(let v of G[u])if(v>a&&S.has(v)&&!seen.has(v)){seen.add(v);path.push(v);if(dfs(v))return true;path.pop();seen.delete(v);}return false;}if(dfs(a))return true;}
 return false;
}
function bfs(G,start,R){let d=new Map([[start,0]]),par=new Map([[start,-1]]),q=[start];for(let i=0;i<q.length;i++){let u=q[i];if(d.get(u)>=R)continue;for(let v of G[u])if(!d.has(v)){d.set(v,d.get(u)+1);par.set(v,u);q.push(v);}}return {d,par,S:new Set(q)};}
function fundLen(a,b,d,par){let X=d.get(a),Y=d.get(b),z=1;while(X>Y){a=par.get(a);X--;z++;}while(Y>X){b=par.get(b);Y--;z++;}while(a!==b){a=par.get(a);b=par.get(b);z+=2;}return z;}
for(let i=0;i<4500;i++){
 let a=2+r(9),b=2+r(10),n=a+b,G=graph(n);
 for(let j=0;j<2*n+r(3*n);j++)add(G,r(a),a+r(b));
 let {d,par,S}=bfs(G,r(n),1+r(5));out.bipartiteBalls++;
 let all=true;for(let u of S)for(let v of G[u])if(v>u&&S.has(v)&&par.get(v)!==u&&par.get(u)!==v&&fundLen(u,v,d,par)!==4)all=false;
 if(all&&!has6(G,S)){ok(edgeCount(G,S)<=2*(S.size-1),"C4-basis edge bound");out.c4BasisNo6Balls++;out.c4BasisEdges+=edgeCount(G,S);}
}
for(let i=0;i<600;i++){
 let G=graph(1);for(let j=0;j<1+r(10);j++){
  let anchor=r(G.length),n=2+r(10),u=G.length;G.push(new Set());
  for(let t=0;t<n;t++){let v=G.length;G.push(new Set());add(G,anchor,v);add(G,u,v);}
  if(r(2)){let a=G.length;G.push(new Set());add(G,r(G.length-1),a);}
 }
 let S=new Set(G.keys());ok(edgeCount(G,S)<=2*(S.size-1),"K2n block fixture");out.blockFixtures++;
}
for(let i=0;i<22000;i++){
 let X=1+r(40),P=1+r(30),Z=BigInt(3*X+1+2*P),J=(Z-1n)/2n,D=BigInt(p2(Number(64n*Z)+1)),j=BigInt(1+r(Math.floor((3*X-1)/2))),A=D+j;
 let a=4n*Z+1n+BigInt(r(Number(D/4n-4n*Z))),W;
 if(r(2))W=a+BigInt(r(Number(2n*Z)+1))-Z;else W=D*(1n<<BigInt(r(70)));
 if(W<2n)W=2n;
 let Ls=W+a,Ll=W+A-a;out.pairMetricCases++;
 if(hit(Ls,Z)||hit(Ll,Z))continue;
 ok(Ll>D&&Ll<=D+J,"spaced high-cycle contact ordinary shell");
 let dif=W-a;ok(dif<=Z&&dif>=-Z,"single-label pair metric");out.pairMetricAvoiding++;
}
for(let i=0;i<12000;i++){
 let Z=1+r(100),a=4*Z+1+r(100*Z),b=4*Z+1+r(100*Z),w1=1+r(a),w2=a-w1+r(2*Z+1)-Z,w3=b-w2+r(2*Z+1)-Z;
 if(w2>=1&&w3>=1&&Math.abs(w1+w3-a-b)<=Z){ok(2*w2<=3*Z,"middle priced spoke");out.spacedTupleChecks++;}
}
// A forest component with full cubic degrees off at most two deficient marks.
// Token leaves are actual external incidences; forbidden pairs are a matching on adjacent forest vertices.
for(let run=0;run<2200;run++){
 let n=1+r(100),T=graph(n);
 for(let v=1;v<n;v++){let a;do{a=r(v);}while(T[a].size>=3);add(T,v,a);}
 let tokenAt=[],aug=T.map(x=>new Set(x)),def=Array(n).fill(0);
 for(let i=0;i<r(3);i++){let u=r(n),cap=3-T[u].size;def[u]=r(cap+1);}
 for(let u=0;u<n;u++)for(let j=0;j<3-T[u].size-def[u];j++){let x=aug.length;aug.push(new Set());add(aug,u,x);tokenAt[x]=u;}
 let tokens=[...aug.keys()].filter(x=>x>=n),m=tokens.length,forb=new Map();
 for(let x of tokens){if(forb.has(x))continue;let B=tokens.filter(y=>y!==x&&!forb.has(y)&&T[tokenAt[x]].has(tokenAt[y]));if(B.length&&r(2)){let y=B[r(B.length)];forb.set(x,y);forb.set(y,x);}}
 out.forestTrees++;out.forestTokens+=m;out.forbiddenPairs+=forb.size/2;
 ok(m===n+2-def.reduce((a,b)=>a+b,0),"forest external incidence");
 if(aug.length===1){ok(m<=2,"tiny forest");continue;}
 // Subdivide one edge for a binary root, then discard subtrees of 3-4 tokens.
 let u=aug.findIndex(x=>x.size>0),v=[...aug[u]][0],root=aug.length;aug.push(new Set());aug[u].delete(v);aug[v].delete(u);add(aug,u,root);add(aug,v,root);
 let alive=new Set(aug.keys()),tok=new Set(tokens),used=new Set(),p=0,long=0;
 for(;;){
  if(!alive.has(root))break;let q=[root],par=new Map([[root,-1]]),size=new Map(),child=new Map();
  for(let j=0;j<q.length;j++){let a=q[j],kids=[];for(let b of aug[a])if(alive.has(b)&&b!==par.get(a)){ok(!par.has(b),"tree");par.set(b,a);q.push(b);kids.push(b);}child.set(a,kids);}
  let cut=-1;
  for(let j=q.length-1;j>=0;j--){let a=q[j],count=tok.has(a)?1:0;for(let b of child.get(a))count+=size.get(b);size.set(a,count);if(cut<0&&count>=3)cut=a;}
  if(cut<0)break;let sub=[cut],leaves=[];for(let j=0;j<sub.length;j++){let a=sub[j];if(tok.has(a))leaves.push(a);sub.push(...child.get(a));}
  ok(leaves.length>=3&&leaves.length<=4,"bounded token group");
  let a=leaves[0],b=leaves.find(y=>y!==a&&forb.get(a)!==y);ok(b!==undefined,"allowed pair");
  let prev=new Map([[a,-1]]),path=[a];for(let j=0;j<path.length&&!prev.has(b);j++){let x=path[j];for(let y of aug[x])if(alive.has(y)&&!prev.has(y)){prev.set(y,x);path.push(y);}}
  let L=0;for(let x=b;x!==-1;x=prev.get(x)){if(x<n){ok(!used.has(x),"private forest vertex");used.add(x);L++;}}
  if(L>=8)long++;p++;
  for(let x of sub)alive.delete(x);
 }
 ok(4*p+2>=m,"pair count");ok(long*8<=n,"long cost");out.goodPairs+=p;
 let d=def.reduce((a,b)=>a+b,0);ok(4*p>=n-d,"forest order charge");out.forestLedgerChecks++;
}
console.log(JSON.stringify(out,null,2));
