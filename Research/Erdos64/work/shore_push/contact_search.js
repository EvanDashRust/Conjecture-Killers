// Deterministic local search for two-link-avoiding rail matchings, also avoiding
// unit alternating rectangles (the only crossing octagons with four links).
// A failed run has no exclusion meaning.
const fs = require("fs");
const p = Number(process.argv[2] || 64);
let state = Number(process.argv[3] || 5041) >>> 0;
const initialSeed = state;
let limit = Number(process.argv[4] || 50000);
function random(n) {
  state ^= state << 13; state ^= state >>> 17; state ^= state << 5;
  return (state >>> 0) % n;
}
const dyadic = n => n >= 4 && (n & (n - 1)) === 0;
const bad = Array.from({length: 2*p+1}, (_,g) => dyadic(g+2) || dyadic(2*p+4-g));
const f = Array.from({length:p+1}, (_,i)=>i);
const g = f.slice();
function swap(i,j) {
  [f[i], f[j]] = [f[j], f[i]];
  g[f[i]]=i; g[f[j]]=j;
}
function touches(i,j) {
  const seen = new Set();
  for (const a of [i,j]) for (let k=0; k<=p; k++)
    if (a!==k && bad[Math.abs(a-k)+Math.abs(f[a]-f[k])])
      seen.add(Math.min(a,k)*(p+1)+Math.max(a,k));
  // Each crossing 8-cycle is an alternating square of the two linear orders.
  // Count affected squares by their smallest vertex and its unique red partner.
  for (const a of [i,j]) for (const b of [a-1,a+1]) {
    if (b<0 || b>p) continue;
    for (const z of [f[b]-1,f[b]+1]) {
      if (z<0 || z>p) continue;
      const c = g[z]; if (c === a) continue;
      for (const d of [c-1,c+1]) {
        if (d<0 || d>p || d===a || d===b || Math.abs(f[d]-f[a]) !== 1) continue;
        const pts=[a,b,c,d].sort((u,v)=>u-v);
        seen.add((p+1)**2+pts.reduce((id,v)=>id*(p+1)+v,0));
      }
    }
  }
  return seen.size;
}
function cost() {
  let total=0;
  for (let i=0; i<=p; i++) for (let j=i+1;j<=p;j++)
    if(bad[j-i+Math.abs(f[i]-f[j])])total++;
  let sq4=0;
  for(let a=0; a<=p; a++)for(const b of [a-1,a+1])if(b>a && b<=p)
    for(const z of [f[b]-1,f[b]+1])if(z>=0 && z<=p){
      const c=g[z];if(c<=a)continue;
      for(const d of [c-1,c+1])if(d>a && d<=p && d!==b && Math.abs(f[d]-f[a])===1)sq4++;
    }
  return total+sq4;
}
for(let i=p;i>1;i--)swap(i,i%2+2*random(1+Math.floor(i/2)));
let score=cost(),best=score,record=f.slice();
for(let k=1;k<=limit;k++){
  const i=random(p+1),j=i%2+2*random(1+Math.floor((p-i%2)/2));
  if(i===j)continue;
  const before=touches(i,j);swap(i,j);const delta=touches(i,j)-before;
  const temperature=0.17+1.3*(1-(k%6000)/6000)**2;
  if(delta<=0 || random(1000000)<1000000*Math.exp(-delta/temperature))score+=delta;
  else swap(i,j);
  if(score<best){
    const verified=cost();
    if(verified!==score)throw new Error(`delta mismatch ${verified} vs ${score}`);
    best=score;record=f.slice();
    if(!score){
      const data={p,seed:initialSeed,iterations:k,permutation:record};
      fs.writeFileSync(__dirname+"/contact_matching_"+p+".json",JSON.stringify(data));
      console.log("verified",p,k);process.exit(0);
    }
  }
}
console.log("unknown",p,initialSeed,limit,"best cost",best);
