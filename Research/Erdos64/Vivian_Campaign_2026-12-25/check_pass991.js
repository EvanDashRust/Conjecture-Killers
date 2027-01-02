// Pass 991: exact fresh-bank boundary arithmetic and greedy metric pairing.
// Does not verify the conditional Euclid/Mabel geometric inputs.
const assert=(x,s)=>{if(!x)throw Error(s)};const next=x=>2**Math.ceil(Math.log2(x));
let tests=0,cross=0,top=0,separated=0;
for(let d=2;d<=30;d++)for(let l=2;l<=100;l++)for(let w=1;w<=12;w++)for(let c of [1,2,5,10]){
 const lp=l+c,up=l+w+c,T=next(d+lp);if(T<=d+up)continue;
 assert(T<2*(d+lp),'strict dyadic upper');
 for(let pj=l+w;pj<=l+w+25;pj+=3)for(let pi=Math.max(d+1,pj);pi<=pj+80;pi+=2){
  let Q=next(pi+lp);if(Q<=pi+up)continue;tests++;
  if(pi+up<T){assert(l>pi-2*d-c+w,'top lower bound');assert(pi-pj<2*d+c-2*w,'max difference');assert(pj-l<2*d+c-w,'top depth');top++}
  else{assert(pi+lp>T,'high price past gap');let a=T-up-1,b=T-lp+1;assert(d<=a&&pi>=b&&b-a===w+2,'exact new gap');cross++}
  if(pi-pj>=2*d+c-2*w){assert(pi+up>=T,'separated maximum forces crossing');separated++}
 }
}
console.log('Exact original-safe interval/maximum cases '+tests+'; fresh crossing '+cross+'; top confinement '+top+'; scale separation '+separated);
// Greedy metric pairing: line and cyclic coordinate fixtures.
let cases=0,pairs=0;for(let m=3;m<=150;m++)for(let T of [1,5,20,50]){let X=Array.from({length:m},(_,i)=>(i*i+7*i)%1000).map((x,i)=>x+i/1000);let U=[...X],P=[];while(true){let a=-1,b=-1;for(let i=0;i<U.length&&a<0;i++)for(let j=i+1;j<U.length;j++)if(Math.abs(U[i]-U[j])<=T){a=i;b=j;break}if(a<0)break;P.push([U[a],U[b]]);U.splice(b,1);U.splice(a,1)}
 assert(P.flat().length+U.length===m,'label accounting');assert(P.every(([a,b])=>Math.abs(a-b)<=T),'pair distance');assert(U.every((a,i)=>U.slice(i+1).every(b=>Math.abs(a-b)>T)),'leftover separated');cases++;pairs+=P.length}
console.log('Greedy metric fixtures '+cases+'; close pairs '+pairs);assert(cross&&top&&separated,'nonvacuity');console.log('All arithmetic controls passed; physical inputs remain conditional.');
