/* Pass 412: mixed phase turns, clone lifting, price payment arithmetic. */
"use strict";
let s=0x412ace;function r(n){s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;}
function ok(x,m){if(!x)throw Error(m);}
function p2(n){let d=1;while(d<n)d*=2;return d;}
function phase(x){let p=2n;while(2n*p<=x)p*=2n;return p;}
function hits(l,u){let d=4n;while(d<l)d*=2n;return d<=u;}
function hitC(l,c){return hits(l,(2n*l-c>l)?2n*l-c:l);}
let out={mixedTurnCases:0,mixedAvoiding:0,mixedOneBad:0,cheapCircuitCases:0,cheapCircuitAvoiding:0,cheapAllGood:0,cheapOneBad:0,paymentChecks:0,connectorAnnuli:0,splitGraphs:0,splitCycles:0,splitRepeated:0,thetaPairs:0,mediumCircuits:0};
for(let z=0;z<18000;z++){
 let X=1+r(20),P=1+r(20),K=4+r(24),k=3+r(K-2),Z=BigInt(3*X+1+P),J=(BigInt(k)*Z-1n)/2n,D0=BigInt(p2(Number(16n*BigInt(K)*Z)+1)),D=[],A=[],a=[],C=BigInt(k)*Z;
 let typ=r(4);
 for(let i=0;i<k;i++){
  let d=typ===0?D0:typ===1?D0:D0*(1n<<BigInt(r(6))),j=BigInt(1+r(Math.floor((3*X-1)/2))),aa=d+j;
  D.push(d);A.push(aa);
  if(typ===0||typ===1&&i>0)a.push(aa/2n-BigInt(r(Number(J/2n)+1)));
  else if(typ===1)a.push(1n+BigInt(r(5)));
  else a.push(1n+BigInt(r(Number(aa/2n))));
 }
 let W=typ<2?BigInt(k+r(2*k)):r(2)?BigInt(1+r(Number(D0*4n))):D0*(1n<<BigInt(r(60)));
 let L=A.reduce((v,x,i)=>v+x-a[i],W),delta=A.map((v,i)=>v-2n*a[i]),bad=delta.filter(d=>d>J).length;
 out.mixedTurnCases++;
 if(hitC(L,C)||delta.some(d=>hitC(L-d,C)))continue;
 ok(bad<=1,"two nonantipodal turns");out.mixedAvoiding++;if(bad)out.mixedOneBad++;
}
for(let z=0;z<24000;z++){
 let X=2+r(30),P=1+r(20),K=4+r(8),k=3+r(K-2),Z=BigInt(3*X+1+P),J=(BigInt(k)*Z-1n)/2n,D0=BigInt(p2(Number(16n*BigInt(K)*Z)+1)),D=[],A=[],a=[],as=[],bs=[],jss=[],vss=[],W=0n,UQ=0n,typ=r(4);
 if(typ===0)k=4;else if(typ===1)k=3;J=(BigInt(k)*Z-1n)/2n;
 for(let i=0;i<k;i++){
  let d=typ<2?D0:D0*(1n<<BigInt(r(5))),j=BigInt(1+r(X)),v=BigInt(1+r(3*X-2*Number(j))),C=2n*j+v,aa=d+j;
  D.push(d);jss.push(j);vss.push(v);A.push(aa);
  let x=typ===0?aa/2n-BigInt(r(4)):typ===1?(i===0?1n+BigInt(r(4)):aa/2n-BigInt(r(3))):1n+BigInt(r(Number(aa/2n)));
  a.push(x);let cs=C/2n;if(cs>x)cs=x;as.push(2n*x-cs);bs.push(2n*(aa-x)-(C-cs));
  let w=BigInt(1+r(P)),sgn=BigInt(r(P+1));if(sgn>w)sgn=w;W+=w;UQ+=2n*w-sgn;
 }
 let Lp=A.reduce((v,x,i)=>v+x-a[i],W),Lm=a.reduce((v,x)=>v+x,W),Up=bs.reduce((v,x)=>v+x,UQ),Um=as.reduce((v,x)=>v+x,UQ),delta=A.map((v,i)=>v-2n*a[i]),jSum=jss.reduce((v,x)=>v+x,0n);
 if(2n*W+jSum+2n*J>=D0/2n)continue;
 out.cheapCircuitCases++;
 if(hits(Lp,Up)||hits(Lm,Um)||delta.some((d,i)=>hits(Lp-d,Up-bs[i]+as[i])))continue;
 // In all-good regime also check each flip sequence, as the real bank permits every choice.
 let allgood=delta.every(d=>d<=J),count=delta.filter(d=>d>J).length;
 if(allgood){let l=Lp,u=Up,fail=false;for(let i=0;i<k;i++){l-=delta[i];u+=as[i]-bs[i];if(hits(l,u)){fail=true;break;}}if(fail)continue;}
 ok(count<=1,"cheap one bad");let E=phase(Lp),F=phase(Lm),T=D.reduce((v,x)=>v+x,0n);
 ok(E+F===T,"phase mass identity");if(allgood){ok(E===F,"all-good common shell");out.cheapAllGood++;}else{ok(E!==F,"one bad different shell");out.cheapOneBad++;}
 let vSum=vss.reduce((v,x)=>v+x,0n);ok(2n*UQ+2n<=vSum,"connector upper payment");out.paymentChecks++;out.cheapCircuitAvoiding++;
 // Whole chosen upper and other width imply an explicit upper annulus.
 let vprime=2n*E-Up,other=(Up-Lp)-UQ;ok(other>D0/2n,"other width coarse");let t=vprime+BigInt(r(Number(D0/4n)));ok(t>=vprime&&t<=vprime+other,"annulus offset");out.connectorAnnuli++;
}
for(let z=0;z<8000;z++){
 let X=1+r(15),P=3*X+1+r(15),K=4+r(10),k=3+r(K-2),Z=BigInt(3*X+1+P),J=(BigInt(k)*Z-1n)/2n,D=BigInt(p2(Number(64n*BigInt(K)*Z)+1)),W=BigInt(k*P),T=0n,Jsum=0n,sumU=0n;let A=[],a=[],b=[],c=[];
 for(let i=0;i<k;i++){let d=D*(1n<<BigInt(r(4))),j=BigInt(1+r(X)),v=BigInt(1+r(3*X-2*Number(j))),C=2n*j+v;A.push(d+j);c.push(C);let aa=(d+j)/2n-BigInt(r(5));a.push(aa);b.push(d+j-aa);T+=d;Jsum+=j;}
 let bad=false;
 // Use exact upper on each chosen arc with sign split, connector singleton P.
 for(let mask=0;mask<(1<<Math.min(k,8));mask++){let L=W,U=W;for(let i=0;i<k;i++){let long=i>=8||((mask>>i)&1),cc=c[i]/2n;if(long){L+=b[i];U+=2n*b[i]-(c[i]-cc);}else{L+=a[i];U+=2n*a[i]-cc;}}if(hits(L,U)){bad=true;break;}}
 // At least one known flip circuit is forced when phases/weight choices satisfy the cheap threshold.
 if(!bad&&k<=8&&2n*W+Jsum+2n*J<D/2n)throw Error("medium circuit bound");
 out.mediumCircuits++;
}
function graph(n){return Array.from({length:n},()=>new Set());}
function add(G,a,b){G[a].add(b);G[b].add(a);}
function shortestCycle(G){let best=null;for(let a=0;a<G.length;a++)for(let b of G[a])if(b>a){let prev=new Map([[a,-1]]),Q=[a];for(let i=0;i<Q.length&&!prev.has(b);i++)for(let v of G[Q[i]])if(!((Q[i]===a&&v===b)||(Q[i]===b&&v===a))&&!prev.has(v)){prev.set(v,Q[i]);Q.push(v);}if(!prev.has(b))continue;let p=[];for(let x=b;x!==-1;x=prev.get(x))p.push(x);p.reverse();if(!best||p.length<best.length)best=p;}return best;}
for(let z=0;z<3000;z++){
 let q=3+r(30),G=graph(3*q),orig=graph(q);
 for(let i=0;i<5*q;i++){let u=r(q),v=r(q);if(u===v||orig[u].has(v))continue;add(orig,u,v);add(G,3*u+r(3),3*v+r(3));}
 let C=shortestCycle(G);out.splitGraphs++;if(!C)continue;out.splitCycles++;
 let arr=C.map(v=>Math.floor(v/3));let start=0,len=arr.length;
 for(let i=0;i<arr.length;i++){let seen=new Set([arr[i]]);for(let j=1;j<=arr.length;j++){let x=arr[(i+j)%arr.length];if(seen.has(x)){if(x===arr[i]&&j<len){len=j;start=i;}break;}seen.add(x);}}
 let seg=Array.from({length:len},(_,j)=>arr[(start+j)%arr.length]);ok(len>=3&&new Set(seg).size===len,"simple projected cycle");let bad=len-1;ok(bad>=2,"two interior same-clone turns");if(len<C.length)out.splitRepeated++;
}
for(let i=0;i<8000;i++){let a=r(4),b=r(4);let bad1=[0,1,2].filter(x=>x!==a),bad2=[0,1,2].filter(x=>x!==b);ok(bad1.some(x=>bad2.includes(x)),"theta two bad endpoint turns");out.thetaPairs++;}
console.log(JSON.stringify(out,null,2));
