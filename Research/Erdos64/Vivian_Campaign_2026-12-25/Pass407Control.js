/* Pass 407 independently replayed arithmetic and finite packing controls. */
"use strict";
let s=0x407bca21;function r(n){s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;}
function ok(x,m){if(!x)throw Error(m);}
function hit(a,c){let p=4n;while(p<a)p*=2n;let b=2n*a-c;return p<= (b>a?b:a);}
function p2(n){let d=1;while(d<n)d*=2;return d;}
let out={mixedCircuits:0,mixedUnequalPairs:0,mixedEqualPairs:0,mixedEqualAvoiding:0,duplicateLabelTests:0,selfEarCases:0,selfEarAvoiding:0,selfOrdinary:0,selfExpensive:0,selfAntipodal:0,pairedExpensive:0,antipodalPairs:0,antipodalPairAvoiding:0,monotoneTriples:0,packingGraphs:0,packingReplacementChecks:0};
for(let z=0;z<20000;z++){
 let X=1+r(30),P=1+r(40),K=4+r(15),Z=BigInt(3*X+1+P),D0=p2(Number(16n*BigInt(K)*Z)+1),k=2+r(K-1);
 let D=[],A=[],a=[],C=BigInt(k)*Z;
 for(let i=0;i<k;i++){let d=D0*2**r(7);if(k===2&&i===1&&r(3)===0)d=Number(D[0]);D.push(BigInt(d));A.push(BigInt(d+1+r(Math.floor((3*X-1)/2))));a.push(BigInt(1+r(d/4)));}
 let W=r(2)?BigInt(1+r(D0*128)):BigInt(D0)*(1n<<BigInt(r(68)));
 if(k===2&&D[0]===D[1]&&r(2)===0)W=a[0]+a[1]+BigInt(r(2*Number(Z)+1))-Z;
 if(W<BigInt(k))W=BigInt(k);
 let L=A.reduce((v,x,i)=>v+x-a[i],W);
 let hits=hit(L,C)||A.some((x,i)=>hit(L-x+2n*a[i],C));
 if(k>=3){ok(hits,"mixed cycle sector");out.mixedCircuits++;}
 else if(D[0]!==D[1]){ok(hits,"unequal-phase pair");out.mixedUnequalPairs++;}
 else {out.mixedEqualPairs++;if(!hits&&!hit(W+a[0]+a[1],C)){let E=2n*D[0];ok(L>E&&L<=E+Z-1n,"equal phase band");let d=W-a[0]-a[1];ok(d<=Z&&d>=-Z,"equal phase metric");out.mixedEqualAvoiding++;}}
}
for(let z=0;z<1000;z++){
 let X=1+r(20),P=2+r(20),Z=BigInt(3*X+1+P),D=BigInt(p2(Number(64n*Z)+1)),A=D+1n,a=1n,W=4n,C=2n*Z;
 let vals=[W+2n*a,W+A,W+A,W+2n*A-2n*a];
 ok(vals.every(L=>!hit(L,C)),"nonvacuous equal-phase shell");
 ok(W-2n*a<=Z,"nonvacuous metric");out.mixedEqualPairs++;out.mixedEqualAvoiding++;
}
for(let i=0;i<12000;i++){
 let X=1+r(80),Z=BigInt(3*X+3),D=BigInt(p2(Number(64n*Z)+1)),Q=4*X+8,j=BigInt(1+r(Math.floor((3*X-1)/2))),a=BigInt(Q+r(Number(D/4n)-Q+1));
 ok(hit(D+j-a+2n,Z),"duplicate bare label");out.duplicateLabelTests++;
}
for(let i=0;i<24000;i++){
 let X=1+r(40),P=1+r(30),Z=BigInt(3*X+1+P),J=(Z-1n)/2n,D=BigInt(p2(Number(64n*Z)+1)),j=BigInt(1+r(Math.floor((3*X-1)/2))),A=D+j,a,w;
 switch(r(4)){
 case 0:a=1n+BigInt(r(Number(A/2n)));w=a+BigInt(r(Number(2n*Z)+1))-Z;break;
 case 1:a=1n+BigInt(r(Number(Z)));w=D+a+BigInt(r(Number(2n*Z)+1))-Z;break;
 case 2:a=A/2n-BigInt(r(Number(J)+1));w=D*(1n<<BigInt(r(60)));break;
 default:a=1n+BigInt(r(Number(A/2n)));w=1n+BigInt(r(Number(4n*D)));
 }
 if(w<1n)w=1n;
 let Ls=w+a,Ll=w+A-a;if(Ls<3n)continue;
 out.selfEarCases++;
 if(hit(Ls,Z)||hit(Ll,Z))continue;
 out.selfEarAvoiding++;
 let delta=A-2n*a;
 if(delta<=2n*J){out.selfAntipodal++;continue;}
 if(Ll>D&&Ll<=D+J){ok(Ls<D,"ordinary smaller phase");out.selfOrdinary++;}
 else {ok(Ll>2n*D&&Ll<=2n*D+J&&a<=Z,"expensive local return");out.selfExpensive++;}
}
for(let i=0;i<7000;i++){
 let X=1+r(30),P=1+r(20),Z=BigInt(3*X+1+P),J=(Z-1n)/2n,D=BigInt(p2(Number(64n*Z)+1)),j=BigInt(1+r(Math.floor((3*X-1)/2))),e1=1n+BigInt(r(Number(J))),e2=1n+BigInt(r(Number(J)));
 ok(hit(3n*D+e1+e2-j,3n*Z),"two disjoint expensive detours");out.pairedExpensive++;
}
for(let i=0;i<16000;i++){
 let X=1+r(30),P=1+r(30),Z=BigInt(3*X+1+P),J=(Z-1n)/2n,D=BigInt(p2(Number(128n*Z)+1)),j=BigInt(1+r(Math.floor((3*X-1)/2))),A=D+j;
 let d=4n*Z+1n+BigInt(r(Number(D/16n-4n*Z-1n)+1)),d2=d+BigInt(r(Number(2n*J)+1))-J;let g=d+d2;
 ok(g>7n*Z&&g<D/4n,"antipodal separated gaps");
 let W=r(2)?g+BigInt(r(Number(2n*Z)+1))-Z: D*(1n<<BigInt(r(55)));if(W<2n)W=2n;
 let x=W+g,y=W+A-g;out.antipodalPairs++;
 if(hit(x,2n*Z)||hit(y,2n*Z))continue;
 let dif=W-g;ok(dif<=Z&&dif>=-Z,"antipodal pair metric");out.antipodalPairAvoiding++;
}
for(let i=0;i<12000;i++){let Z=1+r(100),d12=7*Z+1+r(100*Z),d23=7*Z+1+r(100*Z),w1=1+r(d12),w2=d12-w1+r(2*Z+1)-Z,w3=d23-w2+r(2*Z+1)-Z;if(w2>=1&&w3>=1&&Math.abs(w1+w3-d12-d23)<=Z){ok(2*w2<=3*Z,"metric middle");out.monotoneTriples++;}}
// Fixed weights; choose a maximum disjoint cycle packing, tie-break by sum of preceding phases.
function phase(L){let d=1;while(2*d<=L)d*=2;return d;}
for(let i=0;i<800;i++){
 let n=6+r(5),G=Array.from({length:n},()=>new Map());
 for(let j=0;j<10*n;j++){let a=r(n),b=r(n);if(a!==b&&G[a].size<3&&G[b].size<3&&!G[a].has(b)){let p=1+r(30);G[a].set(b,p);G[b].set(a,p);}}
 let cycles=[];
 for(let a=0;a<n;a++){function dfs(u,P,mask,L){for(let [v,w] of G[u]){if(v===a&&P.length>=3&&P[1]<P[P.length-1])cycles.push({P:[...P],mask,ph:phase(L+w)});else if(v>a&&!(mask&(1<<v)))dfs(v,[...P,v],mask|(1<<v),L+w);}}dfs(a,[a],1<<a,0);}
 let states=new Map([[0,{q:0,p:0,cs:[]}]]);
 for(let c of cycles){for(let [mask,o] of [...states])if(!(mask&c.mask)){let m=mask|c.mask,v={q:o.q+1,p:o.p+c.ph,cs:[...o.cs,c]},old=states.get(m);if(!old||v.q>old.q||(v.q===old.q&&v.p<old.p))states.set(m,v);}}
 let best={q:0,p:0,cs:[]},mask=0;for(let [m,v] of states)if(v.q>best.q||(v.q===best.q&&v.p<best.p)){best=v;mask=m;}
 for(let c of best.cs){let others=mask^c.mask;for(let b of cycles)if(!(b.mask&others)){ok(b.ph>=c.ph,"phase-minimal packing replacement");out.packingReplacementChecks++;}}
 out.packingGraphs++;
}
console.log(JSON.stringify(out,null,2));
