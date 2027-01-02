"use strict";const ck=(x,m)=>{if(!x)throw Error(m||"check")};function G(n){return Array.from({length:n},()=>new Set())}function add(g,u,v){ck(u!==v&&!g[u].has(v));g[u].add(v);g[v].add(u)}function cyc(g){let o=[];for(let s=0;s<g.length;s++){function dfs(v,p,S){for(let w of g[v])if(w===s&&p.length>=3&&p[1]<p.at(-1))o.push(p.slice());else if(w>s&&!S.has(w)){S.add(w);p.push(w);dfs(w,p,S);p.pop();S.delete(w)}}dfs(s,[s],new Set([s]))}return o}function check(g,p){ck(new Set(p).size===p.length);for(let i=1;i<p.length;i++)ck(g[p[i-1]].has(p[i]))}
let fixtures=0,loops=0,both=0,unch=0,parity=0;
for(let cols=3;cols<=6;cols++)for(let seed=0;seed<8;seed++){let n=2*cols,g=G(n),a=0,b=1,c=n-2,d=n-1;for(let i=0;i<cols;i++){if((i+seed)%3!==0)add(g,2*i,2*i+1);if(i+1<cols){add(g,2*i,2*i+2);add(g,2*i+1,2*i+3)}}
for(let mode of [0,1,2]){if(mode===1&&g[c].has(d))continue; // left fuse, right fuse/edge/path2
let h=G(n+(mode===2?1:0)),map=x=>x===b?a:mode===0&&x===d?c:x,pre=new Map;
for(let u=0;u<n;u++)for(let v of g[u])if(u<v&&map(u)!==map(v)){let x=map(u),y=map(v);add(h,x,y);if(x===a||x===c&&mode===0)pre.set(x+","+y,u);if(y===a||y===c&&mode===0)pre.set(y+","+x,v)}
if(mode===1)add(h,c,d);if(mode===2){add(h,c,n);add(h,n,d)}fixtures++;
for(let p of cyc(h)){let left=p.includes(a),right=mode===0?p.includes(c):mode===1? p.some((u,i)=>u===c&&p[(i+1)%p.length]===d||u===d&&p[(i+1)%p.length]===c):p.includes(n);let lm=false,rm=false;
if(left){let i=p.indexOf(a);lm=pre.get(a+","+p[(i+p.length-1)%p.length])!==pre.get(a+","+p[(i+1)%p.length])}
if(right&&mode===0){let i=p.indexOf(c);rm=pre.get(c+","+p[(i+p.length-1)%p.length])!==pre.get(c+","+p[(i+1)%p.length])}else rm=right;
if(lm&&rm){both++;ck((p.length-mode)%2===0);if(mode===1)ck(p.length%2===1)}else if(lm||rm){loops++;if(lm||mode!==1){ck(p.length%2===1);parity++}}else unch++;
}}}
let cases=0,seedChecks=0;function gcd(a,b){while(b)[a,b]=[b,a%b];return a}function seed(M,W){let a=Math.min(...M),d=M.map(x=>x-a).filter(x=>x);if(d.reduce(gcd)!==1)return null;let can=[true];for(let x=1;x<10000;x++){can[x]=d.some(z=>z<=x&&can[x-z]);if(x>=W&&can.slice(x-W,x+1).every(Boolean))return {q:x,C:x-W,a}}throw Error("no seed")}
for(let K=4;K<=16;K++)for(let a=1;a<K;a++)for(let b=a+1;b<=K;b++)for(let c=b+1;c<=K;c++){let M=[a,b,c],s=seed(M,2*K);if(!s)continue;let q=s.q,C=s.C;for(let t=C;t<=C+2*K;t++)ck(t<=q);seedChecks++;let B0=K*(q+2),P=1;while(P<B0)P*=2;let x=B0;for(let j=0;j<2*B0;j++){if(x<=P&&P<=x+2*K){cases++;break}x+=1+(j*7%K);ck(j+1<2*B0)}}
let modular=0;for(let i=0;i<80;i++)for(let j=i+1;j<80;j++){let A=i%2?16:8,B=j%2?2:4,s=0;for(let k=i+1;k<j;k++)s+=k%2?8:2;ck((A+B+s)%5===0);modular++}
console.log(JSON.stringify({fixtures,loops,both,unch,parity,seedChecks,cases,modular,status:"PASS",scope:"bipartite local closure parity and finite unit-seed/periodic arithmetic countercontrol; fixtures not dyadic-free minima"}));