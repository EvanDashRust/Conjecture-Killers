"use strict"
const assert=require('node:assert/strict')
// Node.js 20+, standard library only. All local weights in twelfths.
const ordinary=[],starLeft=[],remaining=[]
const owner=c=>c==='V'||c==='D'
const free=c=>c==='A'||c==='D'
let tries=0
function bulk(l,h) {
 const w=[],xr=[0],R=[0],D=[0],m7=[0],direct=[0],leg1=[-100],leg2=[-100],leg3=[-100],acost=[],dcost=[]
 // Losses are in units of 1/12, rounded conservatively for endpoints.
 const d=Number(l==='D')+Number(h==='D')
 const m=50
 const B=18+15*d
 const add=(q1,q2)=>Math.floor((12-q1)*(12-q2)/12)
 // Two triple ends have disjoint high neighborhoods by square exclusion.
 // After conditioning on the owner status, supplier survival is independent.
 function dfs(i,used){
   if(i>=m)return
   for(let t=i===0?3:0;t<4;t++){
     let isEnd=t===3&&i!==0
     let v=isEnd?h:i===0?l:"AVX"[t]
     let has=owner(v)
     if(has&&((i>=2&&owner(w[i-2]))||(i>=6&&owner(w[i-6]))||(i>=14&&owner(w[i-14]))||(i>=30&&owner(w[i-30]))))continue
     w[i]=v
     let end=isEnd||i===0
     let x=xr[i+1]=xr[i]+Number(v==='X')
     let c=acost[i]=v==='X'?(end?3:6):0
     let b=dcost[i]=v==='V'?(end?6:12):c
     let z=direct[i],p=leg1[i],q=leg2[i],r=leg3[i],n=i+1
     let rc=R[i],dc=D[i],s=m7[i]
     if(i>=2){
       rc=Math.max(rc,R[i-2]+add(c,acost[i-2]))
       dc=Math.max(dc,D[i-2]+add(b,dcost[i-2]))
       if((has&&free(w[i-2]))||(owner(w[i-2])&&free(v))){
         p=Math.max(p,direct[i-2]);q=Math.max(q,leg1[i-2]);r=Math.max(r,leg2[i-2])
       }
     }
     if(i>=6&&v!=='X'&&w[i-6]!=='X'){
       s=Math.max(s,m7[i-6]+1)
       if(free(v)&&free(w[i-6])){
         z=Math.max(z,direct[i-6]+1)
         p=Math.max(p,leg1[i-6]+1)
         q=Math.max(q,leg2[i-6]+1)
         r=Math.max(r,leg3[i-6]+1)
       }
     }
     let G=Math.max(s-2,z,q+1,r+2)
     if(3*x+12*G>=B)continue
     direct[n]=z;leg1[n]=p;leg2[n]=q;leg3[n]=r;m7[n]=s;R[n]=rc;D[n]=dc
     // F(j)=5X+R-4j. R is the lower retained weight.
     // For every suffix length t the scaled loss from 4t-5X is at most
     // 4(t%3)+2(2-(t%3))=4+2(t%3) by three shifted tilings.
     // Need F(n)+4G >= -2+5d independent of r.
     if(isEnd){
       if(used+has<2)continue
       let E=5*x-4*n+4*G+2-5*d
       if(rc+E>=0)continue
       if(owner(l)&&owner(h)){
          let a=0,b=0,c=0
          for(let j=3;j<=n-2;j++){
            let y=Math.max(c,a+add(dcost[j],dcost[j-2]));a=b;b=c;c=y
          }
          dc=Math.max(dc,c+[3,6,12][d])
       }
       if(rc+dc+24+2*E>=0)continue
       if(l===h){
         let cmp=0
         for(let j=1;2*j<i;j++)if(w[j]!==w[i-j]){cmp=w[j]<w[i-j]?-1:1;break}
         if(cmp>0)continue
       }
       ordinary.push({word:w.slice(0,n).join(''),x,g:G,R:rc,D:dc,E})
       continue
     }
     // Need all prefix bounds in three possible suffix residue classes.
     let M=-100,N=-100,Q=-100
     for(let j=Math.max(0,n-2);j<=n;j++){
       const V=R[j]+5*xr[j]-4*j+4*G+2-5*d
       switch(j%3){
         case 0:M=Math.max(M,V-4);N=Math.max(N,V-6);Q=Math.max(Q,V-8);break
         case 1:M=Math.max(M,V-8);N=Math.max(N,V-4);Q=Math.max(Q,V-6);break
         case 2:M=Math.max(M,V-6);N=Math.max(N,V-8);Q=Math.max(Q,V-4);break
       }
     }
     if(M>=0&&N>=0&&Q>=0)continue
     tries++
     dfs(n,used+has)
   }
 }
 dfs(0,0)
}
for(let l of "DAVX")for(let h of "DAVX")if(l<=h)bulk(l,h)
console.log('prefix',tries,'survive',ordinary.length)

// Real-star intervals. A pair at separation >=5 uses the two distance-2
// contacts. For separation <=4 record all choices of supporting intervals.
function star(w,goal) {
  const n=w.length, W=[0]
  const t=Array.from(w,(x,i)=>x!='X'?12:i===0||i===n-1?9:6)
  const near=[]
  for(let i=0;i<n;i++){
    near[i]=[]
    for(let j=i+1;j<=i+4&&j<n;j++){
      const a=[]
      for(let r=Math.max(0,i-4);r<=i+4&&r<n;r++){
        if(!owner(w[r])||r>=j)continue
        const d=4-Math.abs(i-r)
        for(const u of [j+d,j-d]){
          if(u<=Math.max(i,r)||u>=n||!owner(w[u]))continue
          a.push(Math.min(r,i),Math.max(u,j))
        }
      }
      near[i][j]=a
    }
  }
  function value(l,r){
    const queue=[]
    let sum=0
    for(let i=l;i<=r;i++)
      if((i+2<=r&&owner(w[i+2]))||(i-2>=l&&owner(w[i-2]))){
         sum+=t[i];queue.push(i)
      }
    if(W[l]+sum<=W[r+1])return
    function scan(j,rest,weight,prev){
      if(W[l]+weight+rest<=W[r+1])return
      if(j===queue.length){W[r+1]=W[l]+weight;return}
      const i=queue[j]
      let allowed=true
      for(let k=prev.length-1;k>=0&&prev[k]>=i-4;k--){
        const a=near[prev[k]][i]
        let ok=false
        for(let z=0;z<a.length;z+=2)if(l<=a[z]&&a[z+1]<=r){ok=true;break}
        if(!ok){allowed=false;break}
      }
      if(allowed){
        prev.push(i)
        scan(j+1,rest-t[i],weight+t[i],prev)
        prev.pop()
      }
      scan(j+1,rest-t[i],weight,prev)
    }
    scan(0,sum,0,[])
  }
  for(let r=0;r<n;r++){
    W[r+1]=W[r]
    if(r>=2)W[r+1]=Math.max(W[r],W[r-2]+Math.floor(t[r-2]*t[r]/12))
    if(W[r+1]>=goal)return W[r+1]
    for(let l=0;l+2<=r;l++){
      value(l,r)
      if(W[r+1]>=goal)return W[r+1]
    }
  }
  return W[n]
}
for(const U of ordinary) {
 const best=Math.min(-U.E,-2*U.E-24-U.D)
 const r=star(U.word,best)
 if(r>=best)continue
 U.R=Math.max(U.R,r)
 starLeft.push(U)
}
console.log("star survivors",starLeft.length)

function allSupports(w){
  const n=w.length
  const bit=i=>1n<<BigInt(i)
  const adj=Array.from({length:n+1},()=>[]),R=[]
  function link(i,j){adj[i].push(j);adj[j].push(i)}
  for(let i=0;i<n;i++){
    if(i>0)link(i-1,i)
    if(owner(w[i]))link(i,n)
  }
  // All paths of 6 edges, followed by one additional contact at either end.
  for(let i=0;i<n;i++)if(free(w[i])){
    function walk(v,left,mask){
      if(!left){
        if(v>i&&v<n&&free(w[v]))R.push([mask,bit(v)|bit(i)])
        return
      }
      for(const u of adj[v])if(!(mask&bit(u)))walk(u,left-1,mask|bit(u))
    }
    walk(i,6,bit(i))
  }
  const S=new Set()
  function pack(i,V,A){
    for(let j=i;j<R.length;j++){
      const [m,y]=R[j]
      if(!(m&V)){
        S.add(A|y)
        pack(j+1,m|V,A|y)
      }
    }
  }
  pack(0,0n,0n)
  return S
}

function hasOrder(S,k){
  // RREF on the rows evaluating all monomials of degree < k.
  // Return true iff the row of the zero support is in the span.
  const ids=new Map([[0n,0]]),basis=new Map()
  for(const s of S){
    let row=0n
    function put(mask,left,d){
      if(!ids.has(mask))ids.set(mask,ids.size)
      row|=1n<<BigInt(ids.get(mask))
      if(d>1)while(left){
        const j=left&(-left)
        left-=j
        put(mask|j,left,d-1)
      }
    }
    put(0n,s,k)
    while(row>1n){
      const b=row.toString(2).length
      if(!basis.has(b)){basis.set(b,row);break}
      row^=basis.get(b)
    }
    if(row===1n)return true
  }
  return false
}


const count = {}
for (const U of starLeft) {
  const {word,g,E,R,D}=U
  // Goal is twice the scaled deficit, now in units of 1/24.
  const diff=-Math.max(2*(E+R),2*E+R+D+24)
  assert(diff>0)
  const goal=g+Math.ceil(diff/8)
  if(hasOrder(allSupports(word),goal)){
    count[goal]=(count[goal]||0)+1
    continue
  }
  remaining.push(word)
  console.log("Final short word",word,"X",U.x,"g",g,"R",R,"D",D,"E",E)
}
console.log("Additional eight-edge certificates by requested order",count)
assert(ordinary.length===15759 && starLeft.length===68)
assert.deepEqual(remaining,["DAAVD"])
console.log("PASS. DAAVD uses the separate 1,3,5 label.")
