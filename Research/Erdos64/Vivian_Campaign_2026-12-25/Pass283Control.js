// Pass 283: exact recursive separator budget arithmetic.
const A=(p,m)=>{if(!p)throw Error(m)};
let rec=0,scales=0;
A(97n<98n,"damage budget");
A(9n*17n<10n*16n,"child balance at R=4");
A(50n>47n,"DFS gap 3/140");
A(7n**27n>7n**4n*5n**27n,"leaf exponent");
for(const R0 of [7n**20n,7n**30n,7n**40n,1n<<71n,1n<<100n]){
 let D=0n;while(7n**(10n*(D+1n))<=R0**9n)D++;
 let r=R0;
 for(let j=0n;j<D;j++){
   const next=r/7n;
   // u is a symbolic large scale divisible by 140 and R^2; exact bounds at endpoints.
   const u=140n*r*r*100n;
   const b=u/(20n*r*r), y=9n*u/(14n*r*r);
   for(const w of [2n*u/7n,5n*u/14n,5n*u/7n,9n*u/14n]){
     A(b+y<=w/(20n*next*next),"recursive mark payment");
     A(w>=2n*u/7n&&w<=5n*u/7n,"child order bounds");
     rec++;
   }
   A(r>=7n*next,"geometric alpha");
   r=next;
 }
 A(7n**(10n*D)<=R0**9n && 7n**(10n*(D+1n))>R0**9n,"integer depth");
 A((r+1n)**10n>R0,"retained R budget");
 A(r==R0/7n**D,"iterated floor");
 scales++;
}
console.log(JSON.stringify({depthScales:scales,recursiveBudgetChecks:rec,exactMargin:"97/140 < 98/140",dfsGap:"3/140",leafExponentCheck:"(7/5)^27 > 7^4"},null,2));