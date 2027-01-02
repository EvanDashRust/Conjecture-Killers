// Pass 1021. Exact finite owner reconnection certificate, no solver.
"use strict";
function assert(b,s){if(!b)throw Error(s);}
function* perms(A){if(!A.length){yield [];return;}for(let i=0;i<A.length;i++)for(const q of perms(A.filter((_,j)=>j!==i)))yield [A[i],...q];}
function supports(edges){const C=[];for(let mask=1;mask<1<<edges.length;mask++){const d=[];let ok=true;for(let i=0;i<edges.length&&ok;i++)if(mask>>i&1)for(const v of edges[i])if((d[v]=(d[v]??0)+1)>2)ok=false;if(ok&&d.every(v=>v===0||v===2))C.push(mask);}return C;}
function switched(E,order,mask){const a=order.filter(i=>mask>>i&1),n=a.length,first=[],M=new Int8Array(2*n);for(let i=0;i<n;i++)for(let j=0;j<2;j++){const v=E[a[i]][j];if(first[v]===undefined)first[v]=2*i+j;else{const x=first[v];M[x]=2*i+j;M[2*i+j]=x;}}let seen=0,x=0,c=0;while(!(seen>>x&1)){seen|=1<<x;const y=M[x];seen|=1<<y;c+=2;x=y%2===0?(y+2*n-1)%(2*n):(y+1)%(2*n);}return c===2*n;}
function size(s){return s.toString(2).replace(/0/g,"").length;}
function run(){
 const cube=[];for(let i=0;i<8;i++)if(size(i)%2===0)for(let b=0;b<3;b++)cube.push([i,i^(1<<b)]);
 const C=supports(cube),small=C.filter(s=>size(s)<=6),big=C.filter(s=>size(s)===8),by=cube.map((_,i)=>small.filter(s=>s>>i&1));
 const P=[0];let nodes=0,full=0,hist={},surv=0;
 function dfs(U){nodes++;if(P.length===12){full++;const k=big.filter(s=>switched(cube,P,s)).length;hist[k]=(hist[k]??0)+1;if(!k)surv++;return;}for(let i=1;i<12;i++)if(!(U>>i&1)){const q=U|1<<i;P.push(i);if(!by[i].some(s=>(s&q)===s&&switched(cube,P,s)))dfs(q);P.pop();}}
 dfs(1);assert(nodes===1578254&&full===120&&hist[4]===120&&!surv,"cube exhaustive");
 const fusedOrder=[0,9,4,2,10,6,8,7,11,3,5,1],fusedMask=(1<<0)|(1<<9);const permitted=C.filter(s=>(s&fusedMask)!==fusedMask);assert(permitted.every(s=>!switched(cube,fusedOrder,s)),"fusion control");
 const edges=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)edges.push([i,j]);const cc=supports(edges),dyadic={};let controls=0;
 for(let mask=0;mask<64;mask++){const es=edges.map((e,i)=>mask>>i&1?e.slice().reverse():e);for(const p of perms([0,1,2,3,4,5])){if(cc.some(s=>switched(es,p,s)))continue;controls++;
   const adj=Array.from({length:16},()=>[]),add=(u,v)=>{adj[u].push(v);adj[v].push(u)};
   for(let i=0;i<11;i++)add(i,i+1);p.forEach((ei,i)=>es[ei].forEach((x,j)=>add(2*i+j,12+x)));
   function has(L){for(let s=0;s<16;s++){function go(u,d,seen){if(d===L)return adj[u].includes(s);for(const v of adj[u])if(v>s&&!(seen>>v&1)&&go(v,d+1,seen|1<<v))return true;return false;}if(go(s,1,1<<s))return true;}return false;}
   const k=has(4)?"C4":has(8)?"C8":has(16)?"C16":"none";dyadic[k]=(dyadic[k]??0)+1;
 }}
 assert(controls===1104&&dyadic.C4===1056&&dyadic.C8===48&&!dyadic.none,"cubic-star block controls");
 return {cube,eligible:C.length,small:small.length,big:big.length,nodes,full,hist,surv,fusedOrder,permittedWithFusion:permitted.length,cubicStarControls:controls,dyadic};
}
if(typeof console!=="undefined")console.log(JSON.stringify(run(),null,2));
