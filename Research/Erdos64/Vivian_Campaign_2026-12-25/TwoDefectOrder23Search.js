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
function mask64(A,Z,u,v,b,stats){let high=-1,has=(l,h,i)=>i<32?(l&(1<<i)):(h&(1<<(i-32)));
function jump(t,l,h,d,did){if(t===b){if(did)high=Math.max(high,d-1);return}if(!did&&(t===u||t===v)){let w=t===u?v:u;if(!has(l,h,w)){if(w<32)jump(w,l|(1<<w),h,d+1,true);else jump(w,l,h|(1<<(w-32)),d+1,true)}return}
let m=A[t]&~l,k=Z[t]&~h;while(m&&high<b){let z=m&-m,w=31-Math.clz32(z);m^=z;jump(w,l|z,h,d+1,did)}while(k&&high<b){let z=k&-k,w=32+31-Math.clz32(z);k^=z;jump(w,l,h|z,d+1,did)}}
jump(0,1,0,0,false);if(high<0)throw Error("missing split-mask linkage");let ans=high>=b?0:(1<<(b-high+1))-2;if(has(A[u],Z[u],v)||(u===0&&v===b)||(v===0&&u===b))ans&=~2;
function cyc(t,l,h,d){if(t===v){for(let q of [4,8,16])if(q>d&&q-d<=b)ans&=~(1<<(q-d));return}if(d===15)return;let m=A[t]&~l,k=Z[t]&~h;while(m&&ans){let z=m&-m,w=31-Math.clz32(z);m^=z;cyc(w,l|z,h,d+1)}while(k&&ans){let z=k&-k,w=32+31-Math.clz32(z);k^=z;cyc(w,l,h|z,d+1)}}if(ans)cyc(u,u<32?1<<u:0,u>=32?1<<(u-32):0,0);stats.pairs++;return ans}
function limitedMask(g,u,v,b,L,stats){let ans=(1<<(L+1))-2;if((g[u]&(1<<v))||(u===0&&v===b)||(v===0&&u===b))ans&=~2;
function cycle(t,seen,d){if(t===v){for(let q of [4,8,16])if(q>d&&q-d<=L)ans&=~(1<<(q-d));return}if(d===15)return;let m=g[t]&~seen;while(m&&ans){let z=m&-m,w=31-Math.clz32(z);m^=z;cycle(w,seen|z,d+1)}}
if(ans)cycle(u,1<<u,0);if(!ans){stats.pairs++;return 0}let linked=false;
function jump(t,seen,d,did){if(t===b){if(did){linked=true;let hi=b-d+1;if(hi<=0)ans=0;else if(hi<L)ans&=(1<<(hi+1))-2}return}if(!did&&(t===u||t===v)){let w=t===u?v:u;if(!(seen&(1<<w)))jump(w,seen|(1<<w),d+1,true);return}let m=g[t]&~seen;while(m&&ans){let z=m&-m,w=31-Math.clz32(z);m^=z;jump(w,seen|z,d+1,did)}}
jump(0,1,0,false);if(!linked)throw Error("missing limited linkage");stats.pairs++;return ans}
function frozenCap(g,b,sat){let n=g.length,all=(1n<<BigInt(n))-1n,m=sat;while(m){let seed=m&-m,U=seed,Q=seed,bd=0n;m^=seed;while(Q){let v=low(Q);Q^=B[v];let adj=g[v]|(v===0?B[b]:v===b?B[0]:0n),nw=adj&m;Q|=nw;U|=nw;m^=nw;bd|=adj&~sat}if(deg(bd)<=2&&(all&~(U|bd)))return true}return false}
function seed(b,kind){let g=Array(b+1).fill(0n);for(let i=1;i<=b;i++)edge(g,i-1,i);return{b,kind,stats:{b,kind,calls:0,leaves:0,chords:0,tripods:0,depth:0,order:0,pairs:0,literal:0,degreeReject:0,singletonRepair:0,frozenReject:0,orderRejectedMoves:0},pending:[[0,g.map(x=>x.toString(16))]]}}
function run(ck,time=75000,cap=Infinity){let{b,kind}=ck,stats={...ck.stats,maskLimitedAudit:ck.stats.maskLimitedAudit??0},todo=ck.pending.map(([d,g])=>[d,g.map(x=>BigInt("0x"+x))]),start=Date.now(),old=stats.calls;while(todo.length&&stats.calls-old<cap){if((stats.calls-old)%64===0&&Date.now()-start>time)break;
let[d,g]=todo.pop();stats.calls++;stats.depth=Math.max(d,stats.depth);stats.order=Math.max(g.length,stats.order);let N=g.length,C=new Map,fast=N<=32?g.map(Number):null,split=N>32&&N<=64?[g.map(x=>Number(x&0xffffffffn)|0),g.map(x=>Number(x>>32n)|0)]:null,sat=0n,high=0n,need=0n;for(let i=0;i<N;i++){let target=(i===0||i===b)?2:3,di=deg(g[i]);if(di<target)need|=B[i];if(kind==="cubic"||(kind==="two"&&(i===0||i===b))){if(di>target)throw Error("overflow");if(di===target)sat|=B[i]}else if(i!==0&&i!==b&&di>=4)high|=B[i]}
if(kind!=="cubic"){let h=high,bad=false;while(h){let v=low(h);h^=B[v];if(g[v]&(high|B[0]|B[b])){bad=true;break}let m=g[v];while(m){let w=low(m);m^=B[w];if(deg(g[w])>=3)sat|=B[w]}}if(bad){stats.leaves++;stats.degreeReject++;continue}for(let v of [0,b]){let m=g[v];while(m){let w=low(m);m^=B[w];if(deg(g[w])>=3)sat|=B[w]}}}
if(!need){if(kind==='two')return{b,kind,stats,pending:todo.map(([d,g])=>[d,g.map(x=>x.toString(16))]),candidate:g.map(x=>x.toString(16)),done:false,ms:Date.now()-start};throw Error('surviving candidate')}if(frozenCap(g,b,sat)){stats.leaves++;stats.frozenReject++;continue}
function M(i,j){let k=128*Math.min(i,j)+Math.max(i,j);if(!C.has(k)){let L=kind==='two'?Math.min(b,24-N):b,a=kind==='two'?limitedMask(fast,i,j,b,L,stats):(fast?mask32(fast,i,j,b,stats):(split?mask64(split[0],split[1],i,j,b,stats):mask(g,i,j,b,stats,false)));if(kind==='two'&&stats.pairs%128===0){let v=mask32(fast,i,j,b,{pairs:0})&((1<<(L+1))-2);if(v!==a)throw Error('limited mask mismatch');stats.maskLimitedAudit++}C.set(k,a)}return C.get(k)}
let best=null;for(let v=N-1;v>=0;v--)if(need&B[v]){let moves=[],limit=best?best.length:Infinity,nb=g[v]|(v===0?B[b]:v===b?B[0]:0n);
outer:for(let j=0;j<N;j++)if(j!==v&&!(sat&B[j])){let A=M(v,j);if(A&2){moves.push([v,j,-1,0,0,0]);if(moves.length>=limit)break}A&=~2;if(!A)continue;for(let i=0;i<j;i++)if(i!==v&&!(sat&B[i])){let C=M(v,i)&~2,D=M(i,j)&~2;if(!C||!D)continue;for(let z=2;z<=b;z++)if(C&(1<<z))for(let y=2;y<=b;y++)if(A&(1<<y))for(let x=1;x<Math.min(z,y);x++)if(z+y-2*x<=b&&(D&(1<<(z+y-2*x)))){if(kind==='two'&&N+z+y-x-2>23){stats.orderRejectedMoves++;continue}if(deg(nb)===2&&(nb&B[i])&&(nb&B[j])){stats.singletonRepair++;continue}moves.push([v,i,j,x,z-x,y-x]);if(moves.length>=limit)break outer}}}
if(!moves.length){best=[];break}if(!best||moves.length<best.length)best=moves}
if(!best.length){stats.leaves++;continue}
for(let l=best.length-1;l>=0;l--){let[v,i,j,x,y,z]=best[l],h=g.slice();if(j<0){edge(h,v,i);stats.chords++}else{trip(h,v,i,j,x,y,z);stats.tripods++}todo.push([d+1,h])}
}let pending=todo.map(([d,g])=>[d,g.map(x=>x.toString(16))]);if(stats.calls+pending.length!==1+stats.chords+stats.tripods)throw Error("checkpoint count");return{b,kind,stats,pending,done:pending.length===0,ms:Date.now()-start}}
return{seed,run};
})();
const fs=require("fs");const [mode,a,b,c]=process.argv.slice(2);let ck,out,time;if(mode==="seed"){ck=engine.seed(Number(a),"two");out=b;time=Number(c)||75000}else if(mode==="resume"){ck=JSON.parse(fs.readFileSync(a,"utf8"));out=b;time=Number(c)||75000}else throw Error("seed <b> <output> [ms] | resume <checkpoint> <output> [ms]");let v=engine.run(ck,time);fs.writeFileSync(out,JSON.stringify(v));console.log(JSON.stringify({...v,pending:v.pending.length}));
