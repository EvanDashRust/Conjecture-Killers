// Pass 311 finite controls. Run with Node, or use a JS host.
"use strict";
function assert(x,m){if(!x)throw Error(m)}
function graph(n){const A=Array.from({length:n},()=>[]);return {A,edge(u,v){A[u].push(v);A[v].push(u)}}}
function costs(A,s,t){if(s===t)return new Set([0]);let out=new Set;function dfs(u,vis,d){if(u===t){out.add(d);return;}for(const v of A[u])if(!(vis&(1n<<BigInt(v))))dfs(v,vis|(1n<<BigInt(v)),d+1)}dfs(s,1n<<BigInt(s),0);return out}
let ans={blocks:0,variableTurns:0,entryChecks:0,exactTurnControls:0,exactTurnFailures:0,modularChecks:0,twoPoleCases:0,expandedRoutes:0};
function entryTest(B){ans.blocks++;const n=B.length;let M=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>costs(B,i,j).size));for(let p=0;p<n;p++)for(let q=p+1;q<n;q++){const {A,edge}=graph(n+6);for(let u=0;u<n;u++)for(const v of B[u])if(u<v)edge(u,v);edge(p,n);edge(n,n+1);edge(n,n+2);edge(q,n+3);edge(n+3,n+4);edge(n+3,n+5);const d1=n+1,d2=n+4;const varTurn=M[p][q]>1;if(varTurn)ans.variableTurns++;else ans.exactTurnControls++;let failed=false;for(let x=0;x<A.length;x++){let good=false;
if(x<n)good=(M[x][p]>1&&costs(A,x,d1).size>1)||(M[x][q]>1&&costs(A,x,d2).size>1);else if(x<n+3)good=costs(A,x,d2).size>1;else good=costs(A,x,d1).size>1;if(varTurn){ans.entryChecks++;assert(good,"entry coverage");}else if(!good)failed=true;}
if(!varTurn&&failed)ans.exactTurnFailures++;}}
// Bare cycles and theta graphs (no duplicate direct edges), plus small 2-connected graphs.
for(let n=3;n<=10;n++){const {A,edge}=graph(n);for(let i=0;i<n;i++)edge(i,(i+1)%n);entryTest(A)}
for(let a=1;a<=5;a++)for(let b=1;b<=5;b++)for(let c=1;c<=5;c++){const ls=[a,b,c];if(ls.filter(x=>x===1).length>1||ls[0]>ls[1]||ls[1]>ls[2])continue;const {A,edge}=graph(a+b+c-1);let nx=2;for(const l of ls){let u=0;for(let j=1;j<l;j++){edge(u,nx);u=nx++;}edge(u,1)}entryTest(A)}
let rng=0x351fac;function rand(){rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng/4294967296}function ri(n){return Math.floor(rand()*n)}
function conn(A,skip){let s=A.findIndex((_,i)=>i!==skip),seen=new Set([s]),todo=[s];while(todo.length){for(const v of A[todo.pop()])if(v!==skip&&!seen.has(v)){seen.add(v);todo.push(v)}}return seen.size===A.length-1}
for(let t=0;t<100;t++){let n=4+ri(4),{A,edge}=graph(n);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand()<.42)edge(i,j);if(A.every((_,i)=>conn(A,i)))entryTest(A)}
for(let g=1;g<=600;g++){let q=1;while(g%(q*2)===0)q*=2;let r=1%g;for(let i=0;i<32;i++)r=2*r%g;let cyc=new Set;while(!cyc.has(r)){cyc.add(r);r=2*r%g;}for(let j=0;j<=14;j++){let c=2**j;assert(cyc.has(2*c%g)===(2*c%q===0),"recurrent dyadic residues");ans.modularChecks++;}}
// Subdivide a random outer edge into a private theta-like two-pole piece with
// route lengths 2 and 3. For each fixed outer root pair, find a route through
// the chosen outer edge, and verify two private traversals expand simply.
for(let t=0;t<240;t++){const n=4+ri(4),{A,edge}=graph(n);for(let i=0;i<n;i++)edge(i,(i+1)%n);for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(!(i===0&&j===n-1)&&rand()<.28)edge(i,j);
const u=ri(n),v=A[u][ri(A[u].length)];for(let s=0;s<n;s++)for(let r=s+1;r<n;r++){let path=null;function dfs(x,vis,P,hit){if(path)return;if(x===r){if(hit)path=P.slice();return;}for(const y of A[x])if(!vis.has(y)){vis.add(y);P.push(y);dfs(y,vis,P,hit||(x===u&&y===v)||(x===v&&y===u));P.pop();vis.delete(y);}}dfs(s,new Set([s]),[s],false);assert(path,"outer edge route");const at=path.findIndex((x,i)=>i+1<path.length&&((x===u&&path[i+1]===v)||(x===v&&path[i+1]===u)));assert(at>=0,"private piece position");for(const ins of [[n],[n+1,n+2]]){const pp=path.slice(0,at+1).concat(ins,path.slice(at+1));assert(new Set(pp).size===pp.length&&pp[0]===s&&pp.at(-1)===r,"expanded simple path");ans.expandedRoutes++;}ans.twoPoleCases++;}}
console.log(JSON.stringify(ans,null,2));
