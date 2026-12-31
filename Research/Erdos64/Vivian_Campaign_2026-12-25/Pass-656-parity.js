(()=>{
// Pass 656 local parity configurations: all identifications of two complements
// of a shared length-three path. Max subcubic; forbid dyadic simple cycles.
function forbidden(A){let n=A.length;for(let s=0;s<n;s++){function dfs(v,seen,len){for(let w of A[v]){if(w===s&&(len===4||len===8||len===16))return true;if(w>s&&!(seen>>w&1)&&dfs(w,seen|(1<<w),len+1))return true}return false}if(dfs(s,1<<s,1))return true}return false}
function analyze(l,m){
 let p=[0,1,2,3],a=[0,...Array.from({length:l-4},(_,i)=>4+i),3],n=l;let stats={lengths:[l,m],cases:0,valid:0,patterns:{},examples:{}};
 function rec(b,next){
  if(b.length===m-3){let B=[...b,3];if(B.join(",")===a.join(","))return;let A=Array.from({length:next},()=>new Set());function add(P){for(let i=0;i+1<P.length;i++){A[P[i]].add(P[i+1]);A[P[i+1]].add(P[i])}}
   add(p);add(a);add(B);stats.cases++;if(A.some(S=>S.size>3)||forbidden(A))return;stats.valid++;
   let x=(a[1]===B[1]?1:0)+(a.at(-2)===B.at(-2)?2:0),key=["oppositeBoth","shareLeftOnly","shareRightOnly","shareBoth"][x];stats.patterns[key]=(stats.patterns[key]||0)+1;(stats.examples[key]??=[]).push(B);return
  }
  for(let y=4;y<=next;y++)if(!b.includes(y)){rec([...b,y],y===next?next+1:next)}
 }rec([0],n);return stats
}
let results=[];for(let l=5;l<=7;l++)for(let m=l;m<=7;m++)results.push(analyze(l,m));
console.log(JSON.stringify(results));

})();
(()=>{
let m=7,A=Array.from({length:m},()=>new Set()),p=[0,1,2,3,6,5,4,0];for(let i=0;i<p.length-1;i++){A[p[i]].add(p[i+1]);A[p[i+1]].add(p[i])}
let max=1,vis=0,ex=[];
function cyc(u,v,l){function rec(x,k,seen){if(x===v)return k===0;if(k<=0)return false;for(let y of A[x])if(!(seen>>y&1)&&rec(y,k-1,seen|(1<<y)))return true;return false}return rec(u,l,1<<u)}
function add(u,v){if(A[u].size>=3||A[v].size>=3||[3,7,15].some(l=>l<A.length&&cyc(u,v,l)))return false;A[u].add(v);A[v].add(u);return true}
function rec(list){vis++;if(list.length>max){max=list.length;ex=list.slice()}if(max===4)return;
 function gen(path){let x=path.at(-1);if(x===3){if(path.length===5){let s=path.join(",");if(!list.includes(s))rec([...list,s]);}return}if(path.length>=5)return;
 let n=A.length;for(let y=3;y<=n;y++)if(y!==3||path.length===4){if(path.includes(y))continue;if(y===n)A.push(new Set());let had=A[x].has(y);if(had||add(x,y)){gen([...path,y]);if(!had){A[x].delete(y);A[y].delete(x)}}if(y===n)A.pop();if(max===4)return}
 }gen([0])
}
rec(["0,4,5,6,3"]);console.log(JSON.stringify({max,vis,ex}));

})();
