// Pass 990: finite arithmetic of the hereditary extreme-arm bound.
// Analytic signed/packing inputs are not verified by this script.
const assert=(x,s)=>{if(!x)throw Error(s)};
let small=0,large=0,pair=0,extreme=0;
for(let K of [1,2,10])for(let C of [1,3,11,40])for(let D of [10,50,100,1000,10000,100000]){
 for(let h=2;h<=110;h++)for(let c=0;c<=6;c++){
  let z=h+c, B=K*D,k=z+2;
  let pCap=2*B+Math.floor(3*k/2)-1;
  if(z<=D){assert(pCap<= (2*K+2)*D+3,'fixed core cap');small++}
  else{assert(1+z/D<2*z/D+1e-10,'large-loss constant absorption');large++}
  // If positive-return lemma uses (t-1)D <= C*z, then t <=1+C*z/D.
  // Large-loss count can have leading constant C; absorbed into 2C*z/D.
  let tSmall=Math.min(h,1+Math.floor(C*z/D));
  let tLarge=Math.min(h,Math.floor(C*(1+z/D)));
  let t=z<=D?tSmall:tLarge;
  assert(t<=1+2*C*z/D+1e-10,'unified count');
  if(D>=32*C&&h>=3){assert(h-t>=2,'two extreme survivors');extreme++}
  if(D>=32*C){assert(h-t>=1,'one extreme survivor');pair++}
 }
}
console.log('Small/large loss accounting cases: '+small+'/'+large);
console.log('Uniform nonempty extreme-list checks: '+pair+'; two-extreme checks: '+extreme);
// Exact signed separation: interval surplus E_i,E_j, connector c.
// When c <= E_i+E_j, summed interval has nonnegative cycle excess.
let tests=0;for(let l=1;l<=20;l++)for(let m=1;m<=20;m++)for(let ei=1;ei<=10;ei++)for(let ej=1;ej<=10;ej++){
 for(let c=1;c<=25;c++){let a=l+m+c,b=2*l+ei+2*m+ej+c;assert((b>=2*a)===(c<=ei+ej),'signed closure');tests++}
}
console.log('Exact independent interval/connector checks: '+tests);
console.log('All arithmetic controls passed. Guarded geometric and signed theorems remain named inputs.');
