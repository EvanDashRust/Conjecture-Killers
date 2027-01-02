"use strict";
const ck=(x,m)=>{if(!x)throw Error(m||"check")};
function G(n){return Array.from({length:n},()=>new Set())}function add(g,a,b){ck(a!==b&&!g[a].has(b),"simple");g[a].add(b);g[b].add(a)}
function cycles(g){let out=[];for(let s=0;s<g.length;s++){function dfs(v,p,S){for(let w of g[v])if(w===s&&p.length>=3&&p[1]<p.at(-1))out.push(p.slice());else if(w>s&&!S.has(w)){S.add(w);p.push(w);dfs(w,p,S);p.pop();S.delete(w)}}dfs(s,[s],new Set([s]))}return out}
function rails(nband,g,eps,seed){ // two genuine cross paths per band, total through increment 2g; additional side rungs retain bipartite parity
let edges=[],left=[],right=[],color=[],count=0,B=[];
function v(c,b){color[count]=c;B[count]=b;return count++}function e(a,b){edges.push([a,b])}
for(let i=0;i<nband;i++){let a=v(i%2,i),b=v((i%2)^eps,i);left.push([a,b]);let ends=[];let lens=[g-1,g-1];for(let j=0;j<2;j++){let p=j?b:a;for(let k=0;k<lens[j];k++){let w=v(1-color[p],i);e(p,w);p=w}ends.push(p)}right.push(ends);
if(eps&&((seed+i)&1))e(a,b);else if(eps&&((seed+i)%3===0))e(ends[0],ends[1]);
if(i){let x=right[i-1]; // choose the actual seam matching consistent with colors
if(color[x[0]]===color[a]){ck(eps===1);e(x[0],b);e(x[1],a)}else{e(x[0],a);e(x[1],b)}}
}let h=G(count);for(let [a,b] of edges){ck(color[a]!==color[b]);add(h,a,b)}return {h,left:left[0],right:right.at(-1)}}
let fixtures=0,old=0,one=0,both=0,nonpower=0;
for(let eps of [0,1])for(let g of [3,5,7])for(let nband=1;nband<=4;nband++)for(let seed=0;seed<4;seed++){
let {h,left:[a,b],right:[c,d]}=rails(nband,g,eps,seed);
if(eps&&h[a].has(b))continue; // fixture full fusion if nonadjacent; validates parity and closure, not minimum degree
let map=v=>eps&&v===b?a:v,H=G(h.length+eps),pre=new Map();
for(let u=0;u<h.length;u++)for(let v of h[u])if(u<v){let x=map(u),y=map(v);if(x===y)continue;add(H,x,y);if(x===a)pre.set(y,u);if(y===a)pre.set(x,v)}
if(!eps){add(H,a,b);add(H,c,d)}else{add(H,c,h.length);add(H,d,h.length)}
fixtures++;
for(let P of cycles(H)){let li=P.indexOf(a),ri=P.indexOf(c),l=false,r=false;
if(eps){if(li>=0){let u=P[(li+P.length-1)%P.length],v=P[(li+1)%P.length];l=pre.get(u)!==pre.get(v)}r=P.includes(h.length)}
else{l=P.some((u,i)=>u===a&&P[(i+1)%P.length]===b||u===b&&P[(i+1)%P.length]===a);r=P.some((u,i)=>u===c&&P[(i+1)%P.length]===d||u===d&&P[(i+1)%P.length]===c)}
if(l&&r){both++;ck(P.length===2*g*nband);ck(P.length%g===0);ck((P.length&(P.length-1))!==0);nonpower++}
else if(l||r){one++;ck(P.length%2===1)}else old++}}
let counts=0;
for(let g=3;g<=11;g+=2)for(let n=1;n<=100;n++)for(let seed=0;seed<15;seed++){let state=Array.from({length:n+1},(_,i)=>(i*i+seed*i+seed)%g);let goodL=Array.from({length:n},(_,i)=>(i+seed)%3!==0),goodR=Array.from({length:n},(_,i)=>!goodL[i]||((i+seed)&1)===0);
// actual requirement: at each internal interface goodR[i-1] or goodL[i], repair fixture to meet it
for(let i=1;i<n;i++)if(!goodR[i-1]&&!goodL[i])goodR[i-1]=true;
let hit=false;for(let i=0;i<n;i++)for(let j=i+1;j<=n;j++)if(state[i]===state[j]&&(goodL[i]||goodR[j-1]))hit=true;
if(!hit)ck(n<=2*g+1);counts++}
console.log(JSON.stringify({fixtures,old,one,both,nonpower,counts,status:"PASS",scope:"physical two-end closure parity/length, common-residue counting; fixture minimum degree not assumed"}));