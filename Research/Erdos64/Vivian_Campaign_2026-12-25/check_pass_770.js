function permitted(n){let p=1;while(p<n)p*=2;return 3*n<2*p}
let cases=0,survivors=0,seed=19237;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor((seed>>>8)*n/16777216)}
for(let P of [256,512,1024,2048,4096,8192,16384]){
 let top=Math.floor(101*P/100);
 for(let i=0;i<10000;i++){
  let L=P+1+rand(top-P),M=P+1+rand(top-P),d=1+rand(Math.floor((3*L-1)/7)),e=1+rand(Math.floor((3*M-1)/7));
  let A=2+d+e,C=2+L-d+M-e;cases++;
  if(A>P||C>=8*P/3)throw Error("interval");
  if([A,2+L-d+e,2+d+M-e,C].every(permitted)){survivors++;if(!(d+e<L+M+2-2*P&&d+e<P/50+2))throw Error("parallel diameter")}
 }
 let c=1/2-(49/3)*(1/50+2/P);if(c<1/25)throw Error("constant");
}
console.log("parallel pair controls",cases,"allowed cases",survivors);
console.log("coefficient at P256",1/2-(49/3)*(1/50+2/256));
console.log("PASS");