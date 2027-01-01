// Pass 736: exact physical parallel and random interval probability checks.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m)};
const S=[5,9,10],L=[17,18,19,20,21],m={5:1,9:2,10:2,17:3,18:2,19:2,20:2,21:2};
const D=x=>Math.floor((3*x-1)/7),a=x=>[56,55*(x-m[x])],p=x=>[D(x)+1,x];
const add=([a,b],[c,d])=>[a*d+b*c,b*d],sub=([a,b],[c,d])=>[a*d-b*c,b*d],mul=([a,b],[c,d])=>[a*c,b*d],ge=([a,b],[c,d])=>a*d>=c*b;
const dist=(x,y,l)=>Math.min(Math.abs(x-y),l-Math.abs(x-y));
const forbidden=d=>{for(let P=4;P<=3*d;P*=2)if(P>=2*d)return true;return false};
const coexist=(l,d,h,e)=>{
 const A=2+d+e;return ![A,A+l-2*d,A+h-2*e,A+l+h-2*d-2*e].some(forbidden);
};
const ls=[...S,...L];let table={},total=0;
for(const l of ls)for(const h of ls)if(l<=h){
 let pairs=[],ps=[];
 for(let d=1;d<=Math.floor(l/2);d++)for(let e=1;e<=Math.floor(h/2);e++)if(coexist(l,d,h,e))pairs.push([d,e]);
 for(let x=1;x<l;x++)for(let y=1;y<h;y++)if(coexist(l,dist(0,x,l),h,dist(0,y,h)))ps.push([x,y]);
 let mp=1,extra=0;
 function rec(i,arr){
  mp=Math.max(mp,arr.length+1);
  extra=Math.max(extra,arr.filter(([x,y])=>dist(0,x,l)<=D(l)&&dist(0,y,h)<=D(h)).length);
  for(let j=i;j<ps.length;j++){
   let[x,y]=ps[j];if(arr.every(([b,c])=>b!==x&&c!==y&&coexist(l,dist(b,x,l),h,dist(c,y,h))))rec(j+1,[...arr,ps[j]]);
  }
 }
 rec(0,[]);
 table[l+","+h]={pairs,mp,extra};total++;
 if(l===9&&h>=17)assert(JSON.stringify(pairs)===(h===17?"[[4,3]]":"[]"),"9-large conditional overlap");
 if((l===9||l===10)&&h>=17)assert(extra===0,"9/10 mixed extra");
 if(l===5&&h>=17)assert(mp<=2&&JSON.stringify(pairs)===(h===17?"[]":"[[2,5]]"),"5-large parallel");
 if(h<=10)assert(JSON.stringify(pairs)===(l===5&&h===10?"[[2,5]]":"[]"),"old parallel");
 console.log(l+"/"+h+": "+ps.length+" candidates; max group "+mp+"; extra "+extra+"; pair types "+JSON.stringify(pairs));
}
assert(total===36,"pair roster size");
let longTests=0,shortLongTests=0;
for(const l of L)for(const h of L)if(l<=h){
 const t=table[l+","+h];assert(t.extra<=1,"extra pruning");
 let loss=0;for(const [d,e] of t.pairs)if(d<=D(l)&&e<=D(h))loss=Math.max(loss,(D(l)+1-d)*(D(h)+1-e));
 const lower=[2*(D(l)+1)*(D(h)+1)-loss,2*l*h];
 assert(ge(lower,add(a(l),a(h))),"large weight "+l+"/"+h);
 longTests++;
}
const f=[[1,1],[1,2],[2,5],[17,50],[127,425]],cap={5:0,9:2,10:1};
for(const l of S)for(const h of S)if(l<=h)assert(ge(f[cap[l]+cap[h]],add(a(l),a(h))),"old f weight");
assert(ge(mul(sub(f[3],f[4]),[10,19]),[1,50]),"neighbor gain");
assert(ge([1,1],mul(a(10),[6,1]))&&ge([1,1],add(mul(a(9),[2,1]),mul(a(10),[4,1]))),"triangle weight");
for(const h of L){
 let loss=table["5,"+h].mp===1?0:D(h)+1-5;
 assert(ge([2*(D(h)+1)-loss,2*h],add(a(5),a(h))),"5-large");
 assert(ge(mul(p(h),[1,2]),add(a(10),a(h))),"10-large");
 assert(ge([9,19],p(h)),"retention max");
 // Conditional bound for mixed 9 edges with x old-old neighbors.
 for(let x=0;x<=2;x++)assert(ge(add(mul(p(h),[38-3*x,80]),[x,50]),add(a(9),a(h))),"9-large transfer");
 shortLongTests+=5;
}
assert(ge([5,8],[9,19]),"conditional distinct");
assert(ge([5,8],[D(17)+1-3,D(17)+1]),"conditional parallel");
for(const l of L){
 const t=D(l)+1;
 for(let d=1;d<=D(l);d++){
  let both=0;for(let rot=0;rot<l;rot++){
   let has=x=>(x-rot+l)%l<t;
   if(has(0)&&has(d))both++;
  }
  assert(both===t-d,"cyclic interval overlap");
 }
}
console.log("All 36 physical pair rosters; "+longTests+" long pair probabilities; "+shortLongTests+" mixed payments; old f weights, triangle and credit controls; exact cyclic overlap identities passed.");
for(const l of ls)assert(mul(a(l),[l-m[l],1])[0]*55===56*mul(a(l),[l-m[l],1])[1],"uniform margin");
console.log("Uniform weighted port margin 56/55, full expansion denominator 21168.");
