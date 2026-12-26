// Independent finite topology controls for ordinary 2-foot shore comparisons.
let seed=191;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function pop(m){let n=0;while(m){m&=m-1;n++}return n}function bits(m){let a=[];while(m){let z=m&-m;a.push(31-Math.clz32(z));m^=z}return a}
function flood(g,M){let s=M&-M,Q=s;while(Q){let z=Q&-Q,v=31-Math.clz32(z);Q^=z;let u=g[v]&M&~s;s|=u;Q|=u}return s}
function maxPath(g,a,b,allowed){let best=0;function dfs(v,S,d){if(v===b){best=Math.max(best,d);return}for(let w of bits(g[v]&allowed&~S))dfs(w,S|(1<<w),d+1)}dfs(a,1<<a,0);return best}
function circ(g){let best=0;for(let a=0;a<g.length;a++){function dfs(v,S,d){if(d>=3&&(g[v]&(1<<a)))best=Math.max(best,d);for(let w of bits(g[v]&~S&~((1<<(a+1))-1)))dfs(w,S|(1<<w),d+1)}dfs(a,1<<a,1)}return best}
function edge(g,u,v){g[u]|=1<<v;g[v]|=1<<u}
let stats={graphs:0,shores:0,ownPairCycles:0,disjointPairs:0,nestedPairs:0,strictIncreases:0,nontouchingShorePairs:0};
for(let z=0;z<700;z++){let n=5+rnd(6),g=Array(n).fill(0);for(let i=0;i<n;i++)edge(g,i,(i+1)%n);for(let k=0;k<rnd(n);k++){let a=rnd(n),b=rnd(n);if(a!==b)edge(g,a,b)}let all=(1<<n)-1,C=circ(g),sh=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){let poles=(1<<a)|(1<<b),left=all&~poles,parts=[];while(left){let S=flood(g,left);parts.push(S);left^=S}if(parts.length<2)continue;for(let S of parts){let w=maxPath(g,a,b,S|poles),T=all&~S&~poles,v=maxPath(g,a,b,T|poles);if(w+v>C)throw Error("physical shore cycle");stats.ownPairCycles++;stats.shores++;sh.push({S,poles,a,b,w})}}
for(let x of sh)for(let y of sh)if(x!==y){if(!(x.S&y.S)&&!(x.S&y.poles)&&!(y.S&x.poles)){if(x.w+y.w>C)throw Error("two disjoint ordinary shores");stats.disjointPairs++;if(!(x.poles&y.poles))stats.nontouchingShorePairs++}
if((x.S|(x.poles))===((x.S|x.poles)|(y.S|y.poles))&&!(x.poles&y.S)&&x.S!==y.S){stats.nestedPairs++;if(x.poles!==y.poles){if(x.w<y.w+1)throw Error("nested path growth");stats.strictIncreases++}}}
stats.graphs++}
console.log(JSON.stringify(stats,null,2));