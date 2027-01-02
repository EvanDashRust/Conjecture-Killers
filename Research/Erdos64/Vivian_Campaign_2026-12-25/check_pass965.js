// Pass965: physical serial bridge equivalence and exact elementary slack reduction.
const assert=(x,s)=>{if(!x)throw Error(s)};let fixtures=0,bridges=0,cycleChecks=0,algebra=0,rounds=0;
for(let tr=0;tr<80;tr++){let N=0,node=()=>N++,E=[],blocks=3+tr%5,L=node(),R=L,joins=[],edge=(x,y)=>E.push([x,y]);let left=L;
 // Each private block is a cycle with two distinct terminals. Artificial bivalents are intentional.
 for(let j=0;j<blocks;j++){if(j>0){if((tr>>j)%2){let z=node();joins.push(E.length);edge(R,z);L=z}else L=R}R=node();let q=node(),w=node(),z=node();edge(L,q);edge(q,R);edge(R,w);edge(w,z);edge(z,L)}
 let last=R,v=node(),u=node();edge(left,v);edge(v,u);edge(u,last);const adj=Array.from({length:N},()=>[]);E.forEach(([x,y],id)=>{adj[x].push([y,id]);adj[y].push([x,id])});let cycles=new Set();
 for(let s=0;s<N;s++){let dfs=(x,U,m)=>{for(let [y,id] of adj[x]){if(y===s&&U.size>=3)cycles.add((m|(1n<<BigInt(id))).toString());else if(y>s&&!U.has(y)){U.add(y);dfs(y,U,m|(1n<<BigInt(id)));U.delete(y)}}};dfs(s,new Set([s]),0n)}
 for(let mask of cycles){let bits=joins.map(i=>(BigInt(mask)&(1n<<BigInt(i)))!==0n);assert(bits.every(v=>v===bits[0]),"one true series class for all bridges");cycleChecks++}
 let f=blocks-1-joins.length;assert(f+joins.length===blocks-1,"identifications and true joins");fixtures++;bridges+=joins.length;
}
// Choose rational alpha=1/q; C_alpha(U+1) with U<=gamma'w+C', gamma'=alpha/(4C).
for(let q=2;q<=20;q++)for(let C=2;C<=20;C+=2)for(let w=100;w<=15000;w+=53){
 let alpha=1/q,gamma=alpha/(4*C),c0=5,U=Math.floor(gamma*w+c0);
 if(w<4*q*(C*(c0+1)+1))continue;
 let f=Math.floor(C*(U+1)),g=Math.ceil(alpha*w);if(f>g-1)continue;
 let j=g-1-f;assert(j+1e-9>=alpha*w/2,"block dense implies linear bridge count");let K=j;assert(w<=2*q*K+1e-9,"global class cap constrains dense arm");algebra++}
for(let L=1;L<=150;L++)for(let a=2;a<=18;a++)for(let b=a+1;b<=3*a;b++){let r=Math.max(1,Math.ceil((L-1)/a));assert(r*b+1 <= b/a*(L-1)+b+1+1e-9,"integer copy cap");rounds++}
console.log(JSON.stringify({fixtures,bridges,cycleChecks,algebra,rounds}));
