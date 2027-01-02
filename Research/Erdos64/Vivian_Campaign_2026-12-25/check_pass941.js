// Pass941 independent exact interval gap and factor controls.
const assert=(b,m)=>{if(!b)throw Error(m)};
let banks=0,checks=0,greedy=0,adaptive=0,sep=0,seed=540;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
for(let q=0;q<1000;q++){
 const t=70+rnd()%200,h=20*t+1000,lambda=Array.from({length:t},()=>rnd()%7===0?0:Math.floor(h*(0.4+(rnd()%50)/100)));
 const all=lambda.flatMap((c,i)=>c>0?[{a:i+1,b:i+1,c}]:[]);
 // Actual closed spans of nonconsecutive singleton-cover entries: parity separation by index on the rail.
 const P=[all.filter(x=>x.a%2===0),all.filter(x=>x.a%2===1)];
 const total=x=>x.reduce((a,b)=>a+b.c,0);let list=total(P[0])>=total(P[1])?P[0]:P[1];
 // append an adversarial sink-end loss and use t+1 as conservative actual rail cost.
 const f=total(all),T=t+1,F=f+T;if(F<=20*h)continue;
 list=list.filter(x=>x.b!==t&&x.c*T>=h&&x.c*T>=2*h);
 const C=total(list);assert(C>F/2-T/2-3*h,"retained factor");
 const selected=[];for(let i=0;i<list.length;){selected.push(list[i]);i++;let gap=0;while(i<list.length&&gap<h){gap+=list[i].c;i++;}}
 assert(3*h*selected.length>C,"greedy bound");greedy+=selected.length;
 for(let i=0;i<selected.length;i++)for(let j=i+1;j<selected.length;j++){
   // strict gap between closed spans [a-1,b+1] and [a'-1,b'+1]
   const a=selected[i].b+1,b=selected[j].a-1;
   const weight=lambda.slice(a,b-1).reduce((x,y)=>x+y,0);
   // Adjacent parity intervals touch endpoints; skipped covered sites are strictly between spans.
   assert(weight>=h,"gap not large");checks++;
 }
 banks++;
}
for(let n=10;n<=1000;n+=7){
 const F=n**5,t=n,b=n*n,h=Math.floor(Math.sqrt(F*Math.max(t,b,1)))+1;
 if(h/t>10&&h<F){assert(h>b&&h>10*t&&F/h>1,"adaptive");adaptive++;}
}
// If two cheap bypasses have total price <2h and both span a dual gap >=h,
// no possible pair of cross-flank prices can both satisfy their dual lower cutoffs.
for(let h=2;h<=40;h++)for(let a=1;a<h;a++)for(let b=1;b<h;b++)for(let x=0;x<=a+b;x++){
 assert(!(x>=h&&a+b-x>=h),"flank contradiction");sep++;
}
console.log(JSON.stringify({banks,checks,greedy,adaptive,sep}));