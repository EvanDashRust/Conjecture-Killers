"use strict";
const ck=(x,m)=>{if(!x)throw Error(m||"check")};
const G=n=>Array.from({length:n},()=>new Set());
function add(g,a,b){ck(a!==b&&!g[a].has(b));g[a].add(b);g[b].add(a)}
function rem(g,a,b){ck(g[a].has(b));g[a].delete(b);g[b].delete(a)}
function paths(g,s,t){let out=[];function dfs(v,p,seen){if(v===t){out.push(p.slice());return}for(const w of g[v])if(!seen.has(w)){seen.add(w);p.push(w);dfs(w,p,seen);p.pop();seen.delete(w)}}dfs(s,[s],new Set([s]));return out}
function cycles(g){let out=[];for(let s=0;s<g.length;s++){function dfs(v,p,seen){for(const w of g[v])if(w===s&&p.length>=3&&p[1]<p[p.length-1])out.push(p.slice());else if(w>s&&!seen.has(w)){seen.add(w);p.push(w);dfs(w,p,seen);p.pop();seen.delete(w)}}dfs(s,[s],new Set([s]))}return out}
function copy(g,n=g.length){let h=G(n);for(let v=0;v<g.length;v++)for(const w of g[v])if(v<w)add(h,v,w);return h}
function valid(g,p,cyc){ck(new Set(p).size===p.length);for(let i=1;i<p.length;i++)ck(g[p[i-1]].has(p[i]),"missing edge");if(cyc)ck(g[p[0]].has(p[p.length-1]),"missing closing edge")}
function build(q,seed){let n=4*q+2,g=G(n),band=[];band[0]=0;band[1]=0;band[2]=0;let next=3,seams=[];let L=[1,2];
for(let i=0;i<q;i++){let R=[next,next+1];band[next++]=i+1;band[next++]=i+1;seams.push({L,R});for(let j=0;j<2;j++)add(g,L[j],R[j]);if(i<q-1){L=[next,next+1];band[next++]=i+1;band[next++]=i+1;let e=[[R[0],L[0]],[R[1],L[1]],[R[0],R[1]],[L[0],L[1]],[R[0],L[1]],[R[1],L[0]]];e.forEach(([u,v],k)=>{if(k<2||((seed*13+i*7+k*3)>>(k%5))&1)add(g,u,v)})}else{let t=next++;band[t]=q;add(g,R[0],t);add(g,R[1],t);if(seed&1)add(g,R[0],R[1]);}}
add(g,0,1);add(g,0,2);if(seed&2)add(g,1,2);ck(next===n);
return {g,band,seams,s:0,t:n-1};}
function rung(g,seams){let h=copy(g,g.length+2*seams.length);for(let i=0;i<seams.length;i++){let {L,R}=seams[i],a=g.length+2*i,b=a+1;for(let j=0;j<2;j++){rem(h,L[j],R[j]);add(h,L[j],a+j);add(h,R[j],a+j)}add(h,a,b)}return h}
function swapped(g,seams,flags){let h=copy(g);for(let i=0;i<seams.length;i++)if(flags[i]){const {L,R}=seams[i];for(let j=0;j<2;j++)rem(h,L[j],R[j]);for(let j=0;j<2;j++)add(h,L[j],R[1-j]);}return h}
function shortOutside(g,band,s,t,pred){let todo=[[s]],seen=new Set([s]);while(todo.length){let p=todo.shift(),v=p.at(-1);if(v===t)return p;for(const w of g[v])if(pred(band[w])&&!seen.has(w)){seen.add(w);todo.push(p.concat(w))}}return null}
let fixtures=0,pathChecks=0,cycleChecks=0,switchedPaths=0,bounceChecks=0,restore=0,localSquares=0;
for(let q=1;q<=3;q++)for(let seed=0;seed<16;seed++){let {g,band,seams,s,t}=build(q,seed),n=g.length,h=rung(g,seams);fixtures++;
for(const p of paths(h,s,t)){const flag=Array(q).fill(false);let count=0;for(let i=0;i<q;i++){let a=n+2*i,b=a+1,ia=p.indexOf(a),ib=p.indexOf(b);ck(ia>=0||ib>=0);if(ia>=0&&ib>=0){ck(Math.abs(ia-ib)===1,"two separate crosses");flag[i]=true;count++}}const old=p.filter(v=>v<n),gg=swapped(g,seams,flag);valid(gg,old,false);ck(p.length-old.length===q+count);pathChecks++;if(count)switchedPaths++}
for(let p of cycles(h)){let first=p.findIndex(v=>v<n);ck(first>=0);p=p.slice(first).concat(p.slice(0,first));let cross=0,bounces=[],seq=[];for(let i=0;i<q;i++){let a=n+2*i,b=a+1,ia=p.indexOf(a),ib=p.indexOf(b);if(ia<0&&ib<0)continue;ck(ia>=0&&ib>=0,"odd crossing cycle");if(Math.abs(ia-ib)===1){let j=Math.min(ia,ib),k=Math.max(ia,ib),u=p[j-1],v=p[(k+1)%p.length];ck(u<n&&v<n&&band[u]===band[v],"not same-side bounce");bounces.push({i,u,v,side:band[u]===i?"L":"R",j,k});}else cross++}
ck(bounces.length<=2);let bands=p.filter(v=>v<n).map(v=>band[v]),lo=Math.min(...bands),hi=Math.max(...bands);for(let b of bounces)ck((b.side==="L"&&b.i===hi)||(b.side==="R"&&b.i+1===lo));ck(cross===hi-lo);
if(!bounces.length){let old=p.filter(v=>v<n);valid(g,old,true);ck(p.length-old.length===2*cross)}else{bounceChecks++;let additions=0,ok=true;const bmap=new Map();for(const b of bounces){let {L,R}=seams[b.i],inside=b.side==="L"?L:R,outside=b.side==="L"?R:L,iu=inside.indexOf(b.u),iv=inside.indexOf(b.v);ck(iu>=0&&iv>=0&&iu!==iv);let ret=shortOutside(g,band,outside[iu],outside[iv],j=>b.side==="L"?j>b.i:j<=b.i);if(!ret)ok=false;else{bmap.set(b.j,ret);additions+=ret.length-2;if(ret.length===2&&g[b.u].has(b.v)&&p.length===4)localSquares++}}
if(ok){let old=[];for(let k=0;k<p.length;k++){if(p[k]<n)old.push(p[k]);else if(bmap.has(k))old.push(...bmap.get(k));}valid(g,old,true);ck(old.length===p.length-2*cross+additions);restore++}}
cycleChecks++}}
console.log(JSON.stringify({fixtures,pathChecks,switchedPaths,cycleChecks,bounceChecks,restore,localSquares,status:"PASS",note:"small physical seam fixtures; not assumed dyadic-free"}));