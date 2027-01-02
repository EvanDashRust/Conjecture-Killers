// Pass939 exact minimum interval cover and filtering controls.
const assert=(b,m)=>{if(!b)throw Error(m)};
let cases=0,parityChecks=0,high=0,intervals=0,seed=498;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
for(let q=0;q<300;q++){
 const t=70+rnd()%51,h=20*t+1000,W=Array.from({length:t},()=>rnd()%5===0?0:Math.floor(h*(0.42+(rnd()%11)/100))),all=[];
 const sum=(a,b)=>W.slice(a-1,b).reduce((x,y)=>x+y,0);
 for(let i=1;i<=t;i++)all.push({a:i,b:i,c:Math.max(1,W[i-1])});
 for(let i=0;i<4*t;i++){let a=1+rnd()%t,b=Math.min(t,a+1+rnd()%5),c=Math.max(1,sum(a,b))+rnd()%4;if(c<h)all.push({a,b,c});}
 const f=Array(t+1).fill(Infinity),choice=Array(t+1).fill(null);f[0]=0;
 for(let j=1;j<=t;j++)for(const Q of all)if(Q.a<=j&&j<=Q.b&&f[Q.a-1]+Q.c<f[j]){f[j]=f[Q.a-1]+Q.c;choice[j]=Q;}
 if(f[t]<=20*h-t)continue;
 let sel=[];for(let j=t;j>0;){const x=choice[j];sel.push(x);j=x.a-1;}
 sel.sort((a,b)=>a.a-b.a);
 // In positive optimum, a redundant interval would improve cost, so none. Check dual and coverage.
 const lam=f.slice(1).map((x,i)=>x-f[i]);assert(lam.every(x=>x>=0),"monotonic");
 for(const Q of all)assert(lam.slice(Q.a-1,Q.b).reduce((x,y)=>x+y,0)<=Q.c,"dual");
 for(const Q of sel)assert(lam.slice(Q.a-1,Q.b).reduce((x,y)=>x+y,0)===Q.c,"tight optimum");
 const p=[sel.filter((_,i)=>i%2===0),sel.filter((_,i)=>i%2===1)],cost=a=>a.reduce((x,Q)=>x+Q.c,0);
 for(const a of p)for(let i=1;i<a.length;i++){assert(a[i-1].b+1<=a[i].a-1,"closed spans overlap");parityChecks++;}
 let best=cost(p[0])>=cost(p[1])?p[0]:p[1];
 // Model a rail with t+1 unit edges; use t+1 as conservative actual rail price.
 const T=t+1;assert(T<h/10,"rail scale");
 // Treat last endpoint as potentially the formal sink and omit its interval.
 let good=best.filter(Q=>Q.b!==t);
 const span=Q=>Q.b-Q.a+2;
 assert(good.reduce((a,Q)=>a+span(Q),0)<=T,"span budget");
 const filtered=good.filter(Q=>Q.c*T>=h&&Q.c*T>=h*span(Q));
 assert(cost(filtered)>6*h&&filtered.length>=7,"high ratio bank");
 cases++;high+=filtered.length;intervals+=sel.length;
}
console.log(JSON.stringify({cases,intervals,parityChecks,high}));