// Verify the explicit 92-vertex, 22-port local grammar witness and bounded serial control.
// This is not a minimum-degree-three graph: 22 labelled external stubs remain.
function verify(A){
 const pow=x=>x>=4&&(x&(x-1))===0;
 const mask=a=>a.reduce((m,x)=>m|1n<<BigInt(x),0n);
 const vals=x=>{let r=[];for(;x;x&=x-1n)r.push((x&-x).toString(2).length-1);return r};
 function sum(a,b){let z=0n;for(let v of vals(b))z|=a<<BigInt(v);return z}
 const assert=(a,m)=>{if(!a)throw Error(m)};
 function ring(G){let adj=[],ports=[];for(let q of G){let s=adj.length;ports.push(q.p.map(a=>a+s));for(let a of q.adj)adj.push(a.map(x=>x+s))}for(let i=0;i<G.length;i++){let a=ports[i][1],b=ports[(i+1)%G.length][0];adj[a].push(b);adj[b].push(a)}return {adj,p:ports.flatMap(x=>x.slice(2))}}
 function same(a,b){return JSON.stringify(a)===JSON.stringify(b)}
 function check(G){let d=Array(G.adj.length).fill(0);for(let u of G.p)d[u]++;for(let i=0;i<G.adj.length;i++){let a=G.adj[i];assert(!a.includes(i)&&new Set(a).size===a.length&&a.every(j=>G.adj[j].includes(i))&&a.length+d[i]===3,"not simple cubic port graph")}let seen=new Set([0]),Q=[0];for(let i=0;i<Q.length;i++)for(let j of G.adj[Q[i]])if(!seen.has(j)){Q.push(j);seen.add(j)}assert(seen.size===G.adj.length,"not connected");return {n:G.adj.length,b:G.p.length,edges:G.adj.reduce((s,a)=>s+a.length,0)/2}}
 function pathData(G,i,j){let D={},P=new Map,a=G.p[i],b=G.p[j];function rec(v,m,l){if(v===b){D[l]=(D[l]||0)+1;P.set(m,l);return}for(let u of G.adj[v])if(!(m&(1n<<BigInt(u))))rec(u,m|1n<<BigInt(u),l+1)}rec(a,1n<<BigInt(a),0);return{D,P:[...P],M:mask(Object.keys(D).map(Number))}}
 function cycles(G){let result=new Set,count=0,visits=0;for(let s=0;s<G.adj.length;s++){function rec(v,m,l){for(let u of G.adj[v]){if(u===s){if(l>=2){result.add(l+1);count++}continue}if(u<s||m&(1n<<BigInt(u)))continue;visits++;rec(u,m|(1n<<BigInt(u)),l+1)}}rec(s,1n<<BigInt(s),0)}const lengths=[...result].sort((a,b)=>a-b);assert(lengths.every(x=>!pow(x)),"dyadic inside module");return {lengths,count:count/2,visits}}
 const stats={};for(let k of ["Q","N6","N8","G"])stats[k]={...check(A[k]),...(k==="G"?{}:cycles(A[k]))};
 assert(same(ring([A.N6,A.N8,A.N8,A.N8]),A.G),"top ring mismatch");
 for(let [k,L] of [["N6",A.source6],["N8",A.source8]]){let q=ring(L);assert(same(q.adj,A[k].adj)&&same(q.p.slice().sort((a,b)=>a-b),A[k].p.slice().sort((a,b)=>a-b)),"first square construction mismatch")}
 const q6=ring(A.Q6src);assert(A.source8.some(x=>same(x.adj,q6.adj)),"six-port triangle source mismatch");
 function convolve(a,b){let D={};for(let [i,n] of Object.entries(a))for(let [j,m] of Object.entries(b)){let k=+i+ +j;D[k]=(D[k]||0)+n*m}return D}
 const q=pathData(A.N6,0,1).D,p=pathData(A.N8,0,1).D;
 assert(same(Object.keys(q).map(Number),[5,6]),"six-port turn");assert(same(Object.keys(p).map(Number),[5,6,14,15,16,17]),"eight-port turn");
 let cross=Object.fromEntries(Object.entries(convolve(convolve(q,p),convolve(p,p))).map(([x,y])=>[+x+4,y]));assert(Object.keys(cross).every(x=>!pow(Number(x))),"dyadic crossing");
 let crossCount=Object.values(cross).reduce((a,b)=>a+b,0),cycleCount=crossCount+stats.N6.count+3*stats.N8.count;
 // Two-link serial transitions: old exposed menu M glues to in-turn S;
 // retained out-turn U becomes U union (M+v), where v is the sum of two
 // vertex-disjoint connecting local paths plus two connectors.
 let T=[],I=[];
 for(let k of ["Q","N6","N8"]){let G=A[k],d=G.p.length,PM=new Map,pairs=[];
  function path(i,j){let ky=[Math.min(i,j),Math.max(i,j)].join(",");if(!PM.has(ky))PM.set(ky,pathData(G,i,j));return PM.get(ky)}
  for(let i=0;i<d;i++)for(let j=i+1;j<d;j++){let m=path(i,j).M;pairs.push([i,j,m]);I.push({k,p:[i,j],m,n:G.adj.length,b:d})}
  let D=new Map;for(let [a,b,S] of pairs)for(let [c,e,U] of pairs)if(new Set([a,b,c,e]).size===4){let v=0n;for(let [x,y] of [[a,b],[b,a]])for(let [m,l] of path(c,x).P)for(let [n,r] of path(e,y).P)if(!(m&n))v|=1n<<BigInt(l+r+2);let z=[S,U,v].join(",");if(!D.has(z))D.set(z,{k,in:[a,b],out:[c,e],S,U,v,order:G.adj.length,ports:d})}T.push(...D.values());
 }
 const safe=(m,S)=>{let a=sum(m,S)<<2n;for(let p=4;p<=a.toString(2).length;p*=2)if(a&(1n<<BigInt(p)))return false;return true};
 let front=new Map;for(let t of I){let old=front.get(t.m);if(!old||t.b>old.b||t.b===old.b&&t.n>old.n)front.set(t.m,{...t,chain:[{k:t.k,p:t.p}]})}
 let serial=[];for(let step=1;step<=5;step++){let B=new Map,count=0;for(let a of front.values())for(let t of T)if(safe(a.m,t.S)){count++;let m=t.U|sum(a.m,t.v),n=a.n+t.order,b=a.b+t.ports-4,info={m,n,b,chain:[...a.chain,{k:t.k,in:t.in,out:t.out}]};let old=B.get(m);if(!old||b>old.b||b===old.b&&n>old.n)B.set(m,info)}serial.push({step,states:B.size,count,maxN:Math.max(0,...[...B.values()].map(x=>x.n)),maxB:Math.max(0,...[...B.values()].map(x=>x.b))});front=B}
 assert(serial[4].states===0,"serial fifth-step frontier");
 return {stats,turn6:q,turn8:p,cross,cycleCount,crossCount,transitions:T.length,serial};
}

const fs=require("node:fs"),path=require("node:path");
console.log(JSON.stringify(verify(JSON.parse(fs.readFileSync(path.join(__dirname,"Square22PoleWitness.json"),"utf8"))),null,2));
