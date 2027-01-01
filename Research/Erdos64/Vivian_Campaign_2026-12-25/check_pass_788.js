const dpRows=(()=>{// Exact bounded six-jump interval generator. No whole graph-order census.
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
           let gout=3*u-tin;if(i===1||i===2){if(u!==tin)continue}
           if(i===3){
             const m3in=picked.filter(([A,B])=>A.length===2).length;
             const excess=tin-u, minmergers=Math.max(Math.ceil(excess/2),excess-1);
             if(excess<0||minmergers>u||m3in+minmergers>4)continue;
           }
           if(i===4){
             let m4inside=0;for(let z=0;z<nz;z++)if(zd[z]===2)m4inside++;
             let m4=m4inside+tin-u;
             if(tin>2*u||m4<3||m4>6)continue;
           }
           if(i===6&&(gout!==0||u!==0))continue;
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
return rows;
})();
const result=(()=>{const assert=(v,m)=>{if(!v)throw Error(m)};
function decode(s){let n=s.charCodeAt(0)-63,b=[];for(let c of s.slice(1)){let x=c.charCodeAt(0)-63;for(let k=5;k>=0;k--)b.push((x>>k)&1)}
 let adj=Array.from({length:n},()=>new Set()),i=0;for(let v=1;v<n;v++)for(let u=0;u<v;u++)if(b[i++]){adj[u].add(v);adj[v].add(u)}return adj}
let poles=[["triangle",[new Set([1,2]),new Set([0,2]),new Set([0,1])]],["SevenA",decode("FANTO")],["SevenB",decode("FCS~?")],["Fifteen",decode("N???GgIcAOEAIA"+String.fromCharCode(96)+"OGS?")]];
function path(A,u,v,d){
 let seen=new Set([u]),P=[u];
 function dfs(z,k){if(k===d)return z===v?P.slice():null;if(z===v)return null;for(let w of A[z])if(!seen.has(w)){seen.add(w);P.push(w);let p=dfs(w,k+1);if(p)return p;P.pop();seen.delete(w)}return null}
 return dfs(u,0)
}
let out=[];
for(let [name,A] of poles){let tested=0,blocked=0,survive=0,examples=[];
 let ports=A.map((x,i)=>x.size===2?i:-1).filter(i=>i>=0);
 for(let u=0;u<A.length;u++)if(A[u].size===3)for(let v of [...A[u]])if(u<v&&A[v].size===3)for(let w of ports){
   A[u].delete(v);A[v].delete(u);
   // The pre-repair W triple must be independent.
   if(A[u].has(w)||A[v].has(w)){A[u].add(v);A[v].add(u);continue}
   tested++;
   let wit=null;for(let x of [u,v])for(let D of [4,8,16])if(!wit){let p=path(A,x,w,D-1);if(p)wit={u,v,w,x,D,p}}
   if(wit){blocked++;examples.push(wit);console.log('witness',name,JSON.stringify(wit))}else{survive++;examples.push({u,v,w,survive:true})}
   A[u].add(v);A[v].add(u)
 }
 out.push({name,tested,blocked,survive,examples});console.log(name,tested,blocked,survive)
}
return out;})();
const min=Math.min(...dpRows.filter(r=>r.dz===3&&r.valid&&r.impossible<r.valid).map(r=>r.minOrder));
let emax=0,amin=Infinity;
for(let e=0;e<=5;e++)for(let m=3;m<=6;m++){let n=64-6*e-2*m;if(n>=min){emax=Math.max(emax,e);amin=Math.min(amin,14-2*e-m)}}
if(min!==42||emax!==2||amin!==5||result.some(r=>r.survive))throw Error("final boundary result");
console.log("Singleton relaxed order floor:",min,"maximum layer-three excess:",emax,"minimum outside layer-five sinks:",amin);
