// Pass 384: full-price collar bounds, exact finite flip automaton, and
// wide-interval weighted path arithmetic. Node.js, no dependencies.
function check(){
 const assert=(v,msg)=>{if(!v)throw Error(msg)};
 const add=(...xs)=>[xs.reduce((s,x)=>s+x[0],0),xs.reduce((s,x)=>s+x[1],0)];
 const hit=([l,u])=>{for(let d=4;d<=u;d*=2)if(d>=l)return true;return false};
 let fullRows=0,fullForbidden=0,seed=42;
 const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
 for(let i=0;i<180000;i++){
   const B=5+rand(29), P=1<<14;
   const sA=1+rand(B),sB=1+rand(B),sT=1+rand(B),dA=1+rand(B),dB=1+rand(B),dT=1+rand(B);
   const a=1+rand(B),b=1+rand(B),A=a+rand(B-a+1),C=b+rand(B-b+1);
   const A0=[a,A],A1=[P+sA-a,2*P-dA-A],T=[P+sT,2*P-dT];
   const opp=rand(2)===1,B0=opp?[P+sB-b,2*P-dB-C]:[b,C],B1=opp?[b,C]:[P+sB-b,2*P-dB-C];
   const choices=[1,3*B,2*P-3*B,P-3*B,2*P+5*B,5*P-3*B,Math.max(1,rand(6*P))];
   for(const q of choices){
     const ok=![add(A0,B0,[q,q]),add(A1,B1,[q,q]),add(A0,B1,T,[q,q]),add(A1,B0,T,[q,q])].some(hit);
     fullRows++;
     const banned=opp?(q<=P-3*B||q>=2*P+5*B&&q<=5*P-3*B):(q>=3*B&&q<=2*P-3*B);
     if(banned){assert(!ok,"fixed price window");fullForbidden++;}
   }
 }
 // Exact closure of all reachable states, not a finite-length experiment.
 const Q=[{p:0,mask:0,first:true}],seen=new Set(["0,0,1"]);
 for(let i=0;i<Q.length;i++){
   const x=Q[i];for(const t of x.first?[0]:[0,1])for(const h of [0,1]){
     const mask=((((x.mask<<t)&15)|1)<<h)&15;
     if(mask&8)continue;
     const y={p:x.p+t+h,mask,first:false};
     assert(y.p<=4,"reachable fifth flip");
     const key=[y.p,y.mask,0].join(",");
     if(!seen.has(key)){seen.add(key);Q.push(y);}
   }
 }
 const table=Q.slice(1).map(x=>[x.p,x.mask]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
 assert(JSON.stringify(table)===JSON.stringify([[0,1],[1,2],[1,3],[2,5],[2,6],[2,7],[4,6],[4,7]]),"state table");
 let words=0,withThree=0;
 for(let n=1;n<=9;n++)for(let mask=0;mask<2**(2*n-1);mask++){
   let p=0,has=false,starts=[];
   for(let j=0;j<n;j++){
     if(j)p+=(mask>>(2*j-1))&1;
     starts.push(p);p+=(mask>>(2*j))&1;
     if(starts.some(x=>p-x===3))has=true;
   }
   if(p>4)assert(has,"bitword");
   words++;if(has)withThree++;
 }
 // Worst-case corners of the path cost estimates. A dyadic P > 1000 B^2.
 let wide=0,fixed=0,cheap=0;
 for(const B of [4,5,10,17,100,501]){
   let P=1;while(P<=1000*B*B)P*=2;
   for(let l of [6*B,12*B,24*B,36*B]){
     const cheapLow=l,cheapHigh=2*B*l;
     if(l===6*B){assert(cheapLow>=3*B&&cheapHigh<=2*P-3*B,"cheap path");cheap++}
     if(l<=24*B){
       const min=3*P-6*B,max=3*P+6*B+2*B*l;
       assert(min>=2*P+5*B&&max<=5*P-3*B,"three flips");fixed++;
     }
     for(const r of [3,4,5]){
       const base=6-r;
       const lower=r*P+10*B+2*B*l+base*P+3*B;
       const upper=2*r*P-15*B+2*base*P-5*B;
       assert(lower<=8*P&&upper>=8*P,"8P wide path");
       wide++;
     }
   }
 }
 return {fullRows,fullForbidden,automatonStates:Q.length,table,bitWords:words,withThree,wideCornerRows:wide,fixedCornerRows:fixed,cheapCornerRows:cheap};
}
console.log(JSON.stringify(check(),null,2));
