function allowed(n){let p=1;while(p<n)p*=2;return 3*n<2*p}
let s=17239;function rand(n){s=(Math.imul(s,1664525)+1013904223)>>>0;return Math.floor((s>>>8)*n/16777216)}
function test(L,M,d,e){return [2+d+e,2+L-d+e,2+d+M-e,2+L-d+M-e].every(allowed)}
let checked=0,survived=0,clusterChecks=0;
for(let z=0;z<50000;z++){
 let P=32<<rand(6),Q=P*(8<<rand(6)),L=P+1+rand(Math.floor((4*P-1)/3)-P),M=Q+1+rand(Math.floor((4*Q-1)/3)-Q),d=1+rand(Math.floor((3*L-1)/7)),e=1+rand(Math.floor((3*M-1)/7));
 let D=M-Q,S=D+4*P/7+2,F=Q/2-4*P/7-2;
 if(!(S<F))throw Error("near/far thresholds overlap");
 if(test(L,M,d,e)){survived++;if(!(e<S||e>F))throw Error("pair gap");}
 checked++;
}
for(let z=0;z<2000;z++){
 let P=32<<rand(5),Q=P*(8<<rand(5)),L=P+1+rand(Math.floor((4*P-1)/3)-P),M=Q+1+rand(Math.floor((4*Q-1)/3)-Q);
 let XL=Math.floor((3*L-1)/7),YM=Math.floor((3*M-1)/7),T=[];
 for(let j=0;j<50;j++){let x=rand(XL+1),y=rand(YM+1);if(T.every(([a,b])=>a!==x&&b!==y&&test(L,M,Math.abs(a-x),Math.abs(b-y))))T.push([x,y])}
 let y0=Math.min(...T.map(x=>x[1])),D=M-Q,S=D+4*P/7+2,F=Q/2-4*P/7-2;
 let near=T.filter(([x,y])=>y-y0<S),far=T.filter(([x,y])=>y-y0>F);
 if(near.length+far.length!==T.length)throw Error("partition");
 for(let c of [near,far])if(c.length&&Math.max(...c.map(x=>x[1]))-Math.min(...c.map(x=>x[1]))>S)throw Error("diameter");
 clusterChecks++;
}
// Abstract nested-partition volume controls (never builds astronomically many vertices).
let abstractLevels=0;for(let j=1;j<=40;j++){let Lj=5n*8n**BigInt(j),sum=Lj;for(let i=1;i<j;i++)sum+=2n**BigInt(j-1-i)*5n*8n**BigInt(i);sum+=2n**BigInt(j-1)*5n;if(sum*6n>=7n*Lj)throw Error("nested bill");abstractLevels++}
console.log("two-body spectra",checked,"allowed",survived);
console.log("compatible rectangle cluster controls",clusterChecks);
console.log("abstract saturated hierarchy level arithmetic",abstractLevels);
console.log("PASS");