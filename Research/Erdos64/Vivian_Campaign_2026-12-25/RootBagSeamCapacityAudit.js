function seam(rows,b){let a=rows.length,N=1<<a,U=new Uint16Array(N),D=new Uint8Array(N).fill(255),parent=new Int8Array(N).fill(-1),pc=x=>{let n=0;while(x){x&=x-1;n++}return n};D[0]=a;for(let t=1;t<N;t++){let low=t&-t,j=31-Math.clz32(low);U[t]=U[t^low]|rows[j];let cost=a-pc(t)+1+pc(U[t]);for(let x=t;x;x&=x-1){let bit=x&-x,k=31-Math.clz32(bit),d=Math.max(D[t^bit],cost);if(d<D[t]){D[t]=d;parent[t]=k}}}let order=[];for(let t=N-1;t;t^=1<<parent[t])order.push(parent[t]);order.reverse();return {capacity:Math.max(b,D[N-1]),order}}
function census(maxA,maxB,ks){let pc=x=>{let n=0;while(x){x&=x-1;n++}return n},result={};for(let k of ks)result[k]={k,total:0,fail:0,connected:0,connectedFail:0,examples:[],bySize:{},byCapacity:{}};
 function comps(rows,b){let a=rows.length,seen=0,isolate=0,components=0;for(let i=0;i<a;i++)if(!(seen>>i&1)){let L=1<<i,R=0,prev=-1;while(prev!==L){prev=L;for(let x=0;x<a;x++)if(L>>x&1)R|=rows[x];for(let x=0;x<a;x++)if(rows[x]&R)L|=1<<x}seen|=L;components++;if(pc(L)===1&&pc(R)===1)isolate++}return{components,isolate}}
 for(let a=1;a<=maxA;a++)for(let b=a;b<=maxB;b++){let full=(1<<b)-1,rows=[],weights=Array.from({length:1<<b},(_,x)=>pc(x)),maxK=Math.max(...ks);
 function rec(start,sum,union){let left=a-rows.length;if(!left){if(union!==full||!result[sum])return;let r=result[sum],s=seam(rows,b),c=comps(rows,b),key=a+":"+b;r.total++;if(c.components===1)r.connected++;r.byCapacity[s.capacity]=(r.byCapacity[s.capacity]||0)+1;if(!r.bySize[key])r.bySize[key]=[0,0,0,0];let f=r.bySize[key];f[0]++;if(c.components===1)f[2]++;if(s.capacity>7){r.fail++;f[1]++;if(c.components===1){r.connectedFail++;f[3]++}if(r.examples.length<32||c.components===1&&r.examples.filter(x=>x.connected).length<12)r.examples.push({rows:rows.slice(),b,capacity:s.capacity,connected:c.components===1,components:c.components,isolate:c.isolate})}return}
 if(sum+left>maxK||pc(full^union)>maxK-sum)return;for(let v=start;v<=full;v++){let w=weights[v];if(sum+w+left-1>maxK)continue;rows.push(v);rec(v,sum+w,union|v);rows.pop()}}rec(1,0,0)
 }return result}

function connectedSeamAudit(ks){
 let res={};for(let k of ks)res[k]={k,connected:0,fail:0,witness:null};
 let pc=x=>{let c=0;for(;x;x&=x-1)c++;return c},maxK=Math.max(...ks);
 function connected(rows,b){let reachA=1,reachB=0,old=-1;while(old!==reachA){old=reachA;for(let i=0;i<rows.length;i++)if(reachA>>i&1)reachB|=rows[i];for(let i=0;i<rows.length;i++)if(rows[i]&reachB)reachA|=1<<i}return reachA===(1<<rows.length)-1&&reachB===(1<<b)-1}
 function orderExists(rows,b){let a=rows.length,seen=new Uint8Array(1<<a);function visit(T,nb){if(T===(1<<a)-1)return true;if(seen[T])return false;seen[T]=1;for(let i=0;i<a;i++)if(!(T>>i&1)){let n=nb|rows[i];if(a-pc(T)+pc(n)<=7&&visit(T|1<<i,n))return true}return false}return visit(0,0)}
 for(let a=1;a<=6;a++)for(let b=a;b<=6;b++){let full=(1<<b)-1,rows=[],weights=Array.from({length:1<<b},(_,i)=>pc(i));
 function enumerate(start,edges,union){let q=a-rows.length;if(!q){if(union!==full||!res[edges]||!connected(rows,b))return;let r=res[edges];r.connected++;if(!orderExists(rows,b)){r.fail++;if(!r.witness)r.witness={rows:rows.slice(),b}}return}
 if(edges+q>maxK||pc(full^union)>maxK-edges)return;for(let m=start;m<=full;m++){let z=weights[m];if(edges+z+q-1>maxK)continue;rows.push(m);enumerate(m,edges+z,union|m);rows.pop()}}enumerate(1,0,0)
 }return res
}
const first=census(6,6,[7,8,9]),second=census(6,6,[10,11,12]),independent=connectedSeamAudit([7,8,9,10,11,12]);
for(let k=7;k<=12;k++){let a=(first[k]||second[k]),b=independent[k];if(a.connected!==b.connected||a.connectedFail!==b.fail)throw Error("independent connected census mismatch")}
console.log(JSON.stringify({census:{...first,...second},independent},null,2))
