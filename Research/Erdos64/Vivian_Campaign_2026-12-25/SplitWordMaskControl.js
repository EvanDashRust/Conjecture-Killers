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

const fs=require("fs"),p=JSON.parse(fs.readFileSync(process.argv[2]||"OrdinaryGeneral20First.json","utf8")).pending;let seed=192;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}let st={pairs:0,literal:0},checked=0,high=0,shifted=0;for(let t=0;t<2500;t++){let g=p[rnd(p.length)][1].map(x=>BigInt("0x"+x)),n=g.length,u=rnd(n),v=rnd(n-1);if(v>=u)v++;let a=g.map(x=>Number(x&0xffffffffn)|0),z=g.map(x=>Number(x>>32n)|0);if(mask64(a,z,u,v,20,st)!==mask(g,u,v,20,st,false))throw Error("split mismatch");checked++;if(n>32&&(u>=32||v>=32))high++;if(n<32&&n>=3&&t<1000){let perm=Array.from({length:n},(_,i)=>i===0||i===20?i:(i===u||i===v)?i+32:i),H=Array(64).fill(0n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(g[i]&(1n<<BigInt(j)))H[perm[i]]|=1n<<BigInt(perm[j]);let a=H.map(x=>Number(x&0xffffffffn)|0),z=H.map(x=>Number(x>>32n)|0);if(mask64(a,z,perm[u],perm[v],20,st)!==mask(g,u,v,20,st,false))throw Error("shift");shifted++}}console.log(JSON.stringify({checked,high,shifted}));
