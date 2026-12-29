/* Pass 406 independent arithmetic and finite graph controls. No external inputs. */
"use strict";
let z=0x406ace21;
function r(n){z^=z<<13;z^=z>>>17;z^=z<<5;return (z>>>0)%n;}
function ok(x,m){if(!x)throw Error(m);}
function hasPower(a,b){a=BigInt(a);b=BigInt(b);let d=4n;while(d<a)d*=2n;return d<=b;}
function power(n){let d=1;while(d<n)d*=2;return d;}
let out={sectorCircuit2:0,sectorCircuit3:0,sectorCircuitLong:0,pairCases:0,pairAvoidingCases:0,pairNear:0,pairAntipodal:0,colorPairs:0,shortGirthPeels:0,projectionEdges:0,slotAnnulusTests:0,forbiddenAnnulusHits:0,menuGaps:0,nonEscapeCaps:0,dominantDichotomies:0,ratioCounts:0,childSumCases:0};
for(let i=0;i<24000;i++){
 let X=1+r(100),P=1+r(200),K=4+r(40),Z=3*X+1+P,D=power(16*K*Z+1)*2**r(5),Q=4*X+2*P+4,k=2+r(K-1);
 let A=[],a=[],W=0;for(let j=0;j<k;j++){A.push(D+1+r(Math.floor((3*X-1)/2)));a.push(k===2?Q+r(D/4-Q+1):1+r(D/4));W+=1+r(P);}
 const C=k*Z;
 const allLong=A.reduce((s,x,j)=>s+x-a[j],W);
 const hit=L=>hasPower(L,Math.max(L,2*L-C));
 if(k===2){ok(hit(allLong),"parallel sector hit");out.sectorCircuit2++;}
 else if(k===3){ok(hit(allLong),"triple sector hit");out.sectorCircuit3++;}
 else {let j=r(k),other=allLong-A[j]+2*a[j];ok(hit(allLong)||hit(other),"long sector switch");out.sectorCircuitLong++;}
}
for(let i=0;i<16000;i++){
 let X=1+r(10),P=1+r(20),Z=3*X+1+P,D=power(64*Z+1)*2**r(6),j1=1+r(Math.floor((3*X-1)/2)),j2=1+r(Math.floor((3*X-1)/2)),W=2+r(P)+r(P),T=j1+j2+2*W,J=Z-1,A=D+j1,B=D+j2;
 let m1=Math.floor(A/2),m2=Math.floor(B/2),a,b;
 switch(r(3)){case 0:a=1+r(m1);b=1+r(m2);break;case 1:a=1+r(Math.min(T,m1));b=1+r(Math.min(T,m2));break;default:a=m1-r(Math.min(T,m1));b=m2-r(Math.min(T,m2));}
 let L=[a+b+W,a+B-b+W,A-a+b+W,A-a+B-b+W];
 out.pairCases++;
 if(L.some(x=>hasPower(x,Math.max(x,2*x-2*Z))))continue;
 out.pairAvoidingCases++;
 if(L[0]<=T-1){ok(a<=T&&b<=T,"close pair");out.pairNear++;}
 else {ok(L[0]>D&&a>=A/2-T&&b>=B/2-T,"antipodal pair");out.pairAntipodal++;}
}
for(let i=0;i<8000;i++){
 let X=1+r(100),P=2,Z=3*X+3,K=4+r(20),D=power(16*K*Z+1),A=D+1+r(Math.floor((3*X-1)/2)),Q=4*X+8;
 let a=r(A),b=r(A);
 if(a===b)continue;
 if(Math.floor(a/(D/4))===Math.floor(b/(D/4))&&(a-b)%Q===0){ok(Math.abs(a-b)<D/4&&Math.abs(a-b)>=Q,"sector residue separation");out.colorPairs++;}
 // Deliberately construct a matching contact in the same sector.
 let top=Math.min(A-1,(Math.floor(a/(D/4))+1)*(D/4)-1);
 if(top-a>=Q){b=a+Q*(1+r(Math.floor((top-a)/Q)));ok(Math.floor(a/(D/4))===Math.floor(b/(D/4))&&b-a>=Q&&b-a<D/4,"constructed separated contact");out.colorPairs++;}
}
function graph(n){return Array.from({length:n},()=>new Set());}
function dist(G,a,b,L){let q=[a],d=new Map([[a,0]]);for(let i=0;i<q.length;i++){let u=q[i];if(u===b)return d.get(u);if(d.get(u)===L)continue;for(let v of G[u])if(!d.has(v)){d.set(v,d.get(u)+1);q.push(v);}}return Infinity;}
for(let i=0;i<1000;i++){
 let n=3+r(100),t=Math.ceil(Math.log2(n+1)),K=2*Math.max(2,t),G=graph(n);
 for(let j=0;j<6*n;j++){let a=r(n),b=r(n);if(a!==b&&!G[a].has(b)&&dist(G,a,b,K-1)>=K){G[a].add(b);G[b].add(a);}}
 let e=G.reduce((s,x)=>s+x.size,0)/2,H=G.map(s=>new Set(s)),done=new Set();
 while(done.size<n){let u=H.findIndex((s,j)=>!done.has(j)&&s.size<=2);ok(u>=0,"short-girth peeling");done.add(u);for(let v of H[u])H[v].delete(u);H[u].clear();}
 ok(e<=2*n-3,"simple projection edge count");out.shortGirthPeels++;out.projectionEdges+=e;
}
for(let i=0;i<18000;i++){
 let j=1+r(20),v=1+r(20),c=2*j+v,D=power(10*c+100)*2**r(5),a=1+r(8),b=a+c,L=D+j,W=D-j-v;
 // Choose widths of a active slots summing W; each at least 2.
 let rem=W,ws=[];for(let t=0;t<a-1;t++){let w=2+r(rem-2*(a-t-1)-1);ws.push(w);rem-=w;}ws.push(rem);
 ok(ws.reduce((s,x)=>s+x,0)===W&&b-a===c,"chosen sign/width");
 let caps=0,esc=[];
 for(let w of ws){
  let l=w-1,u=2*l+1,Wo=W-w,lowOther=L-l,upOther=2*D-v-u;
  let t1=j+r(Wo+1),t2=v+r(Wo+1);
  if(l-t1>=1){ok(l-t1+lowOther<=D&&l-t1+upOther>=D,"lower annulus");out.forbiddenAnnulusHits++;}
  ok(u+t2+lowOther<=2*D&&u+t2+upOther>=2*D,"upper annulus");out.forbiddenAnnulusHits++;
  out.slotAnnulusTests+=2;
  let d=Math.max(1,l-r(j)),p=u+r(v);ok(p-2*d<=c-2,"non-escape margin cap");out.nonEscapeCaps++;
  if(r(3)===0){let hi=u+v+Wo+1+r(100);ok(hi-(u+v-1)>=Wo+2,"forced escape gap");esc.push(w);out.menuGaps++;}
 }
 if(esc.length){if(!esc.some(w=>w<=W/2))ok(esc.length===1&&esc[0]>W/2,"unique dominant slot");out.dominantDichotomies++;}
 let R=1+r(10);
 if(W>=2*R*c){let n=ws.filter(w=>(2*R+1)*w>=W+2-R*c).length;ok(n<2*(2*R+1),"fixed-ratio escaping count");out.ratioCounts++;}
}
function maxGap(A){let m=0;for(let i=1;i<A.length;i++)m=Math.max(m,A[i]-A[i-1]);return m;}
for(let i=0;i<8000;i++){
 let k=1+r(5),A=[0],g=0;
 for(let j=0;j<k;j++){let B=[1];for(let t=0;t<1+r(6);t++)B.push(B[B.length-1]+1+r(15));g=Math.max(g,maxGap(B));A=[...new Set(A.flatMap(x=>B.map(y=>x+y)))].sort((x,y)=>x-y);}
 ok(maxGap(A)<=g,"child sum gap transfer");out.childSumCases++;
}
console.log(JSON.stringify(out,null,2));
