// Pass 993: finite chain arithmetic of top confinement (not physical minima).
const assert=(x,s)=>{if(!x)throw Error(s)};
let tests=0,confined=0,certified=0;
for(let w=1;w<=8;w++)for(let n=1;n<=10;n++)for(let m=0;m<(1<<n);m++){
 let R=Array.from({length:n},(_,i)=>Boolean(m>>i&1)),d=R.reduce((s,r)=>s+(r?8:2),0),P=R.reduce((s,r)=>s+(r?100000:12),0),di=20,c=5,pi=P;
 if(P<100*(di+d+c))continue;tests++;
 let Q=pi-2*di-c+w,notes=[];
 for(let i=0;i<n;i++)if(R[i]){let l=d-(R[i]?8:2)+100000-w;notes.push(l)}
 const small=R.filter(v=>!v).length;
 if(small>=w)notes.push(d+8*w); // explicit selected unit interval at small blocks
 if(notes.every(l=>l>Q)){
  confined++;assert(R.filter(Boolean).length===1,'unique rich block');assert(small<w,'bounded number of small blocks');certified++;
 }
}
console.log('High-ratio chain fixtures '+tests+'; top-confined arithmetic cases '+confined+'; normal forms '+certified);
let checks=0;for(let d=5;d<100;d++)for(let A=1;A<=20;A++)for(let B=1;B<=20;B++)for(let T=0;T<=10;T++){
 let P=d+A+B;if(A>P-d-T&&B>P-d-T)assert(P-d<2*T,'two independent intervals imply small total spread');checks++}
console.log('Two-rich-block spread checks '+checks);assert(confined&&checks,'nonvacuity');console.log('All arithmetic controls passed; extraction inputs remain conditional.');
