// Two odd rails of length 17. Enumerate root matchings after deleting
// the same contact from both rails. The first possible powers-free
// orbit partition on eight contact pairs is 3+5.
'use strict'
const fs = require('fs')
const path = require('path')
const m=8, n=2*m+1
const range = k => Array.from({length:k}, (_,i)=>i)
const inverse = a => { const b=[]; a.forEach((x,i)=>b[x]=i); return b }
function permutations(a, visit, j=0) {
  if(j===a.length) { visit(a); return }
  for(let i=j;i<a.length;i++) {
    ;[a[i],a[j]]=[a[j],a[i]]
    permutations(a,visit,j+1)
    ;[a[i],a[j]]=[a[j],a[i]]
  }
}
function type35(p) {
  let a=p[0],k=1
  while(a!==0) { a=p[a]; k++ }
  if(k!==3 && k!==5) return false
  let seen=1
  for(a=p[0];a!==0;a=p[a]) seen|=1<<a
  let b=0
  while(seen>>b&1) b++
  let l=1
  for(a=p[b];a!==b;a=p[a]) l++
  return l+k===8
}
function near(order,hole) {
  const z=order.indexOf(hole), out=new Int8Array(n).fill(-1)
  for(let i=1;i<n;i+=2) {
    const a=order[(z+i)%n],b=order[(z+i+1)%n]
    out[a]=b;out[b]=a
  }
  return out
}
function components(a,b,hole) {
  let seen=1<<hole
  const lengths=[]
  for(let i=0;i<n;i++) if(!(seen>>i&1)) {
    let cur=i,k=0
    do {
      seen|=(1<<cur)|(1<<a[cur])
      cur=b[a[cur]]; k+=2
    } while(cur!==i)
    lengths.push(2*k)  // each label also uses its physical spoke
  }
  return lengths.sort((x,y)=>x-y)
}
const red=range(n), redNear=red.map(z=>near(red,z))
const inverseTypes=[]
permutations(range(m),a=>{if(type35(a)) inverseTypes.push(inverse(a))})
const cnt={E:0,anchored:0,even:0,squareFreeEven:0,all:0}
let first, firstAny
permutations(range(m+1), E=>{
  if(E.some((v,i)=>(v-i)%2!==0)) return
  cnt.E++
  const pos=inverse(E)
  const transitions=range(m+1).map(e=>range(m).map(i=>{
    const child=E[i+Number(i>=pos[e])]
    return child-Number(child>e)
  }))
  const O=new Int8Array(m), T=new Int8Array(m)
  for(const inv of inverseTypes) {
    cnt.anchored++
    for(let i=0;i<m;i++) O[i]=inv[transitions[0][i]]
    let good=true
    for(let e=1;e<=m && good;e++) {
      for(let i=0;i<m;i++) T[O[i]]=transitions[e][i]
      good=type35(T)
    }
    if(!good) continue
    cnt.even++
    const blue=red.map((_,i)=>i%2?2*O[i>>1]+1:2*E[i>>1])
    const square=blue.some((a,i)=>{
      const d=Math.abs(a-blue[(i+1)%n]);return d===1 || d===n-1
    })
    if(!square) cnt.squareFreeEven++
    const odd=red.filter(z=>z%2).map(z=>components(redNear[z],near(blue,z),z))
    if(odd.some(L=>L.length!==2 || L[0]!==12 || L[1]!==20)) continue
    cnt.all++
    if(!firstAny) firstAny={blue,square}
    if(!square && !first) first={blue,square}
  }
})
const data={cnt,first,firstAny,rootTypes:inverseTypes.length}
fs.writeFileSync(path.join(__dirname,'matched_hole_search.json'),JSON.stringify(data)+'\n')
console.log(data)
