// Pass372: fringe-and-shift arithmetic, not a regional certificate.
"use strict";
function ok(x,m){if(!x)throw Error(m)}
let seed=372;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
function sorted(S){return [...new Set(S)].sort((a,b)=>a-b);}
function runs(S){let out=[];for(let v of S){if(out.length&&out.at(-1)[1]+1===v)out.at(-1)[1]=v;else out.push([v,v]);}return out;}
function excess(S){return Math.max(...runs(S).map(([l,u])=>u-2*l));}
function powers(top){let out=[];for(let p=4;p<=top;p*=2)out.push(p);return out;}
function hasHit(V,t,r){let S=new Set(V);return powers(V.at(-1)+t+r).some(p=>{for(let d of [0,r])if(S.has(p-t-d))return true;return false;});}
function merge(I){I.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let out=[];for(let [l,u] of I){if(out.length&&l<=out.at(-1)[1]+1)out.at(-1)[1]=Math.max(out.at(-1)[1],u);else out.push([l,u]);}return out;}
function shiftHits(V,T){let I=[];for(let p of powers(V.at(-1)+T)){for(let [a,b] of runs(V)){let l=Math.max(0,p-b),u=Math.min(T,p-a);if(l<=u)I.push([l,u]);}}return merge(I);}
function shiftTests(V,T1,T2){let R=shiftHits(V,Math.max(T1+1,T2+2)),missing=new Set;for(let t=0;t<=Math.max(T1+1,T2+2);t++)if(!R.some(([a,b])=>t>=a&&t<=b))missing.add(t);
 for(let t=0;t<=T1;t++)if(missing.has(t)&&missing.has(t+1))return false;
 for(let t=0;t<=T2;t++)if(missing.has(t)&&missing.has(t+2))return false;
 return true;}
function property(V,g,K,T1,T2){
 if(!V.length)return false;let a=V[0],b=V.at(-1),S=new Set(V);
 if(b-a<g||b-2*a<K)return false;
 for(let i=0;i<=g;i++)if(!S.has(a+i)||!S.has(b-i))return false;
 if(V.some((v,i)=>i&&v-V[i-1]>g+1))return false;
 return shiftTests(V,T1,T2);
}
function fast(X,g,K,T1,T2){
 let cls=[];for(let v of X){if(cls.length&&v-cls.at(-1).at(-1)<=g+1)cls.at(-1).push(v);else cls.push([v]);}
 for(let c of cls){let R=runs(c).filter(([a,b])=>b-a>=g);if(!R.length)continue;
  let V=c.filter(v=>v>=R[0][0]&&v<=R.at(-1)[1]);if(property(V,g,K,T1,T2))return V;
 }
 return null;
}
let hullTests=0,accepts=0,shiftControlCount=0;
for(let i=0;i<2500;i++){
 let g=1+rnd(4),K=rnd(19)-4,T1=rnd(20),T2=rnd(20),start=2+rnd(25),X=[];
 for(let j=0;j<50;j++)if(rnd(5)!==0)X.push(start+j);
 let brute=false;
 for(let a=0;a<X.length;a++)for(let b=a;b<X.length;b++)if(property(X.slice(a,b+1),g,K,T1,T2))brute=true;
 let V=fast(X,g,K,T1,T2);ok(Boolean(V)===brute,"extremal cluster scan");if(V)accepts++;
 let converted=shiftTests(X,T1,T2),direct=true;
 for(let t=0;t<=T1;t++){direct&&=hasHit(X,t,1);shiftControlCount++;}
 for(let t=0;t<=T2;t++){direct&&=hasHit(X,t,2);shiftControlCount++;}
 ok(converted===direct,"dyadic translated hit sets");hullTests++;
}
let pairTests=0,tripleTests=0;
for(let z=0;z<6000;z++){
 let g=1+rnd(5),V=[];
 for(let k=0;k<3;k++){
  let a=2+rnd(25),len=g+rnd(30),b=a+len,A=[a,a+g,b-g,b];for(let i=0;i<=g;i++){A.push(a+i,b-i);}
  let x=a+g;while(x<b-g){x+=1+rnd(g+1);if(x<b-g)A.push(x);}
  V.push(sorted(A));
 }
 let S=sorted(V[0].flatMap(x=>V[1].map(y=>x+y)));
 ok(S.length===S.at(-1)-S[0]+1,"full pair hull");
 let Q=sorted(S.flatMap(x=>V[2].map(y=>x+y)));
 ok(Q.length===Q.at(-1)-Q[0]+1,"full triple hull");pairTests++;tripleTests++;
}
// Deliberately illustrative B, not an independent regional certificate.
const B=60,J=137,g=2,P0=352*B+J-1,K=Math.max(Math.ceil((P0+4)/2),J+2*B+1),T1=g+J+2*B+2,T2=2*B+2;
const a=12288,b=2*a+K,D=16384;
let V=[];for(let v=a;v<=b;v++)if(v%4<2||v<=a+g||v>=b-g||(v>=D-T1-2&&v<=D))V.push(v);
ok(property(V,g,K,T1,T2),"illustrative mask passes");
let H=1+2*J*(1+4)*B;ok(b<=H,"illustrative first window");
let oldE1=excess(sorted(V.flatMap(x=>[x,x+1]))),oldE2=excess(sorted(V.flatMap(x=>[x,x+2])));
ok(oldE1<2*B+J+2,"old hole check fails");
let contextTests=0;
for(let z=0;z<2000;z++){
 let k=1+rnd(5),u=2*k+rnd(J+2*B),w=Math.max(1,u+1-J)+rnd(10),s=rnd(2*B+k+2)-k-1,sigma=rnd(2)*2,t=u+s+sigma;
 if(w>=g){let lo=a+t,hi=b+t+w;ok(hi-2*lo>=-2,"large context excess");}
 else{ok(t>=0&&t<=T1&&hasHit(V,t,1),"small context actual hit");}
 contextTests++;
}
console.log(JSON.stringify({hullTests,accepts,shiftControlCount,pairTests,tripleTests,illustrative:{B,J,g,H,P0,K,T1,T2,a,b,menuSize:V.length,oldE1,oldE2,passes:true,verifiedRegionalBound:false},contextTests},null,2));
