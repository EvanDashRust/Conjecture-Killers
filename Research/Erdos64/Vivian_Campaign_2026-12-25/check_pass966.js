// Pass966: finite arithmetic of the private-leaf spread alternatives and bank phase headroom.
const assert=(x,s)=>{if(!x)throw Error(s)};let cases=0,guardFail=0,guardPass=0,phase=0,frontload=0;
// Use doubled pendant lengths h2 for the exact half-integer tree metric.
for(let h2=2;h2<=100;h2++)for(let H0=0;H0<=110;H0++)for(let Hx=0;Hx<=110;Hx++){
 let guard=h2>2+H0,ok=false;
 if(!guard){ok=true;guardFail++}else{
  let dmin=Math.ceil((h2-H0)/2);if(Hx>=dmin-3){ok=true;guardPass++}
 }
 if(ok){assert(2*Hx+H0>=h2-6,"explicit linear spread");assert(3*Math.max(H0,Hx)+6>=h2,"global spread");cases++}
}
for(let T=16;T<=4096;T*=2)for(let l=1;l<T/2;l+=Math.max(1,Math.floor(T/24)))for(let E=0;E<Math.min(20,T/8);E++){
 let u=2*l+E;if(u>=T)continue;let a=T-u-1,b=T-l+1,B=2*T-u-1;if(b>B)continue;
 for(let m=b;m<=B;m+=Math.max(1,Math.floor(T/20))){let H=B-m;if(m-a<=3*H+6){assert(4*(m-a)<=3*T+6,"same-band phase");phase++}
 for(let h2=2;h2<=Math.min(100,2*m);h2+=10){let H0=Math.floor(h2/3),dmin=Math.ceil((h2-H0)/2);if(h2<=2+H0)continue;for(let mi=m;mi<=B;mi+=Math.max(1,Math.floor(T/16))){if(mi+dmin-3<=B){assert(mi<=B-dmin+3,"frontloaded activation");frontload++}}}
 }
}
console.log(JSON.stringify({cases,guardFail,guardPass,phase,frontload}));
