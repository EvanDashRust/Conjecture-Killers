// Usage: node SquareTurnProfileReplay.js > square-profiles.json
//        node SquareFrontierReplay.js square-profiles.json > square-frontier.json
function tupleScan(raw){
 const ds=[3,4,5,6,7],M=Object.fromEntries(ds.map(d=>[d,raw[d].map((a,i)=>({a,i,b:a.reduce((s,x)=>s|1n<<BigInt(x),0n)}))]));
 function conv(x,y){let z=0n;for(let j of x.a)z|=y.b<<BigInt(j);return z}
 function forbidden(x){let z=0n;for(let i=0;x;i++,x>>=1n)if(x&1n)for(let p=4;p<=512;p*=2)if(p>=i+4)z|=1n<<BigInt(p-i-4);return z}
 const types=["3333","3334","3335","3336","3337","3344","3345","3346","3347","3355","3357","3444","3445","3446","3447","3456","3457","4444","4445","4446","4447","4456","4457"].map(t=>t.split("").map(Number));
 // These are exactly the 23 compatible degree patterns of SquareTurnScan.js.
 const cache=new Map;function rows(a,b){let k=a+","+b;if(!cache.has(k)){let D=[];for(let x of M[a])for(let y of M[b]){let z=conv(x,y);D.push({x:x.i,y:y.i,z,t:forbidden(z)})}cache.set(k,D)}return cache.get(k)}
 let O=[];for(let [a,b,c,d] of types){let examples=[];for(let x of rows(a,b))for(let y of rows(c,d))if(!(x.z&y.t))examples.push([x.x,x.y,y.x,y.y]);O.push({d:[a,b,c,d],count:examples.length,examples})}
 if(O.reduce((s,x)=>s+x.count,0)!==2503)throw Error("safe tuple count");return O;
}
// Exact single-turn projection for one new square, using local endpoint and
// two-disjoint-path profiles from corrected old 3..7 signatures. 
function run(raw, P, safeTuples) {
 const mask=a=>a.reduce((m,x)=>m|1n<<BigInt(x),0n);
 const vals=x=>{let r=[];for(;x;x&=x-1n)r.push((x&-x).toString(2).length-1);return r};
 const bits=new Map();
 function shifts(x){let a=bits.get(x);if(!a){a=vals(x);bits.set(x,a)}return a}
 function sum(a,b){if(a===0n||b===0n)return 0n;let sa=shifts(a),sb=shifts(b);if(sa.length>sb.length){[a,b]=[b,a];sa=sb}let r=0n;for(let j of sa)r|=b<<BigInt(j);return r}
 const pop=x=>{let n=0;for(;x;x&=x-1n)n++;return n};
 const minimal=A=>{let o=[];for(let [,x] of [...new Set(A)].map(x=>[pop(x),x]).sort((a,b)=>a[0]-b[0]))if(!o.some(y=>(x&y)===y))o.push(x);return o};
 function group(q,fields){let D=new Map;for(let x of q){let v=fields.map(f=>mask(x[f])),k=v.join(","),a=D.get(k);if(!a)D.set(k,{v,min:x.n,max:x.n});else{a.min=Math.min(a.min,x.n);a.max=Math.max(a.max,x.n)}}return [...D.values()]}
 let profiles={};for(let d of [3,4,5,6,7]){
  let lookup=new Map(P[d].map(q=>[q.m.join(","),q]));
  profiles[d]=raw[d].map(a=>{let q=lookup.get(a.join(","));if(!q)throw Error("missing profile");return {m:mask(a),min:q.orders[0],max:q.orders.at(-1),end:group(q.end,["l","r"]),within:group(q.within,["inside","detour"])}});
 }
 let sets=new Map,byType={},control=new Set(),ct=0;
 const ins=(d,k,lo,hi,tag)=>{let D=sets.get(d);if(!D){D=new Map;sets.set(d,D)}let w=D.get(k);if(!w)D.set(k,{min:lo,max:hi,tag});else{w.min=Math.min(w.min,lo);w.max=Math.max(w.max,hi)}};
 for(let row of safeTuples){let d=row.d,out=d.reduce((s,x)=>s+x,0)-8,tag=d.join(""),counts={same:0,cross:0},unique=new Set();
  for(let ix of row.examples){
   let R=d.map((b,i)=>profiles[b][ix[i]]);
   let sums=Array(16).fill(1n),mins=Array(16).fill(0),maxs=Array(16).fill(0),num=Array(16).fill(0);
   for(let S=1;S<16;S++){let i=31-Math.clz32(S&-S),T=S^(1<<i);sums[S]=sum(sums[T],R[i].m);mins[S]=mins[T]+R[i].min;maxs[S]=maxs[T]+R[i].max;num[S]=num[T]+1}
   let put=(m,lo,hi)=>{if(m===0n)throw Error("empty connected turn");unique.add(m);if(tag==="3333")control.add(m);else ins(out,m,lo,hi,tag)}
   for(let i=0;i<4;i++){
    let other=15^(1<<i),R0=R[i];
    for(let w of R0.within){
     let m=w.v[0]|(sum(w.v[1],sums[other])<<4n);
     put(m,w.min+mins[other],w.max+maxs[other]);counts.same++;
    }
    for(let j=i+1;j<4;j++){
     let other=15^(1<<i)^(1<<j),R1=R[j];
     for(let x of R0.end)for(let y of R1.end){
      // A and its complement are the intermediate modules on the two arcs;
      // all four assignments occur in some cyclic ordering.
      let A=other;while(true){let B=other^A;
       let p=sum(sum(x.v[1],y.v[0]),sums[A])<<BigInt(num[A]+1);
       let q=sum(sum(x.v[0],y.v[1]),sums[B])<<BigInt(num[B]+1);
       put(p|q,x.min+y.min+mins[other],x.max+y.max+maxs[other]);counts.cross++;
       if(!A)break;A=(A-1)&other;
      }
     }
    }
   }
  }
  byType[tag]={degree:out,tuples:row.count,distinct:unique.size,...counts};ct+=counts.same+counts.cross;
 }
 const old4=new Set(raw[4].map(mask));let controlMissing=[...control].filter(x=>!old4.has(x)).map(vals);
 let result={};for(let [d,D] of sets){let A=[...D.keys()],m=minimal(A);
  let g=Infinity,gap=0,minN=Infinity,maxN=-Infinity,old=0,oldMasks=new Set((raw[d]||[]).map(mask));
  for(let x of A){let a=shifts(x),v=D.get(x);g=Math.min(g,a.at(-1)-2*a[0]);gap=Math.max(gap,...a.slice(1).map((x,i)=>x-a[i]));minN=Math.min(minN,v.min);maxN=Math.max(maxN,v.max);if(oldMasks.has(x))old++}
  result[d]={count:A.length,minN,maxN,g,gap,old,antichain:m.map(x=>({menu:shifts(x),...D.get(x)})),all:A.map(x=>({menu:shifts(x),...D.get(x)}))};
 }
 return{byType,ct,control:control.size,controlMissing,result};
}
// Exact interaction scan for old and first-new-square single-menu classes.
// A compatible pattern is a possible local gluing, not global host supply.
function interactions(raw, projection){
 const mask=a=>a.reduce((m,x)=>m|1n<<BigInt(x),0n);
 const vals=x=>{let r=[];for(;x;x&=x-1n)r.push((x&-x).toString(2).length-1);return r};
 const pop=x=>{let n=0;for(;x;x&=x-1n)n++;return n};
 const minimal=A=>{let o=[];for(let [,x] of [...new Set(A)].map(x=>[pop(x),x]).sort((a,b)=>a[0]-b[0]))if(!o.some(y=>(x&y)===y))o.push(x);return o};
 function sum(a,b){let u=vals(a),v=vals(b);if(u.length>v.length){[a,b]=[b,a];u=v}let z=0n;for(let i of u)z|=b<<BigInt(i);return z}
 let C=[];for(let d in raw)C.push({tag:"O"+d,b:Number(d),m:minimal(raw[d].map(mask))});
 for(let d in projection.result)C.push({tag:"N"+d,b:Number(d),m:projection.result[d].antichain.map(x=>mask(x.menu))});
 const maxMenu=Math.max(...C.flatMap(q=>q.m.map(a=>vals(a).at(-1)))),P=Array.from({length:20},(_,i)=>2**(i+2)).filter(x=>x<=4*maxMenu+4);
 function targ(a,k){let t=0n;for(let v of vals(a))for(let p of P)if(p>=v+k)t|=1n<<BigInt(p-v-k);return t}
 const T=new Map();for(let k=2;k<=4;k++)for(let q of C)for(let a of q.m)T.set(k+":"+a,targ(a,k));
 let PA=new Map;function pair(i,j){let k=i+","+j;if(!PA.has(k)){let D=new Map;for(let a of C[i].m)for(let b of C[j].m){let z=sum(a,b);if(!D.has(z))D.set(z,[a,b])}let A=minimal([...D.keys()]).map(x=>({z:x,m:D.get(x),t3:targ(x,3),t4:targ(x,4)}));PA.set(k,A)}return PA.get(k)}
 function witness(a){return a.map(vals)}
 let rows={2:[],3:[],4:[]},counts={2:0,3:0,4:0},totals={2:0,3:0,4:0};
 const tag=z=>z.map(i=>C[i].tag),newQ=z=>z.some(i=>C[i].tag.startsWith("N")),out=(z)=>z.reduce((s,i)=>s+C[i].b,0)-2*z.length;
 for(let i=0;i<C.length;i++)for(let j=i;j<C.length;j++){
  let z=[i,j];
  if(newQ(z)){totals[2]++;let w=null;outer:for(let a of C[i].m)for(let b of C[j].m)if(!(a&T.get("2:"+b))){w=[a,b];break outer}if(w){counts[2]++;rows[2].push({types:tag(z),output:out(z),witness:witness(w)})}}
  const A=pair(i,j);
  for(let k=j;k<C.length;k++){
   let z=[i,j,k];if(newQ(z)){totals[3]++;let w=null;outer:for(let a of A)for(let b of C[k].m)if(!(b&a.t3)){w=[...a.m,b];break outer}if(w){counts[3]++;rows[3].push({types:tag(z),output:out(z),witness:witness(w)})}}
   for(let l=k;l<C.length;l++){
    let z=[i,j,k,l];if(!newQ(z))continue;totals[4]++;let B=pair(k,l),w=null;
    outer:for(let a of A)for(let b of B)if(!(a.z&b.t4)){w=[...a.m,...b.m];break outer}
    if(w){counts[4]++;rows[4].push({types:tag(z),output:out(z),witness:witness(w)})}
   }
  }
 }
 return {classes:C.map(q=>({tag:q.tag,b:q.b,count:q.m.length})),counts,totals,rows,pairAntichains:[...PA].map(([k,v])=>({types:k.split(",").map(i=>C[Number(i)].tag),count:v.length}))};
}

const fs=require("node:fs"),path=require("node:path");
const raw=JSON.parse(fs.readFileSync(path.join(__dirname,"CorrectedTurnMenus.json"),"utf8"));
const profiles=JSON.parse(fs.readFileSync(process.argv[2]||"square-profiles.json","utf8"));
const projection=run(raw,profiles,tupleScan(raw));
const interaction=interactions(raw,projection);
console.log(JSON.stringify({projection,interaction}));
