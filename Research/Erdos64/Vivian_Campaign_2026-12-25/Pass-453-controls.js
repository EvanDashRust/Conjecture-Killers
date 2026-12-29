// Pass 453 controls: interval grouping, ratio accounting, cycle-space and finite predicate thresholds.
let seed=4532026;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,m){if(!x)throw Error(m)}
function add(A,B){let C=new Set;for(let a of A)for(let b of B)C.add(a+b);return C}
let smallGroups=0,ratioLedgers=0,predicateLedgers=0,cycleChecks=0,ringChecks=0;
for(let z=0;z<1800;z++){
 let J=7+rng(8),k=rng(3*J),u=k===0?1:rng(k+2),gamma=.1,A=new Set([u]),lo=u,hi=u,Ps=0,as=0;
 for(let i=0;i<k;i++){
  let a=1+rng(Math.max(1,Math.floor((J-3)/2))),b=2*a+3+rng(J-2*a-2),t=a+rng(b-a);
  const L=[...new Set([a,b,t,t+1])];A=add(A,L);Ps+=b;as+=a;
  ok(b-2*a>=3&&b-2*a>=1+gamma*b,"margin synthetic");
  if(k>=J){lo+=i<J?t:a;hi+=i<J?t+1:b;}else{lo+=a;hi+=a;}
 }
 for(let j=lo;j<=hi;j++)ok(A.has(j),"small interval");
 ok(hi-2*lo>=gamma*Ps-5*J*J-1,"charged small-group bound");
 ok(hi-2*lo>=2*Ps/J-5*J*J-1,"direct finite predicate bound");
 smallGroups++;
}
for(let z=0;z<10000;z++){
 let R=2+rng(40),g0=.05+rng(50)/100,R0=Math.ceil(8*R*(g0+2)/g0),k=1+rng(60),u=rng(k+2),P=u,d=u,Hd=0,Ld=0;
 for(let i=0;i<k;i++){let a=1+rng(100),p=2*a+3+(rng(11)===0?rng(60000):rng(Math.max(1,Math.floor(R*a/3))));P+=p;d+=a;
  if(p>R0*a)Hd+=a;else Ld+=a;}
 if(P>R*d)continue;
 ok(Hd<=P/R0+1e-8,"high ratio minima");
 let s=g0*Ld-2*Hd;
 ok(s>=3*g0*d/8-g0/2-1e-8,"ratio ledger");ratioLedgers++;
}
for(let z=0;z<10000;z++){
 let sigma=(1+rng(40))/20,J=Math.ceil(2/sigma)+rng(20)+2,alpha=Math.min(sigma/2,2/J),C=5*J*J+1,Jstar=Math.ceil(4*(C+alpha/2)/alpha),delta=alpha/4;
 let P=Jstar+1+rng(1000000),pSum=Math.ceil((P-1)/2);
 ok(alpha*pSum-C>=delta*P-1e-8,"slot threshold");
 let j=3+rng(30),ps=Array.from({length:j},()=>1+rng(100000)),ss=ps.map(p=>p>Jstar?delta*p:-p);
 if(ss.reduce((a,b)=>a+b,0)>=0)continue;
 ok(ps.reduce((a,b)=>a+b,0)<=Jstar*(1+1/delta)*j+1e-8,"cycle mean");
 predicateLedgers++;
}
// Enumerate the ordinary binary cycle space of a small simple bridgeless graph.
for(let z=0;z<600;z++){
 let n=3+rng(4),E=[],known=new Set;
 function edge(a,b){let u=Math.min(a,b),v=Math.max(a,b),key=u+":"+v;if(!known.has(key)){known.add(key);E.push([u,v]);}}
 for(let i=0;i<n;i++)edge(i,(i+1)%n);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rng(7)===0)edge(i,j);
 let m=E.length,D=E.map(()=>1+rng(10)),P=D.map(d=>d+rng(30));
 let count=0,occ=Array(m).fill(0),sumD=0,sumP=0;
 for(let s=0;s<(1<<m);s++){
  let b=0;for(let j=0;j<m;j++)if(s&(1<<j)){b^=(1<<E[j][0]);b^=(1<<E[j][1]);}
  if(b)continue;count++;for(let j=0;j<m;j++)if(s&(1<<j)){occ[j]++;sumD+=D[j];sumP+=P[j];}
 }
 ok(occ.every(k=>2*k===count),"half edge");
 ok(2*sumD===count*D.reduce((a,b)=>a+b,0),"min averaging");
 ok(2*sumP===count*P.reduce((a,b)=>a+b,0),"max averaging");
 cycleChecks++;
}
for(let z=0;z<10000;z++){
 let P=1+rng(10000),k=Math.ceil((3*P*P+1)/2)+rng(100);
 ok(k>=P&&2*k-1-3*P*P>=0,"ring cutoff");ringChecks++;
}
console.log(JSON.stringify({smallGroups,ratioLedgers,predicateLedgers,cycleChecks,ringChecks,status:"passed"}));