"use strict";
const ck=(x,m)=>{if(!x)throw Error(m||"check")},G=n=>Array.from({length:n},()=>new Set());function add(g,a,b){ck(a!==b&&!g[a].has(b));g[a].add(b);g[b].add(a)}
function paths(g,s,t,avoid){let out=[];function dfs(v,P,S){if(v===t){out.push(P.slice());return}for(let w of g[v])if(!S.has(w)&&!avoid.has(w)){S.add(w);P.push(w);dfs(w,P,S);P.pop();S.delete(w)}}dfs(s,[s],new Set([s]));return out}
function T(g,L,R,omit=new Set){let out=new Set;for(let j=0;j<2;j++){for(let p of paths(g,L[0],R[j],new Set([...omit,L[1],R[1-j]])))for(let q of paths(g,L[1],R[1-j],new Set([...omit,...p])))out.add(p.length+q.length-2)}return [...out].sort((a,b)=>a-b)}
let cases=0,exact=0,residues=0;
for(let ncol=6;ncol<=8;ncol++)for(let seed=0;seed<8;seed++)for(let k=1;k<=3;k++){let n=2*ncol,g=G(n);
for(let i=0;i<ncol;i++){if(i===0||i===ncol-1||i>1&&i<ncol-2&&((i+seed)&1))add(g,2*i,2*i+1);if(i+1<ncol){add(g,2*i,2*i+2);add(g,2*i+1,2*i+3)}}
let L=[0,1],R=[n-2,n-1],omit=new Set(),l=k&1,r=(k>>1)&1;if(l){omit.add(0);omit.add(1);L=[2,3];ck(!g[2].has(3))}if(r){omit.add(n-2);omit.add(n-1);R=[n-4,n-3];ck(!g[n-4].has(n-3))}
let P=T(g,[0,1],[n-2,n-1]),Q=T(g,L,R,omit).map(v=>v+2*(l+r));ck(JSON.stringify(P)===JSON.stringify(Q));cases++;exact+=P.length;}
for(let g=1;g<200;g+=2){let x=2%g,seen=new Set,orbit=[];while(!seen.has(x)){seen.add(x);orbit.push(x);x=2*x%g}ck(x===2%g);for(let r of orbit)ck(orbit.includes(r));residues++}
console.log(JSON.stringify({cases,exact,residues,status:"PASS",scope:"degree-two end trimming and odd modular period controls, not genuine minima"}));