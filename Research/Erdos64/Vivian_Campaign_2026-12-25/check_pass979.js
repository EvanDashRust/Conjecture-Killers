// Pass 979: finite tail and mark-charge threshold arithmetic.
const ck=(b,m)=>{if(!b)throw Error(m)};
let cases=0;
for(let D=100;D<=10000;D+=10)for(let C=1;C<=5;C++){
 const B=Math.floor(C*Math.sqrt(D)),K=(8*C+40)**2;
 // tail length > K D; Dirac's weak c^2 bound forces 2P_A+1 > sqrt(K D).
 let P=Math.floor((Math.sqrt(K*D)-1)/2)+1;
 while((2*P+1)**2<=K*D)P++;
 let f=Math.ceil((2*(P-2*B+1))/3)-2;
 ck(f>=13,"large definite retained spoke count");cases++;
}
console.log(JSON.stringify({cases}));
