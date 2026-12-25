// Exact degree-specific short mixed-cycle exclusions from CorrectedTurnMenus.json.
// Run node ShortMixedCycleScan.js in the campaign directory.
function run(raw) {
 const vals=x=>{let r=[];for(;x;x&=x-1n)r.push((x&-x).toString(2).length-1);return r};
 const mask=a=>a.reduce((m,x)=>m|1n<<BigInt(x+1),0n);
 const pop=x=>{let n=0;for(;x;x&=x-1n)n++;return n};
 const minimal=A=>{let o=[];for(let [,x] of [...new Set(A)].map(x=>[pop(x),x]).sort((a,b)=>a[0]-b[0]))if(!o.some(y=>(x&y)===y))o.push(x);return o};
 const sum=(x,y)=>{let z=0n;for(let j of vals(y))z|=x<<BigInt(j);return z};
 const M=Object.fromEntries(Object.entries(raw).map(([d,a])=>[d,minimal(a.map(mask))]));
 const memo=new Map([["",[1n]]]);
 function dp(ds){let k=[...ds].sort((a,b)=>a-b).join(",");if(!memo.has(k)){let [d,...D]=ds;memo.set(k,minimal(dp(D).flatMap(x=>M[d].map(y=>sum(x,y)))))}return memo.get(k)}
 const combos=(D,n)=>n===0?[[]]:D.flatMap((d,i)=>combos(D.slice(i),n-1).map(c=>[d,...c]));
 const maxTurn=Math.max(...Object.values(raw).flatMap(a=>a.map(m=>m.at(-1)+1)));
 let P=0n;for(let p=4;p<=7*maxTurn;p*=2)P|=1n<<BigInt(p);
 const result={};
 for(const [h,l] of [[2,3],[3,3],[2,4],[3,4]]) {
  let rows=[];
  for(const H of combos([6,7,8,10],h))for(const L of combos([3,4,5],l)) {
   let count=0;for(const x of dp(H))for(const y of dp(L))if(!(sum(x,y)&P))count++;
   if(!count)continue;
   const ds=[...H,...L],eligible={};
   // Pin one individual turn. Keep every raw menu that can avoid all powers
   // with some selection from the remaining degrees (exact by antichain).
   for(const d of new Set(ds)){let i=ds.indexOf(d),A=dp(ds.filter((_,j)=>j!==i));
    eligible[d]=raw[d].filter(a=>A.some(x=>!(sum(x,mask(a))&P)));
   }
   rows.push({high:H,low:L,count,eligible});
  }result[h+","+l]=rows;
 }
 if(result["2,3"].length!==2||result["3,3"].length!==1||result["2,4"].length!==3||result["3,4"].length!==0)throw Error("unexpected compatibility");
 return result;
}
const fs=require("node:fs"),path=require("node:path");
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(path.join(__dirname,"CorrectedTurnMenus.json"),"utf8"))),null,2));
