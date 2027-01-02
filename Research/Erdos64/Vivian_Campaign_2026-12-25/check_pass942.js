// Pass942 exact block selection, mass and absorption inequalities.
const assert=(b,m)=>{if(!b)throw Error(m)};
let blocks=0,collections=0,absorptions=0,bounds=0,zero=0,seed=629;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
for(let trial=0;trial<1500;trial++){
 const t=5+rnd()%60,h=11*t+2,n=1+rnd()%t,C=Array.from({length:n},()=>1+rnd()%(h-1));
 const list=[],complete=[];let sum=0,cur=[];
 for(const c of C){cur.push(c);sum+=c;if(sum>=h){assert(sum<2*h,"block upper");complete.push(cur);sum=0;cur=[];}}
 assert(sum<h,"residual");const b=complete.length,k=Math.ceil(b/2);const max=complete.filter((_,i)=>i%2===0).map(a=>Math.max(...a)),M=max.reduce((x,y)=>x+y,0),tot=C.reduce((x,y)=>x+y,0);
 assert(tot<2*h*b+h,"total block ledger");assert(max.length===k&&M*t>=h*k*k,"reciprocal bank");blocks+=b;collections++;
 if(b===0)zero++;
 // If absorption has not already contradicted the budget, use it to bound a fan cost compatible with the filtering lower bound.
 const E=rnd()%t;
 if(M<2*t-E){const F=2*tot+t+6*h-1;assert(F<t+8*h+8*Math.sqrt(h*t*(2*t-E)),"fan bound");bounds++;}
}
for(let t=50;t<=1000;t+=7){
 const h=11*t+2,n=t,C=Array.from({length:n},()=>12+rnd()%96),E=0,complete=[];let sum=0,cur=[];
 for(const c of C){cur.push(c);sum+=c;if(sum>=h){complete.push(cur);cur=[];sum=0;}}
 const b=complete.length,k=Math.ceil(b/2),M=complete.filter((_,i)=>i%2===0).reduce((x,a)=>x+Math.max(...a),0),tot=C.reduce((a,b)=>a+b,0);
 assert(M*t>=h*k*k&&tot<2*h*b+h,"targeted block");
 if(M<2*t){assert(2*tot+t+6*h-1<t+8*h+8*Math.sqrt(2*h*t*t),"targeted bound");bounds++;}
}
for(let i=0;i<500;i++){
 const W=1+rnd()%12,l=5+rnd()%15,t=1+rnd()%20,u=l+W;
 const D=Array.from({length:rnd()%8},()=>rnd()%(W+2));
 let S=new Set(Array.from({length:W+1},(_,i)=>t+l+i));
 for(const d of D)S=new Set([...S,...[...S].map(x=>x+d)]);
 const end=t+u+D.reduce((a,b)=>a+b,0);
 assert(S.size===end-(t+l)+1&&S.has(end)&&S.has(t+l),"absorption");
 if(u>=2*l){let T=4;while(T<t+l)T*=2;if(T>t+u&&end<T)assert(D.reduce((a,b)=>a+b,0)<t-(u-2*l),"signed budget");}
 absorptions++;
}
console.log(JSON.stringify({collections,blocks,zero,bounds,absorptions}));