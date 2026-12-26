function pinnedSeam(rows,b,pA,pB,saveOrder=false){
 let a=rows.length,N=1<<a,U=new Uint16Array(N),D0=new Uint8Array(N).fill(255),D1=new Uint8Array(N).fill(255),P0=new Int8Array(N).fill(-1),P1=new Int8Array(N).fill(-1),pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
 D0[0]=a;
 for(let T=0;T<N;T++){if(T){let bit=T&-T;U[T]=U[T^bit]|rows[31-Math.clz32(bit)]}
 if(!(T&pA)){let w=Math.max(D0[T],a-pc(T)+pc(U[T]|pB));if(w<D1[T]){D1[T]=w;P1[T]=-2}}
 for(let z=(N-1)^T;z;z&=z-1){let bit=z&-z,i=31-Math.clz32(bit),S=T|bit,u=U[T]|rows[i],w=Math.max(D0[T],a-pc(T)+pc(u));if(w<D0[S]){D0[S]=w;P0[S]=i}
 w=Math.max(D1[T],a-pc(T)+pc(u|pB));if(w<D1[S]){D1[S]=w;P1[S]=i}}
 }
 let capacity=Math.max(b,D1[N-1]);if(!saveOrder)return capacity;
 let T=N-1,flag=1,order=[],pin=null;while(T||flag){let i=(flag?P1:P0)[T];if(i===-2){pin=T;flag=0;continue}if(i<0)throw Error("missing predecessor");order.push(i);T^=1<<i}order.reverse();return{capacity,order,pin}
}
function brutePinned(rows,b,pA,pB){let a=rows.length,all=(1<<a)-1,pc=x=>{let n=0;while(x){x&=x-1;n++}return n},best=255;
 function rec(order,used){if(used===all){for(let r=0;r<=a;r++){let U=0,T=0,cap=a,ok=true,pin=false;for(let j=0;j<=a;j++){if(j===r){if(T&pA){ok=false;break}U|=pB;cap=Math.max(cap,a-j+pc(U));pin=true}if(j<a){let v=order[j];U|=rows[v];cap=Math.max(cap,a-j+pc(U));T|=1<<v}}if(ok)best=Math.min(best,Math.max(cap,b))}return}for(let i=0;i<a;i++)if(!(used>>i&1))rec([...order,i],used|1<<i)}rec([],0);return best}
function controls(count){let seed=0x8c4b49f1,rng=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0};let raised=0;for(let n=0;n<count;n++){let a=1+rng()%6,b=1+rng()%6,R=Array.from({length:a},()=>rng()&((1<<b)-1)),pA=rng()&((1<<a)-1),pB=rng()&((1<<b)-1),x=pinnedSeam(R,b,pA,pB,true),y=brutePinned(R,b,pA,pB);if(x.capacity!==y)throw Error("mismatch "+JSON.stringify({R,b,pA,pB,x,y}));if(x.capacity>pinnedSeam(R,b,0,0))raised++}return{count,raised,example:pinnedSeam([43,59,24],6,3,52,true)}}
function pinnedCubicCensus(Ks,maxEndpoint=7){
 let stats={};for(let k of Ks)stats[k]={k,seams:0,candidateTriangles:0,one:0,two:0,localTarget:0,success:0,fail:0,oneFail:0,twoFail:0,examples:[],bySize:{},deletedOne:0,deletedTwo:0};
 const maxK=Math.max(...Ks),pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
 function visit(rows,b,k){
 let a=rows.length,S=stats[k];if(!S)return;S.seams++;let col=Array(b).fill(0),E=[];
 for(let i=0;i<a;i++)for(let j=0;j<b;j++)if(rows[i]>>j&1){col[j]|=1<<i;E.push([i,j])}
 let tri=[];function add(apex,u,v,left){let mask=left?(1<<apex)|(1<<(a+u))|(1<<(a+v)):(1<<(a+apex))|(1<<u)|(1<<v);
 let ee=left?[[apex,u],[apex,v]]:[[u,apex],[v,apex]],base=left?[a+u,a+v]:[u,v];tri.push({mask,ee,base})}
 for(let i=0;i<a;i++)for(let u=0;u<b;u++)if(rows[i]>>u&1&&pc(col[u])<=2)for(let v=u+1;v<b;v++)if(rows[i]>>v&1&&pc(col[v])<=2)add(i,u,v,true);
 for(let j=0;j<b;j++)for(let u=0;u<a;u++)if(col[j]>>u&1&&pc(rows[u])<=2)for(let v=u+1;v<a;v++)if(col[j]>>v&1&&pc(rows[v])<=2)add(j,u,v,false);
 S.candidateTriangles+=tri.length;
 function localTarget(T){let n=a+b,G=Array(n).fill(0);for(let [u,v] of E){G[u]|=1<<(a+v);G[a+v]|=1<<u}for(let q of T){let[u,v]=q.base;G[u]|=1<<v;G[v]|=1<<u}
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(pc(G[i]&G[j])>=2)return true;
 function dfs(s,v,seen,l){if(l>=8)return false;for(let z=G[v];z;z&=z-1){let u=31-Math.clz32(z&-z);if(u===s&&l+1===8)return true;if(u>s&&!(seen>>u&1)&&dfs(s,u,seen|1<<u,l+1))return true}return false}for(let s=0;s<n;s++)if(dfs(s,s,1<<s,0))return true;return false}
 function test(T){if(T.length===1)S.one++;else S.two++;if(localTarget(T)){S.localTarget++;return}
 let found=null;function deletion(F){let R=rows.slice(),pA=0,pB=0;for(let [u,v] of F){R[u]&=~(1<<v);pA|=1<<u;pB|=1<<v}let cap=pinnedSeam(R,b,pA,pB);if(cap<=7){found={F,cap};return true}return false}
 if(T.length===1){for(let e of T[0].ee){if(deletion([e]))break;for(let f of E)if(f[0]!==e[0]||f[1]!==e[1])if(deletion([e,f]))break;if(found)break}}
 else for(let e of T[0].ee){for(let f of T[1].ee)if(deletion([e,f]))break;if(found)break}
 if(found){S.success++;if(found.F.length===1)S.deletedOne++;else S.deletedTwo++}else{S.fail++;if(T.length===1)S.oneFail++;else S.twoFail++;let z=a+":"+b;S.bySize[z]=(S.bySize[z]||0)+1;if(S.examples.length<40)S.examples.push({rows:rows.slice(),b,triangles:T})}}
 for(let i=0;i<tri.length;i++){test([tri[i]]);for(let j=i+1;j<tri.length;j++)if(!(tri[i].mask&tri[j].mask))test([tri[i],tri[j]])}
 }
 for(let a=1;a<=maxEndpoint;a++)for(let b=a;b<=maxEndpoint;b++){let R=[],full=(1<<b)-1,col=Array(b).fill(0);let M=Array.from({length:1<<b},(_,i)=>i).filter(x=>x&&pc(x)<=3);
 function go(start,sum,union){let left=a-R.length;if(!left){if(union===full&&stats[sum])visit(R,b,sum);return}if(sum+left>maxK||pc(full^union)>maxK-sum)return;
 for(let j=start;j<M.length;j++){let v=M[j],w=pc(v);if(sum+w+left-1>maxK)continue;if(R.some(u=>pc(u&v)>=2))continue;let ok=true;for(let x=0;x<b;x++)if(v>>x&1&&col[x]>=3)ok=false;if(!ok)continue;R.push(v);for(let x=0;x<b;x++)if(v>>x&1)col[x]++;go(j,sum+w,union|v);for(let x=0;x<b;x++)if(v>>x&1)col[x]--;R.pop()}}
 go(0,0,0)
 }return stats}

function cachedPinnedCubicCensus(Ks,maxEndpoint=7){
 let stats={};for(let k of Ks)stats[k]={k,seams:0,candidateTriangles:0,one:0,two:0,localTarget:0,success:0,fail:0,oneFail:0,twoFail:0,examples:[],bySize:{},deletedOne:0,deletedTwo:0};
 const maxK=Math.max(...Ks),pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
 function visit(rows,b,k){
 let a=rows.length,S=stats[k];if(!S)return;S.seams++;let col=Array(b).fill(0),E=[];
 for(let i=0;i<a;i++)for(let j=0;j<b;j++)if(rows[i]>>j&1){col[j]|=1<<i;E.push([i,j])}
 let tri=[];function add(apex,u,v,left){let mask=left?(1<<apex)|(1<<(a+u))|(1<<(a+v)):(1<<(a+apex))|(1<<u)|(1<<v);
 let ee=left?[[apex,u],[apex,v]]:[[u,apex],[v,apex]],base=left?[a+u,a+v]:[u,v];tri.push({mask,ee,base})}
 for(let i=0;i<a;i++)for(let u=0;u<b;u++)if(rows[i]>>u&1&&pc(col[u])<=2)for(let v=u+1;v<b;v++)if(rows[i]>>v&1&&pc(col[v])<=2)add(i,u,v,true);
 for(let j=0;j<b;j++)for(let u=0;u<a;u++)if(col[j]>>u&1&&pc(rows[u])<=2)for(let v=u+1;v<a;v++)if(col[j]>>v&1&&pc(rows[v])<=2)add(j,u,v,false);
 S.candidateTriangles+=tri.length;const deletionCache=new Map;let reachA=1,reachB=0,old=-1;while(old!==reachA){old=reachA;for(let i=0;i<a;i++)if(reachA>>i&1)reachB|=rows[i];for(let i=0;i<a;i++)if(rows[i]&reachB)reachA|=1<<i}let connected=reachA===(1<<a)-1&&reachB===(1<<b)-1;if(connected)S.connectedSeams=(S.connectedSeams||0)+1;
 function localTarget(T){let n=a+b,G=Array(n).fill(0);for(let [u,v] of E){G[u]|=1<<(a+v);G[a+v]|=1<<u}for(let q of T){let[u,v]=q.base;G[u]|=1<<v;G[v]|=1<<u}
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(pc(G[i]&G[j])>=2)return true;
 function dfs(s,v,seen,l){if(l>=8)return false;for(let z=G[v];z;z&=z-1){let u=31-Math.clz32(z&-z);if(u===s&&l+1===8)return true;if(u>s&&!(seen>>u&1)&&dfs(s,u,seen|1<<u,l+1))return true}return false}for(let s=0;s<n;s++)if(dfs(s,s,1<<s,0))return true;return false}
 function test(T){if(T.length===1)S.one++;else S.two++;let found=null;function deletion(F){let key=F.map(([u,v])=>u*b+v).sort((a,b)=>a-b).join(","),cached=deletionCache.get(key);if(cached!==undefined){if(cached<=7){found={F,cap:cached};return true}return false}let R=rows.slice(),pA=0,pB=0;for(let [u,v] of F){R[u]&=~(1<<v);pA|=1<<u;pB|=1<<v}let cap=pinnedSeam(R,b,pA,pB);deletionCache.set(key,cap);if(cap<=7){found={F,cap};return true}return false}
 if(T.length===1){for(let e of T[0].ee){if(deletion([e]))break;for(let f of E)if(f[0]!==e[0]||f[1]!==e[1])if(deletion([e,f]))break;if(found)break}}
 else for(let e of T[0].ee){for(let f of T[1].ee)if(deletion([e,f]))break;if(found)break}
 if(!found&&localTarget(T)){S.localTarget++;return}if(found){S.success++;if(found.F.length===1)S.deletedOne++;else S.deletedTwo++}else{S.fail++;if(connected)S.connectedFail=(S.connectedFail||0)+1;if(T.length===1)S.oneFail++;else S.twoFail++;let z=a+":"+b;S.bySize[z]=(S.bySize[z]||0)+1;if(S.examples.length<40)S.examples.push({rows:rows.slice(),b,triangles:T})}}
 for(let i=0;i<tri.length;i++){test([tri[i]]);for(let j=i+1;j<tri.length;j++)if(!(tri[i].mask&tri[j].mask))test([tri[i],tri[j]])}
 }
 for(let a=1;a<=maxEndpoint;a++)for(let b=a;b<=maxEndpoint;b++){let R=[],full=(1<<b)-1,col=Array(b).fill(0);let M=Array.from({length:1<<b},(_,i)=>i).filter(x=>x&&pc(x)<=3);
 function go(start,sum,union){let left=a-R.length;if(!left){if(union===full&&stats[sum])visit(R,b,sum);return}if(sum+left>maxK||pc(full^union)>maxK-sum)return;
 for(let j=start;j<M.length;j++){let v=M[j],w=pc(v);if(sum+w+left-1>maxK)continue;if(R.some(u=>pc(u&v)>=2))continue;let ok=true;for(let x=0;x<b;x++)if(v>>x&1&&col[x]>=3)ok=false;if(!ok)continue;R.push(v);for(let x=0;x<b;x++)if(v>>x&1)col[x]++;go(j,sum+w,union|v);for(let x=0;x<b;x++)if(v>>x&1)col[x]--;R.pop()}}
 go(0,0,0)
 }return stats}

const r={controls:controls(2500),seams6:pinnedCubicCensus([3,4,5,6,7,8],6),seams7:pinnedCubicCensus([7,8],7),seams9:cachedPinnedCubicCensus([9],6)};
console.log(JSON.stringify(r,null,2));
