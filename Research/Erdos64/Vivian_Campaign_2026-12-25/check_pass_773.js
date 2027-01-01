function allowed(n){let p=1;while(p<n)p*=2;return 3*n<2*p}
let seed=91243;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor((seed>>>8)*n/16777216)}
let checked=0,survivors=0;
for(let trial=0;trial<35000;trial++){
 let k=3+rand(8),t=[];for(let i=0;i<k;i++){let P=32<<rand(9),L=P+1+rand(Math.floor((4*P-1)/3)-P),d=1+rand(Math.floor((3*L-1)/7));t.push([P,L,d])}
 let P=Math.max(...t.map(r=>r[0])),A=t.reduce((s,r)=>s+r[2]+1,0),v=new Set([A]);
 for(let [p,L,d] of t)for(let x of [...v])v.add(x+L-2*d);
 if([...v].every(allowed)){survivors++;if(3*t.reduce((s,r)=>s+r[1],0)>=14*P||t.filter(r=>r[0]===P).length>=5)throw Error("mixed cycle escaped")}
 checked++;
}
console.log("mixed-band transition controls",checked,"allowed spectra",survivors,"all satisfy largest-scale budget");
console.log("PASS");