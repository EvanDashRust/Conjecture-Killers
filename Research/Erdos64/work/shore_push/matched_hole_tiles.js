// Repeated even blocks test whether all the matched-hole choices can fail.
'use strict'
const fs=require('fs'),path=require('path')
const l=Number(process.argv[2]||8), limit=Number(process.argv[3]||100000)
const seed0=Number(process.argv[4]||77271)
let seed=seed0
function rng(k){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(k*(seed/4294967296))}
const range=n=>Array.from({length:n},(_,i)=>i)
const L=2*l
function near(order,i) {
  const n=order.length,a=new Int16Array(n).fill(-1)
  for(let j=1;j<n;j+=2) {
    const u=order[(i+j)%n],v=order[(i+j+1)%n];a[u]=v;a[v]=u
  }
  return a
}
const cache=new Map()
function check(block,k) {
  const blue=[0]
  for(let j=0;j<k;j++) for(const x of block) blue.push(j*L+x+1)
  const n=blue.length
  if(!cache.has(n)) {const red=range(n);cache.set(n,red.map(i=>near(red,i)))}
  const rm=cache.get(n),seen=new Int8Array(n)
  for(let i=0;i<n;i++) {
    const h=blue[i],a=rm[h],b=near(blue,i)
    seen.fill(0);seen[h]=1
    for(let v=0;v<n;v++) if(!seen[v]) {
      let cur=v,s=0
      do {seen[cur]=seen[a[cur]]=1;cur=b[a[cur]];s++}while(cur!==v)
      if((s&(s-1))===0) return false
    }
  }
  return true
}
function closedOK(b) {
  const mate=new Int16Array(L), used=new Int8Array(L)
  for(let i=0;i<L;i+=2) {mate[b[i]]=b[i+1];mate[b[i+1]]=b[i]}
  for(let i=0;i<L;i++) if(!used[i]) {
    let v=i,size=0
    do {used[v]=used[v^1]=1;v=mate[v^1];size++}while(v!==i)
    if((size&(size-1))===0) return false
  }
  return true
}
function reflects(b){
  const mate=new Int16Array(L).fill(-1)
  for(let i=1;i<L-1;i+=2) {mate[b[i]]=b[i+1];mate[b[i+1]]=b[i]}
  let v=0
  for(let steps=0;steps<=L;steps++){
    if(mate[v]===-1) return v===b[0]
    v=mate[v]
    if(v===0||v===L-1) return false
    v=v%2?v+1:v-1
  }
  throw Error('open route did not end')
}
const stats={total:0,disjoint:0,closed:0,reflects:0,two:0,four:0,eight:0}
for(let t=0;t<limit;t++) {
  const b=range(L)
  for(let j=L-1;j>=2;j--){
    const i=2*rng(1+(j>>1))+j%2;[b[i],b[j]]=[b[j],b[i]]
  }
  stats.total++
  if(b[0]===0||b[L-1]===L-1||b.slice(1).some((v,i)=>Math.abs(v-b[i])===1)) continue
  stats.disjoint++
  if(!closedOK(b)) continue
  stats.closed++
  if(!reflects(b))continue
  stats.reflects++
  if(!check(b,2))continue
  stats.two++
  if(!check(b,4))continue
  stats.four++
  if(!check(b,8))continue
  stats.eight++
  fs.writeFileSync(path.join(__dirname,'matched_hole_tile_'+l+'.json'),
    JSON.stringify({block:b,seed:seed0,stats})+'\n')
  break
}
console.log(stats)
