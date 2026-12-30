// Pass 535: receiver dichotomy, parity forest repair, fee ledger.
let seed=535;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const assert=(x,s)=>{if(!x)throw Error(s)};
let cases=0,heavy=0,light=0,parity=0;
for(let it=0;it<3000;it++){
 let b=50+Math.floor(rnd()*150),h=1+Math.floor(rnd()*10),J=2+Math.floor(rnd()*12),u=1+Math.floor(rnd()*b*1.2);
 let records=[],mult=new Map();
 for(let i=0;i<b;i++){let a=Math.floor(rnd()*h),v=rnd()<.12?Math.floor(rnd()*h):h+Math.floor(rnd()*u);if(v===a)v=h+Math.floor(rnd()*u);records.push([a,v]);if(v>=h)mult.set(v,(mult.get(v)||0)+1)}
 let H=new Set(Array.from({length:h},(_,i)=>i));for(let [v,d]of mult)if(d>=J)H.add(v);assert(H.size<=h+b/J,"receiver count");
 let inside=records.filter(([a,v])=>H.has(v)),out=records.filter(([a,v])=>!H.has(v));
 let E;
 if(inside.length>=b/2){heavy++;E=inside}
 else{light++;let one=new Map();for(let e of out)one.set(e[1],e);assert(one.size>=out.length/J,"distinct light receivers");let a=[...one.values()].sort((x,y)=>x[1]-y[1]);E=[];for(let i=1;i<a.length;i+=2)E.push([a[i-1][0],a[i][0]]);assert(2*E.length+1>=b/(2*J),"light pair count")}
 let adj=new Map(),odd=new Map();
 for(let i=0;i<E.length;i++){let [a,v]=E[i];if(!adj.has(a))adj.set(a,[]);if(!adj.has(v))adj.set(v,[]);if(a!==v){adj.get(a).push([v,i]);adj.get(v).push([a,i]);odd.set(a,1^(odd.get(a)||0));odd.set(v,1^(odd.get(v)||0))}}
 let seen=new Set(),removed=new Set();
 for(let root of adj.keys())if(!seen.has(root)){let stack=[root],parent=new Map([[root,null]]);seen.add(root);for(let j=0;j<stack.length;j++)for(let [v,e]of adj.get(stack[j]))if(!seen.has(v)){seen.add(v);parent.set(v,[stack[j],e]);stack.push(v)}
  for(let j=stack.length-1;j>0;j--){let v=stack[j];if(odd.get(v)){let [p,e]=parent.get(v);removed.add(e);odd.set(v,0);odd.set(p,1^(odd.get(p)||0))}}assert(!odd.get(root),"component parity")
 }
 assert(removed.size<=adj.size,"forest repair");
 let deg=new Map();for(let i=0;i<E.length;i++)if(!removed.has(i)){let [a,v]=E[i];deg.set(a,(deg.get(a)||0)+1);deg.set(v,(deg.get(v)||0)+1)}assert([...deg.values()].every(d=>d%2===0),"even competitor");
 parity+=removed.size;cases++
}
console.log(JSON.stringify({cases,heavy,light,parity}));
let fees=0;for(let j=0;j<5000;j++){let m=1000+Math.floor(rnd()*100000),h=1+Math.floor(rnd()*Math.sqrt(m)),D=2+Math.floor(rnd()*1000),J=16+Math.floor(rnd()*50),beta=Math.floor(rnd()*D*J/64);
 let costHeavy=beta*(h+m/J),costLight=beta*h;
 if(beta*h<=m*D/(64*J)){let heavyScore=m*D/4-costHeavy,lightScore=m*D/(8*J)-costLight;assert(heavyScore>=m*D/(16*J)&&lightScore>=m*D/(16*J),"fee arithmetic");fees++}}
console.log(JSON.stringify({fees}));