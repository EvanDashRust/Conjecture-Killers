// Physical controls of radius-three local B/A/mark classification.
function graph(n){return Array.from({length:n},()=>new Set())}
function edge(g,a,b){if(a===b||g[a].has(b))throw Error('non-simple edge');g[a].add(b);g[b].add(a)}
function add(g){g.push(new Set());return g.length-1}
function attachMarks(g,A,rng){let p=A.slice();for(let i=p.length-1;i>0;i--){let j=rng(i+1);[p[i],p[j]]=[p[j],p[i]]}const M=[];for(let i=0;i<p.length;){let m=add(g);M.push(m);edge(g,m,p[i++]);if(i<p.length&&rng(2))edge(g,m,p[i++])}return M}
function witness(g,M){const marks=new Set(M);for(const len of [4,8])for(let s=0;s<g.length;s++){
  function dfs(v,p){if(p.length===len)return g[v].has(s);for(let w of g[v])if(w>=s&&!p.includes(w)&&dfs(w,[...p,w]))return true;return false}
  if(dfs(s,[s]))return 'cycle'+len
}for(const len of [2,6,14])for(let s of M){function dfs(v,p){if(p.length===len+1)return v!==s&&marks.has(v);for(let w of g[v])if(!p.includes(w)&&dfs(w,[...p,w]))return true;return false}if(dfs(s,[s]))return 'path'+len}return null}
let state=28064;function rng(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n}
let stats={};function test(g,M,kind){const w=witness(g,M);if(!w)throw Error('no local witness '+kind+' '+JSON.stringify(g.map(x=>[...x])));stats[kind+':'+w]=(stats[kind+':'+w]||0)+1}
// B components of size >=3 with all residual stars, randomized mark ownership.
for(let n=3;n<=14;n++)for(let cyc of [false,true])for(let t=0;t<30;t++){
 let g=graph(n),A=[];for(let i=0;i<n-1;i++)edge(g,i,i+1);if(cyc)edge(g,n-1,0);
 for(let i=0;i<n;i++)while(g[i].size<3){let a=add(g);A.push(a);edge(g,i,a)}
 test(g,attachMarks(g,A,rng),'B-'+(cyc?'cycle':'path'))
}
// Singleton B gadgets in arbitrary cubic configuration models subdivided
// by one or two A sites; loops need two A for simplicity.
for(let z=0;z<500;z++){
 let n=2+2*rng(7),g=graph(n),A=[],p=Array.from({length:3*n},(_,i)=>i);
 for(let i=p.length-1;i>0;i--){let j=rng(i+1);[p[i],p[j]]=[p[j],p[i]]}
 for(let i=0;i<p.length;i+=2){let x=Math.floor(p[i]/3),y=Math.floor(p[i+1]/3),a=add(g);A.push(a);edge(g,x,a);
 if(x===y||rng(2)){let b=add(g);A.push(b);edge(g,a,b);edge(g,b,y)}else edge(g,a,y)}
 test(g,attachMarks(g,A,rng),'B-singletons')
}
// Paired B gadgets with an arbitrary simple 2-regular A-link skeleton.
for(let z=0;z<500;z++){
 let n=4+2*rng(7),g=graph(n),A=[],p=Array.from({length:n},(_,i)=>i);for(let i=0;i<n;i+=2)edge(g,i,i+1);
 for(let i=n-1;i>0;i--){let j=rng(i+1);[p[i],p[j]]=[p[j],p[i]]}
 for(let i=0;i<n;i++){let a=add(g);A.push(a);edge(g,p[i],a);edge(g,p[(i+1)%n],a)}
 test(g,attachMarks(g,A,rng),'B-pairs')
}
console.log(JSON.stringify(stats,null,2));
for(let d=1;d<=128;d++){let p=2**Math.ceil(Math.log2(2*d+1)),g=p-2*d;if(g<1||g>2*d)throw Error('gap');}
console.log('annular power gaps checked for d=1..128');
