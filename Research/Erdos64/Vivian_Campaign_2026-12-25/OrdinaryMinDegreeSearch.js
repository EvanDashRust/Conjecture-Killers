const engine=(()=>{
const B=Array.from({length:128},(_,i)=>1n<<BigInt(i)),I=new Map(B.map((b,i)=>[b,i])),low=m=>I.get(m&-m);
function deg(m){let n=0;while(m){m&=m-1n;n++}return n}
function add(g){if(g.length>=128)throw Error("storage");g.push(0n);return g.length-1}
function edge(g,u,v){if(u===v||(g[u]&B[v]))throw Error("edge");g[u]|=B[v];g[v]|=B[u]}
function ear(g,u,v,p){while(p-->1){let a=add(g);edge(g,u,a);u=a}edge(g,u,v)}
function trip(g,u,v,w,x,y,z){let a=add(g);ear(g,a,u,x);ear(g,a,v,y);ear(g,a,w,z)}
function mask(g,u,v,b,stats,audit){let high=-1;
function go(t,seen,d,jumped){if(t===b){if(jumped)high=Math.max(high,d-1);return}if(!jumped&&(t===u||t===v)){let j=t===u?v:u;if(!(seen&B[j]))go(j,seen|B[j],d+1,true);return}let m=g[t]&~seen;while(m&&high<b){let j=low(m);m^=B[j];go(j,seen|B[j],d+1,jumped)}}
go(0,B[0],0,false);if(high<0)throw Error("no capped linkage");let ans=high>=b?0:(1<<(b-high+1))-2;if((g[u]&B[v])||(u===0&&v===b)||(v===0&&u===b))ans&=~2;
function cyc(t,seen,d){if(t===v){for(let q of [4,8,16])if(q>d&&q-d<=b)ans&=~(1<<(q-d));return}if(d===15)return;let m=g[t]&~seen;while(m&&ans){let j=low(m);m^=B[j];cyc(j,seen|B[j],d+1)}}
if(ans)cyc(u,B[u],0);stats.pairs++;
if(audit){let lit=0;for(let p=1;p<=b;p++){if(p===1&&((g[u]&B[v])||(u===0&&v===b)||(v===0&&u===b)))continue;let h=g.slice();ear(h,u,v,p);let bad=false;function path(t,seen,d){if(bad)return;if(t===b){if(d>b)bad=true;return}let m=h[t]&~seen;while(m&&!bad){let j=low(m);m^=B[j];path(j,seen|B[j],d+1)}}function cycle(t,seen,l){if(bad)return;if((l===4||l===8||l===16)&&(h[t]&B[u])){bad=true;return}if(l===16)return;let m=h[t]&~seen;while(m&&!bad){let j=low(m);m^=B[j];cycle(j,seen|B[j],l+1)}}path(0,B[0],0);cycle(u,B[u],1);if(!bad)lit|=1<<p;stats.literal++}if(lit!==ans)throw Error("literal mismatch")}
return ans}
function mask32(g,u,v,b,stats){let high=-1,bit=i=>1<<i;
function go(t,seen,d,jumped){if(t===b){if(jumped)high=Math.max(high,d-1);return}if(!jumped&&(t===u||t===v)){let w=t===u?v:u;if(!(seen&bit(w)))go(w,seen|bit(w),d+1,true);return}let m=g[t]&~seen;while(m&&high<b){let z=m&-m,j=31-Math.clz32(z);m^=z;go(j,seen|z,d+1,jumped)}}
go(0,1,0,false);if(high<0)throw Error("no capped linkage");let ans=high>=b?0:(1<<(b-high+1))-2;if((g[u]&bit(v))||(u===0&&v===b)||(v===0&&u===b))ans&=~2;
function cyc(t,seen,d){if(t===v){for(let q of [4,8,16])if(q>d&&q-d<=b)ans&=~(1<<(q-d));return}if(d===15)return;let m=g[t]&~seen;while(m&&ans){let z=m&-m,j=31-Math.clz32(z);m^=z;cyc(j,seen|z,d+1)}}if(ans)cyc(u,bit(u),0);stats.pairs++;return ans}
function row(b,limit=1000000,time=70000,audit=false){let stats={b,calls:0,leaves:0,chords:0,tripods:0,depth:0,order:0,pairs:0,literal:0,done:false,degreeReject:0,satSkips:0,singletonRepair:0},start=Date.now(),cut=false;
function visit(g,d){if(cut)return;stats.calls++;if(stats.calls>limit||(stats.calls%128===0&&Date.now()-start>time)){cut=true;return}stats.depth=Math.max(d,stats.depth);stats.order=Math.max(g.length,stats.order);let N=g.length,C=new Map,fast=N<=31&&!audit?g.map(Number):null,high=0n,sat=0n;for(let i=0;i<N;i++)if(i!==0&&i!==b&&deg(g[i])>=4)high|=B[i];let h=high;while(h){let v=low(h);h^=B[v];if(g[v]&(high|B[0]|B[b])){stats.leaves++;stats.degreeReject++;return}let m=g[v];while(m){let w=low(m);m^=B[w];if(deg(g[w])>=3)sat|=B[w]}}for(let v of [0,b]){let m=g[v];while(m){let w=low(m);m^=B[w];if(deg(g[w])>=3)sat|=B[w]}}function M(i,j){let k=128*Math.min(i,j)+Math.max(i,j);if(!C.has(k))C.set(k,fast?mask32(fast,i,j,b,stats):mask(g,i,j,b,stats,audit));return C.get(k)}
let pivot=-1,best=null;for(let v=N-1;v>=0;v--){if(deg(g[v])>=((v===0||v===b)?2:3))continue;let moves=[],cap=best===null?Infinity:best.length;
outer:for(let j=0;j<N;j++)if(j!==v&&!(sat&B[j])){let A=M(v,j);if(A&2){moves.push([j,-1,0,0,0]);if(moves.length>=cap)break}A&=~2;if(!A)continue;for(let i=0;i<j;i++)if(i!==v&&!(sat&B[i])){let C=M(v,i)&~2,D=M(i,j)&~2;if(!C||!D)continue;for(let z=2;z<=b;z++)if(C&(1<<z))for(let y=2;y<=b;y++)if(A&(1<<y))for(let x=1;x<Math.min(z,y);x++)if(z+y-2*x<=b&&(D&(1<<(z+y-2*x)))){let nb=g[v]|(v===0?B[b]:v===b?B[0]:0n);if((nb&B[i])&&(nb&B[j])){stats.singletonRepair++;continue}moves.push([i,j,x,z-x,y-x]);if(moves.length>=cap)break outer}}}
if(!moves.length){stats.leaves++;return}if(best===null||moves.length<best.length){best=moves;pivot=v}}
if(!best)throw Error("ordinary candidate all degree requirements met");
for(let [i,j,x,y,z] of best){if(cut)break;let h=g.slice();if(j<0){edge(h,pivot,i);stats.chords++}else{trip(h,pivot,i,j,x,y,z);stats.tripods++}visit(h,d+1)}}
let g=Array(b+1).fill(0n);for(let i=1;i<=b;i++)edge(g,i-1,i);visit(g,0);stats.done=!cut;stats.ms=Date.now()-start;return stats}
return {row};
})();
for(let b=2;b<=21;b++){let r=engine.row(b,3000000,110000,b<=9);console.log(JSON.stringify(r));if(!r.done)break}
