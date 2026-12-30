// Holder and span-depth arithmetic controls.
let seed=541541;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
let cases=0;for(let z=0;z<10000;z++){let L=50+rand(500),h=1+rand(80),a=1/(4+rand(12)),sumL=0,sumH=0,sum=0,ev=new Array(L+1).fill(0),s=0;
for(let k=0;k<h;k++){let l=rand(L),r=l+rand(L-l+1),H=1+rand(30);sumL+=r-l+1;sumH+=H+1;sum+=Math.pow(r-l+1,1-a)*Math.pow(H+1,a);if(r>l){ev[l]++;ev[r]--;s+=r-l}}
if(sum>Math.pow(sumL,1-a)*Math.pow(sumH,a)+1e-7)throw Error("Holder");
let depth=0,area=0,max=0;for(let j=0;j<L;j++){depth+=ev[j];area+=depth;max=Math.max(max,depth)}
if(area!==s||max*L<s)throw Error("span depth");cases++}
console.log(JSON.stringify({cases,result:"PASS"}));