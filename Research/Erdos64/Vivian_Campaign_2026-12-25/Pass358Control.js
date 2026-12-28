/* Run: node Pass358Control.js Pass357Control.json */
function control358(receipt){
const assert=(x,m)=>{if(!x)throw Error(m)};
const pow=x=>x>=4&&(x&(x-1))===0;
const intervalPow=(a,b)=>{let p=4;while(p<a)p*=2;return p<=b};
let topology={};
for(let q=2;q<=7;q++){
  let n=2*q,newEdges=Array.from({length:q},(_,i)=>[2*i+1,2*((i+1)%q)]),row={connectedAlternating:0,allLocal:0,nonlocal:0,allUsedNonlocal:0,properSubsetNonlocal:0};
  for(let mask=1;mask<1<<q;mask++){
    let ends=[],mate=Array(n).fill(-1),used=0;
    for(let i=0;i<q;i++)if(mask>>i&1){let [a,b]=newEdges[i];ends.push(a,b);mate[a]=b;mate[b]=a;used++}
    let old=Array(n).fill(-1);
    function recurse(){
      let a=ends.find(v=>old[v]<0);
      if(a===undefined){
        let start=ends[0],mark=new Set(),u=start;
        do{mark.add(u);u=old[u];mark.add(u);u=mate[u]}while(u!==start);
        if(mark.size!==ends.length)return;
        row.connectedAlternating++;
        let allLocal=ends.every(v=>(v>>1)===(old[v]>>1));
        if(allLocal){row.allLocal++;assert(used===q,"local proper subset")}
        else{row.nonlocal++;if(used===q)row.allUsedNonlocal++;else row.properSubsetNonlocal++}
        let portDeg=Array(q).fill(0),oldLen=0;
        for(let v of ends){portDeg[v>>1]++;if(v<old[v])oldLen+=1+((v+old[v]+q)%11)}
        assert(portDeg.every(x=>x<=2),"restoration degree");
        const D=oldLen+used,restored=oldLen+2*used;assert(restored===D+used,"restoration length");
        return;
      }
      for(let b of ends)if(b!==a&&old[b]<0){old[a]=b;old[b]=a;recurse();old[a]=old[b]=-1}
    }
    recurse();
  }
  topology[q]=row;
}
const arithmetic={instances:0,fullPowerCandidates:0,allLocalNarrow:0};
for(let r=3;r<=6;r++){
 let m=Array(r).fill(1);
 function visit(i){
   if(i<r){for(let k=1;k<=7;k++){m[i]=k;visit(i+1)}return}
   let M=m.reduce((a,b)=>a+b,0),min=Math.min(...m),w=Array(r).fill(0);
   function widths(j,left){
     if(j===r){
       let W=w.reduce((a,b)=>a+b,0),max=M+W;arithmetic.instances++;
       if(!intervalPow(M,max))return;arithmetic.fullPowerCandidates++;
       let all=m.every((x,i)=>intervalPow(M-x,max-x-w[i]));if(all)arithmetic.allLocalNarrow++;
       assert(!all,"narrow local menu counterexample");return;
     }
     for(let k=0;k<=left;k++){w[j]=k;widths(j+1,left-k)}
   }
   widths(0,min-1)
 }
 visit(0)
}
function lengths(n,E,a,b,skip=-1){let adj=Array.from({length:n},()=>[]);for(let [u,v]of E){adj[u].push(v);adj[v].push(u)}let ls=new Set();function dfs(u,seen,k){if(u===b){ls.add(k);return}for(let v of adj[u])if(v!==skip&&!(seen>>v&1))dfs(v,seen|1<<v,k+1)}dfs(a,1<<a,0);return [...ls].sort((a,b)=>a-b)}
let triangles={tested:0,constrainedProfiles:0,constrainedSockets:0,arithmeticChecks:0,profiles:[]},degreeCaps={3:{records:0,forced:0},4:{records:0,forced:0}};
for(let r of [...receipt.remainingTwo,...receipt.threeDeficientConstraints]){
 let deg=Array(r.n).fill(0);for(const [u,v]of r.E){deg[u]++;deg[v]++}
 function cap(c){return deg.every(d=>d<=c)&&r.T.every((t,i)=>{let z=r.Z>>i&1,d=r.D>>i&1;return deg[t]+(z?1:d?2:3)<=c&&(!z||d||c>=4)})}
 for(let c of [3,4])if(cap(c)){degreeCaps[c].records++;if(r.force?.length)degreeCaps[c].forced++}
 if(r.L<3||r.D!==7)continue;
 triangles.tested++;
 let force=[];
 for(let k=0;k<3;k++){
   const [i,j]=[0,1,2].filter(x=>x!==k),a0=3-(r.Z>>i&1)-(r.Z>>j&1);
   const P=lengths(r.n,r.E,r.T[i],r.T[j],r.Z>>k&1?-1:r.T[k]);
   const A=P.filter(y=>P.includes(y-2)||P.includes(y-3));
   if(A.length&&A.at(-1)-A[0]<=2*r.L+a0-2&&A.at(-1)>2*A[0]-a0-3){
      force.push({socket:k,offsets:A,excess:a0});
      for(let l=2*r.L-3;l<=4096;l++){assert(A.some(y=>intervalPow(l+y,2*l+a0+y)),"triangle arithmetic");triangles.arithmeticChecks++;}
   }
 }
 if(force.length){triangles.constrainedProfiles++;triangles.constrainedSockets+=force.length}
 triangles.profiles.push({L:r.L,n:r.n,E:r.E,T:r.T,Z:r.Z,D:r.D,force});
}
return {topology,arithmetic,triangles,degreeCaps}
}
const fs=require("node:fs");console.log(JSON.stringify(control358(JSON.parse(fs.readFileSync(process.argv[2]||"Pass357Control.json","utf8"))),null,2));
