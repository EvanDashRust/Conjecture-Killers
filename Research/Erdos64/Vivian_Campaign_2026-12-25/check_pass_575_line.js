// Geometric line control for the alternating implication walk bound.
let seed=5755;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
let totals={instances:0,unsat:0,walks:0,witnessEdges:0,largestRatio:0};
for(let rep=0;rep<600;rep++){let D=4*(2**(rep%5)),n=4+rnd(Math.min(35,3*D)),xs=[];while(xs.length<n){let x=rnd(4*D+1);if(!xs.includes(x))xs.push(x);}xs.sort((a,b)=>a-b);
 let A=Array.from({length:2*n},()=>[]);function edge(i,j,s,a,b){A[2*i+a].push({v:2*j+b,s});}
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let s=D-(xs[j]-xs[i]);if(s<0||s>2)continue;if(s===0){edge(i,j,s,0,1);edge(j,i,s,0,1);}else if(s===2){edge(i,j,s,1,0);edge(j,i,s,1,0);}else for(let b=0;b<=1;b++){edge(i,j,s,b,b);edge(j,i,s,b,b);}}
 function path(s,t){let pred=Array(2*n).fill(null),Q=[s];pred[s]={u:s,s:0};for(let u of Q)for(let e of A[u])if(pred[e.v]===null){pred[e.v]={u,s:e.s};Q.push(e.v);}if(pred[t]===null)return null;let out=[];for(let v=t;v!==s;v=pred[v].u)out.push({u:pred[v].u,v,s:pred[v].s});return out.reverse();}
 totals.instances++;for(let i=0;i<n;i++){let P=path(2*i,2*i+1),Q=path(2*i+1,2*i);if(P&&Q){totals.unsat++;for(let W of [P,Q]){let shiftSum=0,signedD=0,signedS=0,n1=0;for(let {u,v,s}of W){let a=xs[u>>1],b=xs[v>>1],sgn=Math.sign(b-a);if(Math.abs(b-a)!==D-s)throw Error("not line witness");shiftSum+=s;signedD+=sgn*D;signedS+=sgn*s;if(s===1)n1++;}
 let starts=W[0].u&1;if(n1%2||W.length%2!==1||shiftSum!==W.length+(starts?1:-1)||signedD!==signedS||Math.abs(signedD)<D||D>shiftSum)throw Error("line obstruction");totals.walks++;totals.witnessEdges+=W.length;totals.largestRatio=Math.max(totals.largestRatio,D/W.length);}if(D>2*n-2)throw Error("short contradiction");break;}}
}
console.log(JSON.stringify(totals));