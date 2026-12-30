// Synthetic checks: parity gaps and normalized lattice hole bills.
let seed=539539;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(b,m){if(!b)throw Error(m)}
let cases=0,sites=0,oddSteps=0,oddGaps=0,cancellations=0,segments=0,holes=0,minority=0;
for(let t=0;t<2000;t++){
 let n=1+rand(180),x=[0],q=0,B=0,odd=0,gaps=[];
 for(let i=0;i<n-1;i++){
  let steps=rand(7),advance=0,oddHere=0;
  for(let k=0;k<steps;k++){let a=1+rand(15);if(a%2)oddHere++;advance+=a}
  B+=advance;odd+=oddHere;q+=oddHere%2;cancellations+=oddHere-oddHere%2;
  gaps.push(advance);x.push(x.at(-1)+2+advance);
 }
 ck(q===gaps.filter(a=>a%2).length&&q<=odd,"essential parity");oddSteps+=odd;oddGaps+=q;sites+=n;
 let runs=[[x[0]]];
 for(let i=1;i<n;i++){if((x[i]-x[i-1])%2||gaps[i-1]>50)runs.push([x[i]]);else runs.at(-1).push(x[i])}
 let nh=0;for(let run of runs){let coords=run.map(v=>(v-run[0])/2);ck(coords.every(Number.isInteger),"even normalized lattice");nh+=coords.at(-1)+1-run.length}
 ck(nh<=B&&runs.length<=1+q+gaps.filter(a=>a>50).length,"hole and cut allowance");
 holes+=nh;segments+=runs.length;
 let parity=x.filter(v=>v%2===0).length>=x.filter(v=>v%2===1).length?0:1;
 let kept=x.filter(v=>v%2===parity);minority+=n-kept.length;
 let ph=(kept.at(-1)-kept[0])/2+1-kept.length;
 ck(ph<=n-kept.length+B,"minority-hole budget");
 cases++;
}
console.log(JSON.stringify({cases,sites,oddSteps,oddGaps,cancellations,segments,holes,minority,result:"PASS"}));