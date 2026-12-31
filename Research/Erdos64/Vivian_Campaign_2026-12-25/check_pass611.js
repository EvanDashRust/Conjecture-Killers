// Pass 611: synthetic boundary/pruning controls, explicit integer cutoffs and rung correction.
function pop(x){let c=0;while(x){x&=x-1;c++}return c}
function is2deg(A){let S=(1<<A.length)-1;while(S){let found=false;for(let i=0;i<A.length;i++)if((S>>i)&1&&pop(A[i]&S)<=2){S^=1<<i;found=true;break}if(!found)return false}return true}
function components(A,S){let c=0;while(S){c++;let seen=S&-S,todo=seen;while(todo){let bit=todo&-todo;todo^=bit;let v=31-Math.clz32(bit),newbits=A[v]&S&~seen;seen|=newbits;todo|=newbits}S&=~seen}return c}
let count=0;
for(let n=1;n<=5;n++){let edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);for(let m=0;m<1<<edges.length;m++){let A=Array(n).fill(0);edges.forEach(([i,j],k)=>{if(m&(1<<k)){A[i]|=1<<j;A[j]|=1<<i}});if(!is2deg(A))continue;for(let S=1;S<1<<n;S++){let ok=true;for(let i=0;i<n;i++)if(!(S&(1<<i))&&pop(A[i])<3){ok=false;break}if(!ok)continue;const W=((1<<n)-1)^S;if(components(A,W)>2*pop(S))throw Error("piece bound");count++}}}
let prune=0,pruneMarked=0;
for(let mode of [0,1]){let max=mode===0?4:5;for(let w=1;w<=max;w++){let c=mode===0?2:1,n=w+c,edges=[];for(let i=0;i<w;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);for(let m=0;m<1<<edges.length;m++){let A=Array(n).fill(0);edges.forEach(([i,j],k)=>{if(m&(1<<k)){A[i]|=1<<j;A[j]|=1<<i}});let low=0,ok=true;for(let i=0;i<w;i++){let d=pop(A[i]);if(d<2){ok=false;break}if(d===2)low++;}if(!ok||low>mode)continue;let S=(1<<n)-1,changed=true;while(changed){changed=false;for(let i=0;i<n;i++)if((S&(1<<i))&&pop(A[i]&S)<2){S^=1<<i;changed=true;}}if(!S)throw Error("empty");let b=0;for(let i=0;i<n;i++)if(S&(1<<i)){let d=pop(A[i]&S);if(d<2)throw Error("degree");if(d===2)b++;}if(b>2)throw Error("bivalent");if(mode===0)prune++;else pruneMarked++;}}}
let arithmetic=0;for(let P=9;P<=2000;P++){let T=P*P+8*P+22,gMax=Math.floor((P*P+8*P+7)/2);if(2*gMax+15>T||gMax<P)throw Error("T");arithmetic++;}
console.log(JSON.stringify({componentChecks:count,twoContactPrunings:prune,oneContactOneMarkPrunings:pruneMarked,arithmetic}));
let P=1600n,X=3n**(P+1n),A=1n+4n*X*(1n+3n*X),T=P*P+8n*P+22n,B=1n+4n*X*(1n+20n*T*X);let oldP=1681n,oldA=(9n*oldP+20n)**(3n*oldP+6n),oldB=(3n*oldP+20n)**(2n*oldP+10n);
for(const [name,v] of [["A",A],["2A-1",2n*A-1n],["B",B],["2B-1",2n*B-1n],["old_A",oldA],["old_B",oldB]])console.log(JSON.stringify({name,digits:v.toString().length,leading:v.toString().slice(0,12)}));
const q=[0,5,6,7,8,9,1,4,2,3],n=q.length;
function comps(S){let P=[],Q=[],par=Array.from({length:n},(_,i)=>i);for(let i=0;i<n;i++)if((S>>i)&1)P.push(i);for(let i of q)if((S>>i)&1)Q.push(i);function find(x){while(par[x]!==x)x=par[x];return x}function join(a,b){par[find(a)]=find(b)}for(let i=0;i<Q.length;i+=2)join(Q[i],Q[i+1]);for(let i=1;i<P.length;i+=2)join(P[i],P[(i+1)%P.length]);return new Set(P.map(find)).size}
let stats={};for(let S=1;S<1<<n;S++){let k=pop(S);if(k%2)continue;let removed=n-k,c=comps(S);stats[removed]??={};stats[removed][c]=(stats[removed][c]||0)+1;}
if(stats[2][1]||stats[2][2]!==36||stats[2][3]!==6||stats[2][4]!==3)throw Error("deletion replay");
console.log(JSON.stringify(stats));
