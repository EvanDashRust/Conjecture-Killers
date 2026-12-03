// Visit small-cost transposition neighborhoods of the unique bad hole.
'use strict'
const fs=require('fs'),path=require('path')
const file=process.argv[2], base=JSON.parse(fs.readFileSync(file,'utf8'))
const m=base.m,n=2*m+1, start=base.blue
const red=Array.from({length:n},(_,i)=>i)
function match(order,i) {
  const a=new Int16Array(n)
  for(let j=1;j<n;j+=2) {
    const u=order[(i+j)%n],v=order[(i+j+1)%n]
    a[u]=v;a[v]=u
  }
  return a
}
const redM=red.map(i=>match(red,i))
const blueM=new Int16Array(n),mark=new Int16Array(n)
function hit(order,h,hi) {
  for(let j=1;j<n;j+=2) {
    const u=order[(hi+j)%n],v=order[(hi+j+1)%n]
    blueM[u]=v;blueM[v]=u
  }
  mark.fill(0);mark[h]=1
  for(let i=0;i<n;i++) if(!mark[i]) {
    let v=i,k=0
    do {
      const u=redM[h][v]
      mark[v]=mark[u]=1;v=blueM[u];k++
    } while(i!==v)
    if(!(k&(k-1))) return true
  }
  return false
}
function inspect(order,priority,cap) {
  for(let i=0;i<n;i++) {
    const gap=Math.abs(order[i]-order[(i+1)%n])
    if(gap===1 || gap===n-1) return null
  }
  const holes=[]
  const seq=[...priority,...red.filter(x=>!priority.includes(x))]
  for(const h of seq) if(hit(order,h,order.indexOf(h))) {
    holes.push(h)
    if(holes.length>cap) return null
  }
  return holes
}
let depth=0,seen=new Set([start.join(',')])
let layer=[{order:start,holes:inspect(start,[],n)}],tested=0
const maxstates=Number(process.argv[3]||2500)
while(layer.length && tested<maxstates) {
  const next=[]
  for(const {order,holes} of layer) {
    tested++
    const swaps=[]
    for(let i=0;i<n;i++) for(let j=i+2;j<n;j+=2) swaps.push([i,j])
    for(const [i,j] of swaps) {
      const b=order.slice()
      ;[b[i],b[j]]=[b[j],b[i]]
      const bad=inspect(b,holes,1)
      if(!bad) continue
      const key=b.join(',')
      if(seen.has(key)) continue
      seen.add(key)
      if(!bad.length) {
        fs.writeFileSync(path.join(__dirname,'matched_hole_obstruction_'+m+'.json'),
          JSON.stringify({m,blue:b,start:path.basename(file),depth:depth+1,tested})+'\n')
        console.log('candidate',m,'depth',depth+1,'states',tested);process.exit(0)
      }
      next.push({order:b,holes:bad})
    }
    if(tested>=maxstates) break
  }
  console.log('level',depth,'tested',tested,'new',next.length)
  layer=next;depth++
}
