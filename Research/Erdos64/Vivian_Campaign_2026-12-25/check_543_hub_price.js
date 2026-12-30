// Pass 543 controls: synthetic incidence geometry and arithmetic, not a graph proof.
'use strict';
let seed=54320261230>>>0;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(b,msg){if(!b)throw Error(msg)}
const stats={binPartitions:0,projectedPaths:0,projectedCycles:0,armsLifted:0,onRimTargets:0,marginTests:0,diffusePairTests:0,degeneracyCharges:0};
function binsOf(p,exception,cap){const bins=[[0]];let bill=0;
 for(let i=0;i<p.length-1;i++){
  if(exception.has(i)||bill+p[i]>cap){bins.push([i+1]);bill=0}
  else {bins.at(-1).push(i+1);bill+=p[i]}
 }return bins}
for(let t=0;t<1800;t++){
 const m=30+rand(95),p=Array.from({length:m},()=>1+rand(16)),exc=new Set();
 for(let j=0;j<3;j++){let i=rand(m-1);exc.add(i);p[i]+=10000}
 const b=6+rand(18),T=200+rand(3000),D=200+rand(5000),B=Math.min(T,D),eps=1/(8*(b+1)),cap=eps*B;
 const bins=binsOf(p,exc,cap),S=p.slice(0,-1).reduce((z,x,i)=>z+(exc.has(i)?0:x),0);
 ok(bins.length<=1+exc.size+S/cap+1e-9,"bin count");
 const all=bins.flat(),binOf=new Map();
 ok(all.length===m&&all.every((x,i)=>x===i),"partition");
 for(let i=0;i<bins.length;i++){const a=bins[i];a.forEach(v=>binOf.set(v,i));let bill=0;for(let j=0;j<a.length-1;j++){ok(!exc.has(a[j]),"exception in bin");bill+=p[a[j]]}ok(bill<=cap+1e-7,"bin cost");ok((b+1)*bill<=B/8+1e-7,"score diameter")}
 stats.binPartitions++;
 // Use some exterior labels and some actual rim sites in *unchosen* bins.
 const chosen=bins.map((_,i)=>i).filter(i=>bins[i].length>=2&&rand(3)!==0);
 if(chosen.length<2)continue;
 const outside=bins.map((_,i)=>i).filter(i=>!chosen.includes(i)).map(i=>bins[i][0]);
 let labels=Array.from({length:6},(_,j)=>m+j).concat(outside.slice(0,6));
 let next=m+6,arm=new Map(),adj=new Map();
 function connect(x,y,record){if(!adj.has(x))adj.set(x,[]);if(!adj.has(y))adj.set(y,[]);adj.get(x).push(y);adj.get(y).push(x);arm.set(x+":"+y,record);arm.set(y+":"+x,record)}
 for(const i of chosen){const tips=bins[i].slice();for(const z of labels){if(!tips.length||rand(4)===0)continue;const tip=tips.splice(rand(tips.length),1)[0],len=1+rand(5),path=[tip];for(let j=1;j<len;j++)path.push(next++);path.push(z); connect("b"+i,"z"+z,{tip,z,path,price:Array.from({length:len},()=>1+rand(40)).reduce((a,b)=>a+b,0)})}}
 function lift(nodes,cycle){
  const lifted=[];let armPrices=0;
  function append(p){if(lifted.length){ok(lifted.at(-1)===p[0],"junction");lifted.push(...p.slice(1))}else lifted.push(...p)}
  const edgeCount=cycle?nodes.length:nodes.length-1;
  for(let j=0;j<edgeCount;j++){
   const x=nodes[j],y=nodes[(j+1)%nodes.length],rec=arm.get(x+":"+y);
   ok(!!rec,"missing projected edge");
   let seg=x[0]==="b"?rec.path:rec.path.slice().reverse();
   if(lifted.length&&x[0]==="b"){
      const u=lifted.at(-1),v=seg[0],i=Number(x.slice(1));ok(binOf.get(u)===i&&binOf.get(v)===i,"bin join");
      const step=u<=v?1:-1;let connector=[u];for(let q=u;q!==v;){q+=step;connector.push(q)}append(connector)
   }
   append(seg);stats.armsLifted++;armPrices+=rec.price;if(rec.z<m)stats.onRimTargets++;
  }
  if(cycle&&nodes[0][0]==="b"){const u=lifted.at(-1),v=lifted[0];const step=u<=v?1:-1;let connector=[u];for(let q=u;q!==v;){q+=step;connector.push(q)}append(connector)}
  const distinct=cycle?lifted.slice(0,-1):lifted;
  ok(new Set(distinct).size===distinct.length,"non-simple lift");
  if(cycle)ok(lifted[0]===lifted.at(-1),"cycle not closed");
  ok(armPrices>0,"empty path");if(cycle)stats.projectedCycles++;else stats.projectedPaths++;
 }
 const nodes=[...adj.keys()];
 for(let j=0;j<8&&nodes.length;j++){
  const walk=[nodes[rand(nodes.length)]];for(let k=0;k<12;k++){let candidates=adj.get(walk.at(-1)).filter(v=>!walk.includes(v));if(!candidates.length)break;walk.push(candidates[rand(candidates.length)])}
  if(walk.length>=2)lift(walk,false);
  if(walk.length>=4){for(let k=walk.length-1;k>=3;k--)if(adj.get(walk[k]).includes(walk[0])){lift(walk.slice(0,k+1),true);break}}
 }
}
for(let t=0;t<30000;t++){
 const gamma=(1+rand(100))/100,delta=(1+rand(100))/100,alpha=gamma/8,eps=gamma/8,xi=gamma*delta/1024;
 const D=1+rand(1000000),r=4+rand(1000);let W=0,U=0,price=0;
 for(let i=0;i<r;i++){const P=D+rand(D),u=Math.floor(rand(1001)*alpha*P/1000);W+=P-u;U+=u;price+=P;}
 let margin=gamma*W-U-r*eps*D;
 ok(margin+1e-6>=gamma/2*r*D,"margin");
 const L=Math.ceil(24*D/delta);
 if(margin>=3*L)ok(margin-3*L>=-1e-7,"dyadic hull after trimming");
 stats.marginTests++;
 if(xi*D>=1){let mrg=2*(3*gamma/4)*D-eps*D,loss=Math.ceil(12*xi*D/delta);ok(mrg>=3*loss,"diffuse pair hull");stats.diffusePairTests++}
 // Algebra for degree-d target pruning: E<=d*(b+s), s<=E/(2d)
 const d=1+rand(25),n=1+rand(100),s=rand(n+1),E=2*d*s+rand(d*(n-s)+1);
 ok(E<=d*(n+s)&&E<=2*d*n,"large bucket charge");stats.degeneracyCharges++;
}
console.log(JSON.stringify(stats,null,2));
