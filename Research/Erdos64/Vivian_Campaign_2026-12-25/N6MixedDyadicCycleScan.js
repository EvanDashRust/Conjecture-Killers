// Mixed compressed-incidence dyadic-cycle unit scan. 
const fs=require("node:fs"),path=require("node:path"),raw=JSON.parse(fs.readFileSync(path.join(__dirname,"CorrectedTurnMenus.json"),"utf8"));
const mask=a=>a.reduce((s,x)=>s|1n<<BigInt(x),0n),vals=x=>{let r=[];for(;x;x&=x-1n)r.push((x&-x).toString(2).length-1);return r};
const sum=(x,y)=>{let z=0n;for(let a of vals(y))z|=x<<BigInt(a);return z};
const minimal=A=>{let r=[];for(let [,x] of [...new Set(A)].map(x=>[vals(x).length,x]).sort((a,b)=>a[0]-b[0]))if(!r.some(y=>(x&y)===y))r.push(x);return r};
const A=[2,3,4,10,11,12],B=[5,6,7,8,9,10,11,12],N={A,B},units=[];
for(let d in raw)for(let [t,L] of Object.entries(N))for(let M of raw[d])units.push({d,t,M,x:mask(L.flatMap(a=>M.map(b=>a+b+2)))});
let D=[mask(A.map(x=>x+1)),mask(B.map(x=>x+1))];for(let i=0;i<2;i++)for(let j=i;j<2;j++)units.push({d:"DD",t:i+","+j,x:sum(D[i],D[j])});
const C=minimal(units.map(u=>u.x)),P=[...new Set(C.flatMap(a=>C.map(b=>sum(a,b))))],Q=[...new Set(P.flatMap(a=>P.map(b=>sum(a,b))))];
if(C.length!==17||P.length!==138||Q.length!==1901)throw Error("count");
for(let x of Q){let a=vals(x);if(a.length!==a.at(-1)-a[0]+1||a.at(-1)-a[0]<28)throw Error("four mask interval")}
const rows=C.map(vals);
for(let a of rows)if(a.at(-1)<14||a[0]>21||a.at(-1)<3*a[0]-16||a.slice(1).some((x,i)=>x-a[i]>6))throw Error("extremal bound");
const neg=rows.filter(a=>a.at(-1)-2*a[0]<0);
if(neg.length!==1||neg[0][0]!==10||neg[0].at(-1)!==18)throw Error("negative exception");
const low=units.filter(u=>Math.max(...C.filter(x=>(u.x&x)===x).map(x=>vals(x).at(-1)))<16);
if(low.length!==2||low.some(u=>u.d!=="3"||u.M.join()!=="0"))throw Error("low upper exceptions");
console.log(JSON.stringify({rows,pairMasks:P.length,fourMasks:Q.length,minWidth:28,low:low.map(({d,t,M})=>({d,t,M}))},null,2));
