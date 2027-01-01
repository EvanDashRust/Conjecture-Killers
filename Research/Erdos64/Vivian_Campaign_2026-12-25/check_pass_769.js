// Pass769: arithmetic controls, no graph-order census.
function allowed(n){let p=1;while(p<n)p*=2;return 3*n<2*p}
function spectrum(types){let a=types.reduce((s,[L,d])=>s+1+d,0),v=new Set([a]);for(let [L,d] of types){let off=L-2*d;for(let x of [...v])v.add(x+off)}return [...v].sort((a,b)=>a-b)}
let seed=59178;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor((seed>>>8)*n/16777216)}
let count=0,shortA=0;
for(let P of [8,16,32,64,128,256,1024,4096]){
 let maxL=Math.floor((4*P-1)/3);
 if(maxL<=P)continue;
 for(let z=0;z<4000;z++){
  let k=4+rand(5),types=Array.from({length:k},()=>{let L=P+1+rand(maxL-P),D=Math.floor((3*L-1)/7);return [L,1+rand(D)]});
  let S=spectrum(types),A=S[0],C=S.at(-1),G=Math.max(...types.map(([L,d])=>L-2*d));
  if(A<3*G)shortA++;
  if(C*3<4*A||!S.some(x=>!allowed(x)))throw Error("compatible multi-cell cycle escaped "+JSON.stringify(types));
  count++;
 }
}
let counter=[[1330,100],[1090,466],[1090,466]],S=spectrum(counter);if(!S.every(allowed))throw Error("triangle control failed");console.log("same-band cycles with >=4 cells",count,"short-A",shortA);
console.log("three-cell allowed-spectrum control",JSON.stringify({types:counter,spectrum:S}));
// Verify the arc packing bound for randomly selected port sets. 
let portChecks=0;
for(let L=33;L<=200;L++)for(let j=0;j<40;j++){
 let h=Array.from({length:L},()=>rand(5)<3),n=h.filter(Boolean).length,arcs=[];
 for(let i=0;i<L;i++)if(h[i]&&h[(i+2)%L])arcs.push([i,(i+1)%L,(i+2)%L]);
 if(arcs.length<n-L/2)throw Error("independent cap");
 let used=new Set,m=0;for(let a of arcs)if(!a.some(i=>used.has(i))){m++;for(let i of a)used.add(i)}
 if(5*m<arcs.length||5*m<n-L/2)throw Error("arc packing");
 portChecks++;
}
console.log("distance-two arc packing controls",portChecks);
console.log("PASS");