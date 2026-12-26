const engine=(()=>{
// Independent hosted JS circumference extension, plus optional frozen-side screen.
// All graph constructions are physical; maximum order causes a hard abort.
const B=Array.from({length:128},(_,i)=>1n<<BigInt(i)),I=new Map(B.map((b,i)=>[b,i])),low=m=>I.get(m&-m);
function deg(m){let n=0;while(m){m&=m-1n;n++}return n}
function add(g){if(g.length>=128)throw Error("storage");g.push(0n);return g.length-1}
function edge(g,u,v){if(u===v||(g[u]&B[v]))throw Error("edge");g[u]|=B[v];g[v]|=B[u]}
function ear(g,u,v,p){while(p-->1){let a=add(g);edge(g,u,a);u=a}edge(g,u,v)}
function trip(g,u,v,w,x,y,z){let a=add(g);ear(g,u,a,x);ear(g,v,a,y);ear(g,w,a,z)}
function pow(d){return d>=4&&(d&(d-1))===0}
function frozen(g,sat,fixed,mode,c,stats){if(!sat)return false;let n=g.length,all=(1n<<BigInt(n))-1n;
for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){let left=all&~(B[a]|B[b]),comps=[];while(left){let seed=left&-left,S=seed,queue=seed;left^=seed;while(queue){let v=low(queue);queue^=B[v];let m=g[v]&left;left^=m;queue|=m;S|=m}comps.push(S)}if(comps.length<2)continue;let ordinary=0;for(let S of comps){if(S&~sat)continue;stats.frozenChecks++;if(mode==="c"||fixed===a||fixed===b)return true;
if(fixed<0||!(S&B[fixed])){ordinary++;if(deg(S)<19||ordinary>=2)return true}
else{ // fixed defect enclosed in an actual fully saturated two-foot side.
let ok=true;function path(v,seen,d){if(!ok)return;if(v===b){if(d>c-20)ok=false;return}let m=g[v]&(S|B[b])&~seen;while(m&&ok){let w=low(m);m^=B[w];path(w,seen|B[w],d+1)}}path(a,B[a],0);if(!ok)return true}
}}
return false}
function regions(g){let n=g.length,all=(1n<<BigInt(n))-1n,out=[];for(let a=0;a<n;a++){let tick=0,disc=Array(n).fill(-1),lo=Array(n),sep=Array.from({length:n},()=>[]);function dfs(v,parent){disc[v]=lo[v]=tick++;let S=B[v],m=g[v]&~B[a];while(m){let w=low(m);m^=B[w];if(disc[w]<0){let C=dfs(w,v);S|=C;lo[v]=Math.min(lo[v],lo[w]);if(lo[w]>=disc[v])sep[v].push(C)}else if(w!==parent)lo[v]=Math.min(lo[v],disc[w])}return S}dfs(a===0?1:0,-1);for(let b=a+1;b<n;b++)if(sep[b].length){let parts=sep[b].slice(),u=parts.reduce((m,z)=>m|z,0n),rest=all&~(B[a]|B[b]|u);if(rest)parts.push(rest);if(parts.length<2)continue;for(let U of parts)out.push({U,out:all&~(U|B[a]|B[b]),a,b})}}return out}
function row(c,mode,check=false,limit=1000000,time=45000,audit=false){let half=c>>1,allow=Array(129).fill(0),twoMax=0;for(let d=0;d<=128;d++)for(let l=1;l<=half;l++)if(!d||(d+l<=c&&!pow(d+l)))allow[d]|=1<<l;for(let l=2;l<=c-20;l++)twoMax|=1<<l;
let stats={c,mode,frozen:check,calls:0,stop:0,chords:0,tripods:0,paid:0,fix:0,order:0,depth:0,rows:0,literal:0,frozenChecks:0,frozenPrunes:0,cutRequests:0,cutChosen:0,cutReject:0,done:false},start=Date.now(),cut=false;
function state(g,fixed,outside,possible,span){let n=g.length,all=(1n<<BigInt(n))-1n,need=0n,hi=0n,sat=0n,eligible=0n,valid=true;for(let i=0;i<n;i++){let d=deg(g[i]);if(d===2)need|=B[i];if(d>=4)hi|=B[i]}
if(mode==="c"){valid=!hi;sat=all&~need}else{let m=hi;while(m){let v=low(m);m^=B[v];if(g[v]&hi){valid=false;break}sat|=g[v]&~need}if(fixed>=0){if(!(need&B[fixed])||(g[fixed]&hi))valid=false;need&=~B[fixed];sat|=B[fixed]|(g[fixed]&~need)}else{eligible=possible&need;let m=hi;while(m){let v=low(m);m^=B[v];eligible&=~g[v]}if(!outside&&!eligible)valid=false}}
let R=new Map,fast=n<=31?g.map(Number):null;
function literal(i,j){let ans=0;for(let l=1;l<=half;l++){if(l===1&&(g[i]&B[j]))continue;let h=g.slice();ear(h,i,j,l);let first=l===1?j:n,bad=false;
function dfs(v,seen,d){if(bad)return;if((h[v]&B[i])&&(pow(d)||d>c)){bad=true;return}let m=h[v]&~seen;while(m&&!bad){let w=low(m);m^=B[w];dfs(w,seen|B[w],d+1)}}dfs(first,B[i]|B[first],2);if(!bad)ans|=1<<l;stats.literal++}return ans}
function price(i,j){if(R.has(i))return R.get(i)[j];if(R.has(j))return R.get(j)[i];stats.rows++;let a=Array(n).fill(allow[0]);if(fast){let live=Number(all&~sat&~B[i]);function dfs(v,left,d){a[v]&=allow[d];if(!a[v])live&=~(1<<v);if(!(live&left))return;let m=fast[v]&left;while(m){let z=m&-m;let w=31-Math.clz32(z);m^=z;dfs(w,left^z,d+1)}}dfs(i,Number(all&~B[i]),0)}else{let live=all&~sat&~B[i];function dfs(v,left,d){a[v]&=allow[d];if(!a[v])live&=~B[v];if(!(live&left))return;let m=g[v]&left;while(m){let w=low(m);m^=B[w];dfs(w,left^B[w],d+1)}}dfs(i,all&~B[i],0)}
for(let z=0;z<n;z++)if(z!==i&&!(sat&B[z])){if(g[i]&B[z])a[z]&=~2;if(audit&&a[z]!==literal(i,z))throw Error("literal mask");if(z<c&&i<c&&Math.min(Math.abs(i-z),c-Math.abs(i-z))<span)a[z]&=~2}R.set(i,a);return a[j]}
function generate(x,cap,repair=null){let ms=[];if(!repair&&(eligible&B[x])){ms.push([-1,0,0,0,0]);if(ms.length>=cap)return ms}let rest=all&~sat&~B[x];while(rest){let y=low(rest);rest^=B[y];let A=price(x,y);if(A&2){if(!repair||(repair.out&B[y])){ms.push([y,-1,1,0,0]);if(ms.length>=cap)return ms}A&=~2}if(!A)continue;if(outside&&!repair)for(let l=2;l<=half;l++)if(A&twoMax&(1<<l)){ms.push([y,-2,l,0,0]);if(ms.length>=cap)return ms}
let more=rest;while(more){let z=low(more);more^=B[z];if(repair&&(!(repair.out&(B[y]|B[z]))||((repair.U&B[y])&&y<x)||((repair.U&B[z])&&z<x)))continue;let C=price(x,z)&~2,D=price(y,z)&~2;if(!C||!D)continue;for(let a=2;a<=half;a++)if(A&(1<<a))for(let b=2;b<=half;b++)if(C&(1<<b))for(let p=1;p<Math.min(a,b);p++){let l=a+b-2*p;if(l<=half&&(D&(1<<l))){ms.push([y,z,p,a-p,b-p]);if(ms.length>=cap)return ms}}}}
return ms}
return{need,sat,valid,generate}}
function visit(g,fixed,outside,possible,span,depth){if(cut)return;stats.calls++;if(stats.calls>limit||(stats.calls%128===0&&Date.now()-start>time)){cut=true;return}stats.depth=Math.max(depth,stats.depth);stats.order=Math.max(g.length,stats.order);let O=state(g,fixed,outside,possible,span);if(!O.valid){stats.stop++;return}if(check&&frozen(g,O.sat,fixed,mode,c,stats)){stats.stop++;stats.frozenPrunes++;return}
if(!O.need)throw Error("circumference candidate all degrees met");let pivot=-1,best=null,need=O.need;for(let i=g.length-1;i>=0;i--)if(need&B[i]){let ms=O.generate(i,best?best.length:Infinity);if(!ms.length){stats.stop++;return}if(!best||ms.length<best.length){best=ms;pivot=i}if(depth===0||best.length===1)break}
let chosenReq=false;if(mode==='c'&&depth>0&&best.length>1){for(let R of regions(g)){let U=R.U&O.need,k=deg(U);if(!k){stats.stop++;stats.cutReject++;return}if(deg(R.U)<=1||k>2)continue;stats.cutRequests++;let candidate=[],m=U;while(m&&candidate.length<best.length){let x=low(m);m^=B[x];for(let v of O.generate(x,best.length-candidate.length,R))candidate.push([x,...v])}if(!candidate.length){stats.stop++;stats.cutReject++;return}if(candidate.length<best.length){best=candidate;chosenReq=true;stats.cutChosen++}}}for(let move of best){if(cut)break;let [y,z,a,b,d]=chosenReq?move.slice(1):move,xpivot=chosenReq?move[0]:pivot;let h=g.slice(),f=fixed,o=outside,p=possible;if(y<0){f=xpivot;o=false;stats.fix++}else if(z===-1){edge(h,xpivot,y);stats.chords++}else if(z===-2){ear(h,xpivot,y,a);o=false;p=0n;for(let j=g.length;j<h.length;j++)p|=B[j];stats.paid++}else{trip(h,xpivot,y,z,a,b,d);if(outside)for(let j=g.length;j<h.length;j++)p|=B[j];stats.tripods++}visit(h,f,o,p,span,depth+1)}}
let g=Array(c).fill(0n);for(let i=0;i<c;i++)edge(g,i,(i+1)%c);
if(mode==="a")visit(g,0,false,0n,0,0);else{let outside=mode==="b",O=state(g,-1,outside,0n,0),moves=O.generate(0,Infinity);stats.calls++;stats.order=c;
for(let [y,z,a,b,d] of moves){if(cut)break;let h=g.slice(),p=0n,span;if(z===-1){if(2*y>c)continue;span=y;edge(h,0,y);stats.chords++}else if(z>=0){if(!(y<=z-y&&z-y<=c-z))continue;span=c+1;trip(h,0,y,z,a,b,d);if(outside)for(let i=c;i<h.length;i++)p|=B[i];stats.tripods++}else continue;visit(h,-1,outside,p,span,1)}}
stats.done=!cut;stats.ms=Date.now()-start;if(!cut&&stats.calls!==1+stats.chords+stats.tripods+stats.paid+stats.fix)throw Error("counts");return stats}
return {row};
})();
for(let c of [18,19,20,21,22,23,24,25]){let r=engine.row(c,"c",false,1000000,30000,false);console.log(JSON.stringify(r));if(!r.done)break}
