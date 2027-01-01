// Exact bounded six-jump interval generator. No whole graph-order census.
// Group sizes sorted under the permitted permutations of U and W branches.
const assert=(v,m)=>{if(!v)throw Error(m)};
const rows=[];
for(let nu of [2,3])for(let dx=0;dx<=nu;dx++)for(let dz=0;dz<=3;dz++){
 let X=[],Z=[];for(let u=0;u<nu;u++)for(let k=0;k<1+(u<dx?1:0);k++)X.push(u);
 for(let w=0;w<3;w++)for(let k=0;k<1+(w<dz?1:0);k++)Z.push(w);
 const nx=X.length,nz=Z.length,a=0,us=1,xs=us+nu,zs=xs+nx,ws=zs+nz,v=ws+3,ys=v+1;
 const adj=Array(32).fill(0),xd=Array(nx).fill(0),zd=Array(nz).fill(0),types=Array.from({length:nx},()=>[]),picked=[];
 const add=(p,q)=>{adj[p]|=1<<q;adj[q]|=1<<p};
 const del=(p,q)=>{adj[p]&=~(1<<q);adj[q]&=~(1<<p)};
 for(let i=0;i<nu;i++)add(a,us+i);
 for(let i=0;i<nx;i++)add(us+X[i],xs+i);
 for(let i=0;i<nz;i++)add(zs+i,ws+Z[i]);
 for(let i=0;i<3;i++)add(ws+i,v);
 for(let x=0;x<nx;x++)for(let z=0;z<nz;z++){
   types[x].push([[x],[z]]);
   for(let j=z+1;j<nz;j++)if(Z[j]!==Z[z])types[x].push([[x],[z,j]]);
   for(let i=x+1;i<nx;i++)if(X[i]!==X[x])types[x].push([[x,i],[z]]);
 }
 let tested=0,added=0,valid=0,dead=0,profiles={},examples={},minOrder=Infinity,maxMin=0,impossible=0,orderHist={},minWitness=null;
 function path(u,v,l,seen){
   if(!l)return u===v;
   if(u===v)return false;
   if(l===1)return !!(adj[u]&(1<<v));
   let nb=adj[u]&~seen&~(1<<v);
   while(nb){let bit=nb&-nb;nb^=bit;let w=31-Math.clz32(bit);if(path(w,v,l-1,seen|bit))return true;}
   return false;
 }
 function checkAdd(A,B){
   if(A.some(i=>xd[i]===2)||B.some(i=>zd[i]===2))return false;
   tested++;
   let ends=A.map(i=>xs+i).concat(B.map(i=>zs+i));
   for(let i=0;i<ends.length;i++)for(let j=i+1;j<ends.length;j++){
     let u=ends[i],w=ends[j];
     if(path(u,w,2,1<<u)||path(u,w,6,1<<u)||(ys+picked.length>=15&&path(u,w,14,1<<u)))return false;
   }
   return true;
 }
 function rec(i,start){
   if(i===nx){
     if(zd.some(x=>x===0)){dead++;return}
     valid++;
     const split=picked.filter(([A,B])=>B.length===2).length,merge=picked.filter(([A,B])=>A.length===2).length;
     
     const wIn=Array(3).fill(0);for(let j=0;j<nz;j++)wIn[Z[j]]++;
     const key=[split,merge,wIn.filter(c=>c===1).length,picked.length].join(",");
     profiles[key]=(profiles[key]||0)+1;
     if(!examples[key])examples[key]=picked.map(([A,B])=>[A.slice(),B.slice()]);

     // Each geodesic-interval vertex has all inward incidences inside.
     const layer=[[a],Array.from({length:nu},(_,i)=>us+i),Array.from({length:nx},(_,i)=>xs+i),Array.from({length:picked.length},(_,i)=>ys+i),Array.from({length:nz},(_,i)=>zs+i),[ws,ws+1,ws+2],[v]];
     const deg=u=>{let b=adj[u],d=0;while(b){b&=b-1;d++}return d};
     const fs=[],ms=[],sizes=layer.map(L=>L.length);
     for(let i=0;i<6;i++){
       let F=layer[i].filter(u=>deg(u)===2);
       // root has 2 or3 outward neighbors; every other interval vertex has degree 2 or3.
       assert(layer[i].every(u=>deg(u)===2||deg(u)===3),"interval degree");
       fs.push(F.length);
       let conflict=Array(F.length).fill(0);
       for(let j=0;j<F.length;j++)for(let k=j+1;k<F.length;k++){
         let u=F[j],w=F[k];
         if(path(u,w,2,1<<u)||path(u,w,6,1<<u)||path(u,w,14,1<<u)){
           conflict[j]|=1<<k;conflict[k]|=1<<j
         }
       }
       let dp=Array(1<<F.length).fill(Infinity);dp[0]=0;
       for(let mask=1;mask<dp.length;mask++){
         let bit=mask&-mask,j=31-Math.clz32(bit),rest=mask^bit;
         let best=1+dp[rest];
         for(let k=j+1;k<F.length;k++)if((rest>>k&1)&&!(conflict[j]>>k&1)){
           best=Math.min(best,1+dp[rest^(1<<k)]);
           for(let l=k+1;l<F.length;l++)if((rest>>l&1)&&!((conflict[j]|conflict[k])>>l&1)){
             best=Math.min(best,1+dp[rest^(1<<k)^(1<<l)]);
           }
         }
         dp[mask]=best;
       }
       ms.push(dp.at(-1));
     }
     let dp=new Map([[0,{cost:0,out:[]}]]);
     for(let i=1;i<=6;i++){
       let next=new Map();
       for(let [gin,st] of dp){
         let tin=gin+fs[i-1],min=Math.max(ms[i-1],Math.ceil(tin/3)),max=Math.min(tin,3*2**(i-1)-sizes[i]);
         for(let u=min;u<=max;u++){
           let gout=3*u-tin;if(i===6&&gout!==0)continue;
           let cost=st.cost+u;
           if(!next.has(gout)||cost<next.get(gout).cost)next.set(gout,{cost,out:[...st.out,u]});
         }
       }
       dp=next;
     }
     let st=dp.get(0);
     if(!st){impossible++;return}
     let n=sizes.reduce((a,b)=>a+b,0)+st.cost;
     if(n<minOrder){minOrder=n;minWitness={sizes,fs,ms,out:st.out,picked:picked.map(([A,B])=>[A.slice(),B.slice()])}}
     maxMin=Math.max(maxMin,n);orderHist[n]=(orderHist[n]||0)+1;

     return;
   }
   if(xd[i]>0)rec(i+1,0);
   if(xd[i]>=2)return;
   for(let j=start;j<types[i].length;j++){
     let [A,B]=types[i][j];if(!checkAdd(A,B))continue;
     let y=ys+picked.length;assert(y<32,"node mask");
     for(let x of A){xd[x]++;add(xs+x,y)}
     for(let z of B){zd[z]++;add(zs+z,y)}
     picked.push([A,B]);added++;
     rec(i,j+1);
     picked.pop();for(let x of A){xd[x]--;del(xs+x,y)}
     for(let z of B){zd[z]--;del(zs+z,y)}
   }
 }
 rec(0,0);
 rows.push({nu,dx,dz,tested,added,valid,dead,profiles,examples,minOrder,maxMin,impossible,orderHist,minWitness});
 console.log("row",nu,dx,dz,"tested",tested,"added",added,"valid",valid,"profiles",Object.keys(profiles).length,"order lower",minOrder,"max",maxMin,"infeasible",impossible);
}
console.log("sum",rows.reduce((s,r)=>s+r.tested,0),rows.reduce((s,r)=>s+r.valid,0));

// Independently verify the C12 collar arithmetic (all private first-layer sites).
function smallCycle(adj,D){
 for(let s=0;s<adj.length;s++){let seen=new Set([s]);
   function dfs(u,l){if(l===D-1)return adj[u].has(s);for(let w of adj[u])if(w>s&&!seen.has(w)){seen.add(w);if(dfs(w,l+1))return true;seen.delete(w)}return false}
   if(dfs(s,0))return true;
 }return false
}
function collar(shared,starts){
 let label=Array.from({length:12},(_,i)=>12+i);
 for(let [i,j] of shared)label[j]=label[i];
 let A=Array.from({length:24},()=>new Set());
 const add=(u,v)=>{A[u].add(v);A[v].add(u)};
 for(let i=0;i<12;i++){add(i,(i+1)%12);add(i,label[i])}
 for(let i of starts)add(12+i,12+(i+3)%12);
 return A
}
let rp=[[9,1],[10,2],[11,3]],tp=[[3,7],[4,8],[5,9]],pairs=[...rp,...tp],sharedChecked=0,sharedMax=0;
for(let mask=0;mask<64;mask++){
 let S=pairs.filter((_,i)=>mask>>i&1);
 if(new Set(S.flat()).size!==2*S.length)continue;
 let A=collar(S,[]);if(smallCycle(A,4)||smallCycle(A,8)||smallCycle(A,16))continue;
 sharedChecked++;sharedMax=Math.max(sharedMax,S.length);
}
assert(sharedMax===2,"C12 shared maximum");
let collarChecked=0,privateMax=0,maxCount=0;
for(let mask=0;mask<4096;mask++){
 let starts=Array.from({length:12},(_,i)=>i).filter(i=>mask>>i&1);
 if(starts.some(i=>mask>>((i+1)%12)&1))continue;
 let A=collar([],starts);if(smallCycle(A,4)||smallCycle(A,8)||smallCycle(A,16))continue;
 collarChecked++;
 if(starts.length>privateMax){privateMax=starts.length;maxCount=0}
 if(starts.length===privateMax)maxCount++;
}
assert(privateMax===4&&maxCount===24,"C12 internal collar maximum");
console.log("C12 admissible matching subsets:",sharedChecked,"maximum shared pairs:",sharedMax);
console.log("C12 all-private collar subsets:",collarChecked,"maximum edges:",privateMax,"max patterns:",maxCount);

return rows;
