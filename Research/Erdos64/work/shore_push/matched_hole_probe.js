// Fixed-seed attempt to refute the matched-hole criterion at larger scales.
'use strict'
const fs=require('fs'),path=require('path')
const m=Number(process.argv[2]||16),steps=Number(process.argv[3]||50000)
let seed=Number(process.argv[4]||34019)
const startSeed=seed
function random() {seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
const n=2*m+1,red=Array.from({length:n},(_,i)=>i)
function near(order,h,out) {
  out[h]=-1
  const k=order.indexOf(h)
  for(let j=1;j<n;j+=2) {
    const a=order[(k+j)%n],b=order[(k+j+1)%n]
    out[a]=b;out[b]=a
  }
  return out
}
const rm=red.map(h=>near(red,h,new Int16Array(n)))
const bm=new Int16Array(n), seen=new Int16Array(n)
function score(blue,full=false) {
  let cost=0
  const spectra=[]
  let squares=0
  for(let i=0;i<n;i++){
    const d=Math.abs(blue[i]-blue[(i+1)%n])
    if(d===1||d===n-1) squares++
  }
  cost+=squares*3
  for(let h=0;h<n;h++) {
    near(blue,h,bm);seen.fill(0);seen[h]=1
    const a=rm[h],lengths=[]
    let hits=0
    for(let i=0;i<n;i++) if(!seen[i]) {
      let cur=i,k=0
      do {seen[cur]=1;seen[a[cur]]=1;cur=bm[a[cur]];k++} while(cur!==i)
      if(!(k&(k-1))) hits++
      if(full) lengths.push(4*k)
    }
    cost+=hits===0?0:1+0.13*(hits-1)
    if(full) spectra.push(lengths)
  }
  return full?{cost,squares,spectra}:cost
}
function swap(a,i,j) {const x=a[i];a[i]=a[j];a[j]=x}
function randomOrder() {
  const a=[...red]
  for(let j=n-1;j>=2;j--)
    swap(a,j,2*Math.floor(random()*(1+(j>>1)))+j%2)
  return a
}
const previous=process.argv[5]
let blue=previous?JSON.parse(fs.readFileSync(previous,'utf8')).blue:randomOrder()
let cur=score(blue), best=cur, bestOrder=blue.slice()
let iter=0
for(;iter<steps && best>0;iter++) {
  const epoch=iter%1500
  if(!epoch && iter) {
    blue=random()<0.25?randomOrder():bestOrder.slice()
    cur=score(blue)
  }
  const i=Math.floor(random()*n), j=2*Math.floor(random()*(m+1-i%2))+i%2
  const mode=random()
  // A block reversal of odd length preserves the parity of every site.
  function change() {
    if(mode<0.8) swap(blue,i,j)
    else for(let l=Math.min(i,j),r=Math.max(i,j);l<r;l++,r--) swap(blue,l,r)
  }
  change()
  const v=score(blue)
  const temp=1.15*(1-epoch/1500)+0.06
  if(v<=cur || random()<Math.exp((cur-v)/temp)) cur=v
  else change()
  if(cur<best) {best=cur;bestOrder=blue.slice()}
}
const out={m,seed:startSeed,steps:iter,blue:bestOrder,...score(bestOrder,true)}
fs.writeFileSync(path.join(__dirname,'matched_hole_probe_'+m+'_'+startSeed+'.json'),JSON.stringify(out)+'\n')
if(best<1e-8) fs.writeFileSync(path.join(__dirname,'matched_hole_obstruction_'+m+'.json'),JSON.stringify(out)+'\n')
console.log('m',m,'seed',startSeed,'iterations',iter,'best',best, best<1e-8?'certified by subsequent reader':'')
