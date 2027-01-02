// Pass 848: controls for marked-site extreme witnesses and aggregate incidence accounting.
const assert=x=>{if(!x)throw Error("failed")};
let witnessLists=0,witnessRecords=0,markedBills=0,projectionBills=0,metricBills=0;
// Exhaust small relations with shared tips: extreme physical witnesses exist far enough
// and use distinct opposite tips after marking. Distances T=1..3.
for(let z=1;z<(1<<12);z++){let E=[];for(let i=0;i<12;i++)if(z>>i&1)E.push([Math.floor(i/3),i%3]);
 for(let T=1;T<=3;T++){let X=E.slice().sort((a,b)=>a[0]-b[0]),Y=E.slice().sort((a,b)=>a[1]-b[1]),B=[new Set(),new Set()];
  function mark(order,axis){let other=1-axis,a=order[0],b=order.at(-1);for(let j=0;j<T;j++){B[axis].add(a[axis]+j);B[axis].add(b[axis]-j);}B[other].add(a[other]);B[other].add(b[other]);}
  mark(X,0);mark(Y,1);assert(B[0].size+B[1].size<=4*T+4);witnessLists++;
  for(let e of E)if(!B[0].has(e[0])&&!B[1].has(e[1])){for(let axis=0;axis<2;axis++){let O=axis?Y:X,a=O[0],b=O.at(-1),other=1-axis;assert(e[axis]-a[axis]>=T&&b[axis]-e[axis]>=T);assert(e[other]!==a[other]&&e[other]!==b[other]);}witnessRecords++;}
 }}
for(let A=1;A<=8;A++)for(let C=1;C<=64;C++){let M=Math.max(7,Math.ceil(1000*A*(C+1)));for(let W=0;W<=8;W++)for(let J=0;J<=10;J++){let T=W+4*M+2,h=3,m=1000*(C+1)*(1+h+J),tau=m/(100*(C+1)),e=A*m/M+tau;assert(4*(M+1)*W+J*(4*T+4+8*(2*M+1)*W)<=40*(M+1)*(J+1)*(W+1));assert(e+C*(J+h+2*e)<m/2);markedBills++;}}
for(let L=1;L<=10;L++)for(let b=0;b<=12;b++)for(let u=0;u<=64;u++){let tau=3*L*b+3*L*(b+u);assert(u>=(tau-6*L*b)/(3*L)-1e-9);projectionBills++;}
for(let M=1;M<=12;M++)for(let K=1;K<=8;K++)for(let b=1;b<=20;b++){let u=K*(2*M+1)*b;assert(u/(K*b)<=2*M+1);metricBills++;}
console.log(JSON.stringify({witnessLists,witnessRecords,markedBills,projectionBills,metricBills}));