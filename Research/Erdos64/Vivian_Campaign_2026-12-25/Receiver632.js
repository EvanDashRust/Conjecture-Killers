// Pass 632: arithmetic controls, not a graph-theoretic proof.
let seed=6329876;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(t,s){if(!t)throw Error(s)}
let intervalTests=0,absorbTests=0,rawTests=0,largeTests=0,coverTests=0,quantiles=0;
for(let trial=0;trial<10000;trial++){
 let J=5+rnd(15),m=trial<9800?1+rnd(55):800+rnd(800),t=rnd(m+2),gamma=.15,delta=.2,alpha=Math.min(gamma,delta/2);
 // J at least 2/delta for the large-slot claim; choose J>=10.
 J=Math.max(J,10);
 let raws=[];
 for(let i=0;i<m;i++){
  let q=rnd(4)?3+rnd(J-2):J+1+rnd(50);
  let e=1+rnd(Math.max(1,Math.floor((q-1-gamma*q)/2)));
  if(q-2*e<1+gamma*q-1e-9){q+=2;if(q>J&&q<12)q=12}
  if(q-2*e<1+gamma*q-1e-9){e=1;q=Math.max(q,4)}
  ck(q-2*e>=1+gamma*q-1e-9,'raw margin');
  if(q>J)e=Math.min(e,Math.floor((1-delta)*q/2));let A=new Set([e,e+1,q]);for(let j=e;j<=q;j++)if(rnd(5)===0)A.add(j);
  let a=e,b=e+1;
  if(q>J){a=e;b=q;for(let j=a;j<=b;j++)A.add(j);ck(b-2*a>=delta*q-1e-9,'large proportional')}
  raws.push({q,e,A:[...A].sort((x,y)=>x-y),a,b});rawTests++;
 }
 let small=raws.filter(x=>x.q<=J),big=raws.filter(x=>x.q>J);
 let reserve=small.slice(0,J),remaining=small.slice(J),L=0,U=0;
 for(let x of reserve){L+=x.e;U+=x.e+1}
 if(remaining.length){ck(U-L>=J,'reserve width');for(let x of remaining){let gaps=x.A.slice(1).map((v,i)=>v-x.A[i]);ck(Math.max(...gaps)<=U-L+1,'full absorption');L+=x.e;U+=x.q;absorbTests++}}
 for(let x of big){L+=x.a;U+=x.b}
 L+=t;U+=t;let p=t+raws.reduce((a,x)=>a+x.q,0);
 ck(U-2*L>=alpha*(p-1)/2-2*J*J-1-1e-8,'signed penalty');intervalTests++;
 if(p>=16*(J*J+1)/alpha){ck(U-2*L>=alpha*p/4-1e-8,'strong composed margin');largeTests++}
 // For random small cases, enumerate actual sums and test entire constructed interval.
 if(trial<100){let A=new Set([t]);for(let x of raws){let B=new Set();for(let a of A)for(let b of x.A)B.add(a+b);A=B}for(let j=L;j<=U;j++)ck(A.has(j),'actual interval filling')}
}
for(let trial=0;trial<10000;trial++){
 let n=10+rnd(90),starts=new Set();while(starts.size<n)starts.add(rnd(1000));
 let records=[...starts].map(x=>{let b=1+rnd(80),k=1+rnd(b),v=new Set();while(v.size<k)v.add(x+1+rnd(b));return{x,b,k,v}});
 let T=1+rnd(15),U=new Set(records.flatMap(x=>[...x.v])),K=U.size;let rows=records.filter(x=>T*x.k>=x.b).sort((a,b)=>b.b-a.b);
 let sel=[];for(let x of rows)if(!sel.some(y=>x.x<=y.x+y.b&&y.x<=x.x+x.b))sel.push(x);
 let sum=sel.reduce((a,x)=>a+x.b,0);
 ck(sum<=T*K,'disjoint real menu budget');
 ck(rows.every(x=>sel.some(y=>x.x>=y.x-y.b&&x.x<=y.x+2*y.b)),'triple interval cover');
 ck(rows.length<=4*T*K,'threshold origin count');coverTests++;
 if(n/(16*K)>1){let t=n/(16*K);ck(records.filter(x=>t*x.k>=x.b).length<=n/4,'quantile');quantiles++}
}
// A dense family with a tiny common menu realizes a nontrivial quantile.
let records=Array.from({length:10000},(_,x)=>({x,b:10000-x,k:1}));let K=1,T=records.length/(16*K);ck(records.filter(x=>T*x.k>=x.b).length<=records.length/4,'nontrivial common-hole quantile');quantiles++;
for(let z=0;z<1000;z++){
 let n=1000+rnd(1000),K=1+rnd(20),hole=2*n;
 let arr=Array.from({length:n},(_,x)=>({x,b:hole-x+K,k:K})),T=n/(16*K);
 ck(arr.filter(x=>T*x.k>=x.b).length<=n/4,'common actual interval quantile');quantiles++;
}
console.log(JSON.stringify({intervalTests,absorbTests,rawTests,largeTests,coverTests,quantiles},null,2))