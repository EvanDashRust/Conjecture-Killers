// Pass839: exact finite powered strip controls.
const ck=(x,s)=>{if(!x)throw Error(s)},pow=x=>x>=4&&(x&(x-1))===0;
let checks=0,blocks=0,endpointChecks=0,recursiveChecks=0;
function good(a){for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)if(pow(a[i]+a[j]+2*(j-i)))return false;return true}
function audit(a,M,scale=0){if(!a.length)return;
 let n=a.length,L=new Set(),R=new Set(),c=0,h=0;
 for(let i=0;i<n;i++){let p=a[i];if(p>M){h++;continue;}if(p===1)c++;let l=2*i-p,r=2*i+p-4*M;ck(!L.has(l)&&!R.has(r),"distinct");L.add(l);R.add(r);}
 for(let l of L)ck(!R.has(l),"disjoint endpoint sets");
 ck(2*c<=n+2*M-1&&2*(n-h-c)<=n+2*M-2,"parity count");
 ck(Math.abs(2*c-n)<=2*h+2*M,"imbalance");
 let non1=0,ss=[],bad=0;for(let i=0;i<n;i++){if(i&&a[i]!==1&&a[i-1]!==1){ss.push([]);bad++;}if(!ss.length)ss.push([]);if(a[i]!==1){ss.at(-1).push(a[i]/2);non1++}}
 ck(bad<=2*h+2*M-1&&ss.length<=2*h+2*M,"alternating block bill");ck(non1===n-c,"size");
 for(let b of ss){ck(good(b),"rescaled actual constraints");blocks++;}
 endpointChecks+=L.size+R.size;checks++;
 if(scale<3)for(let b of ss)if(b.length){recursiveChecks++;audit(b,Math.max(1,M/2),scale+1)}
}
let results=[];for(let k=1;k<=5;k++){
 let M=1<<(k-1),P=Array.from({length:k},(_,j)=>1<<j),best=[],nodes=0,cutoff=2*M+1;
 let forbid=Array.from({length:cutoff},(_,d)=>P.map(p=>P.map(q=>pow(p+q+2*d))));
 function dfs(a){nodes++;if(a.length>best.length)best=a.map(i=>P[i]);if(k<=4||nodes%1024===0){let seq=a.map(i=>P[i]);for(let T of P)audit(seq,T)}
  ck(a.length<cutoff,"unexpected long sequence");
  for(let j=0;j<k;j++){let pass=true;for(let i=0;i<a.length;i++)if(forbid[a.length-i][j][a[i]]){pass=false;break}if(pass){a.push(j);dfs(a);a.pop()}}
 }
 dfs([]);results.push({k,nodes,max:best.length,example:best});
}
console.log(JSON.stringify({results,checks,endpointChecks,alternatingBlocks:blocks,recursiveChecks}));
function nextPow(x){if(x<=1n)return 1n;return 1n<<BigInt((x-1n).toString(2).length)}
let explicit=[];for(let A of [1n,2n,3n,5n]){
 let k=Number(2n*A+1n),E=1n<<BigInt(k+3),F=1n,Ms=[],Fs=[];
 for(let j=k-1;j>=0;j--){Fs[j]=F;Ms[j]=nextPow(2n*BigInt(k)*A*F*E);F*=2n*Ms[j]}
 let n0=2n*Ms[0]*Fs[0]*E,S=1n;for(let j=0;j<k;j++)S=S>Ms[j]*(1n<<BigInt(j))?S:Ms[j]*(1n<<BigInt(j));
 for(let j=0;j<k;j++){ck(2n*BigInt(k)*A*Fs[j]*E<=Ms[j]*(1n<<BigInt(j)),"threshold inequalities");ck(S>=Ms[j]*(1n<<BigInt(j)),"cutoff")}
 ck(n0>=2n*Ms[0]*Fs[0]*E,"initial block error");
 explicit.push({A:Number(A),k,log2Cutoff:S.toString(2).length-1,log2LengthCeiling:n0.toString(2).length});
}
console.log(JSON.stringify({explicit}));

// Pair-only mixed-order countercontrol: full periodic matching, bounded powers.
let periodicPairs=0;let b=i=>4*Math.floor(i/4)+[0,2,3,1][i%4],p=i=>[2,2,2,1][i%4];
for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){let dy=b(j)-b(i),d=j-i;ck(!pow(p(i)+p(j)+d+Math.abs(dy)),"within period");if(dy<0)ck(d-dy===p(i)+p(j),"zero reversal");periodicPairs++}
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
 let offset=p(i)+p(j)+(j-i)+(b(j)-b(i));ck((offset%8+8)%8!==0,"all distinct-period dyadics >=8 excluded");ck(offset+8>=4&&!pow(offset+8),"first next period");periodicPairs++;
}
function witness(m){let G=Array.from({length:2*m},()=>new Set());function edge(a,b){G[a].add(b);G[b].add(a)}for(let i=0;i<2*m-1;i++)if(i!==m-1)edge(i,i+1);for(let i=0;i<m;i++){let j=2*m-1-b(i);if(p(i)===1)edge(i,j);else{let w=G.length;G.push(new Set());edge(i,w);edge(w,j)}}return G}
let G=witness(8),C=[1,2,3,4,5,20,9,8,21,6,7,10,11,12,13,17];ck(C.length===16&&new Set(C).size===16&&C.every((v,i)=>G[v].has(C[(i+1)%16])),"actual four-ear 16-cycle");
console.log(JSON.stringify({periodicPairs,actualFourEarCycle:C}));
