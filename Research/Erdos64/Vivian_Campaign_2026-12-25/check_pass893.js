"use strict";
const ck=(x,m)=>{if(!x)throw Error(m||"check")};
function G(n){return Array.from({length:n},()=>new Set())}
function add(g,a,b){ck(a!==b&&!g[a].has(b));g[a].add(b);g[b].add(a)}
function cyc(g){const out=[];for(let s=0;s<g.length;s++){function dfs(v,p,S){for(const w of g[v])if(w===s&&p.length>=3&&p[1]<p.at(-1))out.push(p.slice());else if(w>s&&!S.has(w)){S.add(w);p.push(w);dfs(w,p,S);p.pop();S.delete(w)}}dfs(s,[s],new Set([s]))}return out}
function build(cols,same,seed,mixed=false){let g=G(2*cols),color=[];for(let i=0;i<cols;i++)for(let j=0;j<2;j++)color[2*i+j]=(i+((mixed?i===0:same)?0:j))%2;for(let i=0;i<cols;i++){if(color[2*i]!==color[2*i+1])add(g,2*i,2*i+1);if(i+1<cols)for(let a=0;a<2;a++)for(let b=0;b<2;b++)if(color[2*i+a]!==color[2*(i+1)+b]&&(a===b||((seed*3+i*5+a*7+b)&1)))add(g,2*i+a,2*(i+1)+b)}
return {g,color}}
function checkPath(g,p){ck(new Set(p).size===p.length);for(let i=1;i<p.length;i++)ck(g[p[i-1]].has(p[i]),"nonedge")}
function checkCycle(g,p){checkPath(g,p);ck(g[p[0]].has(p.at(-1)))}
let fixtures=0,count=0,unch=0,edge=0,fuse=0,both=0,parity=0;
for(let cols=4;cols<=6;cols++)for(let same of [false,true])for(let seed=0;seed<8;seed++)for(let mixed of [false,true]){
let {g,color}=build(cols,same,seed,mixed),n=g.length,ends=[0,1,n-2,n-1],sigma=ends.reduce((s,x)=>s^color[x],0),ell=sigma?2:1;ck(sigma===Number(mixed));
for(let i=0;i<2;i++)for(let j=0;j<2;j++){let a=ends[i],b=ends[1-i],c=ends[2+j],d=ends[3-j],h=G(n+ell-1),map=v=>v===c?a:v,pre=new Map;ck(!g[a].has(c)&&![...g[a]].some(v=>g[c].has(v)));ck(!g[b].has(d));
for(let v=0;v<n;v++)for(let w of g[v])if(v<w){let x=map(v),y=map(w);add(h,x,y);if(x===a)pre.set(y,v);if(y===a)pre.set(x,w)}if(ell===1)add(h,b,d);else{add(h,b,n);add(h,n,d)}fixtures++;
for(let p of cyc(h)){let ai=p.indexOf(a),has=ai>=0,mismatch=false,prev,next;if(has){prev=pre.get(p[(ai+p.length-1)%p.length]);next=pre.get(p[(ai+1)%p.length]);ck(prev!==undefined&&next!==undefined);mismatch=prev!==next}
let bi=p.indexOf(b),di=p.indexOf(d),newEdge=ell===2?p.includes(n):bi!==-1&&di!==-1&&(Math.abs(bi-di)===1||Math.abs(bi-di)===p.length-1);const price=p.length;if(ell===2&&newEdge){ck(p[(p.indexOf(n)+1)%p.length]===b||p[(p.indexOf(n)+1)%p.length]===d);p=p.filter(v=>v!==n);if(mismatch)ai=p.indexOf(a)}
if(mismatch){p=p.slice(ai).concat(p.slice(0,ai));let open=[next,...p.slice(1),prev];
if(!newEdge){checkPath(g,open);ck(open.length-1===p.length);fuse++;}else{let k=-1;for(let z=0;z<open.length-1;z++)if((open[z]===b&&open[z+1]===d)||(open[z]===d&&open[z+1]===b))k=z;ck(k>=0);let P=open.slice(0,k+1),Q=open.slice(k+1);checkPath(g,P);checkPath(g,Q);ck(new Set([...P,...Q]).size===P.length+Q.length);ck(P.length+Q.length-2===price-ell);ck(price%2===1,"parity failure");both++;parity++}
}else{let lifted=p.map(v=>v===a?prev:v);if(!newEdge){checkCycle(g,lifted);unch++}else{let k=lifted.findIndex((v,i)=>(v===b&&lifted[(i+1)%lifted.length]===d)||(v===d&&lifted[(i+1)%lifted.length]===b));ck(k>=0);let path=lifted.slice(k+1).concat(lifted.slice(0,k+1));checkPath(g,path);ck(path.length-1===price-ell);edge++}}count++}
}}
let laneCases=0;
for(let m=1;m<=13;m++)for(let start=0;start<2;start++)for(let end=0;end<2;end++){let got=new Set;for(let mask=0;mask<1<<m;mask++){let col=start,t=0;for(let i=0;i<m;i++){let eps=(mask>>i)&1;t+=eps;col^=eps;if(i+1<m)col^=1}if(col===end)got.add(t)}let par=start^end^((m-1)&1);for(let t=0;t<=m;t++)ck(got.has(t)===(t%2===par));laneCases++}
console.log(JSON.stringify({fixtures,count,unch,edge,fuse,both,parity,laneCases,status:"PASS",scope:"prescribed fusion/edge disjoint path ledger and exact lane parity progression; graph fixtures not minimum witnesses"}));