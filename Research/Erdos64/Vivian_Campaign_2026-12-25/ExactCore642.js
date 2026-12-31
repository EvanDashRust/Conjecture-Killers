// Pass 642 exact-core checks; authored independently, no repository scripts.
const assert=(x,m)=>{if(!x)throw Error(m)};
const bit=(n,v)=>1<<v;
let total=0,exact=0,noDyadic=0,recursive=0,cycleCheck=0;
function analyze(adj){
 const n=adj.length, t=n-1;let len=-1,used=Array.from({length:n},()=>0),lowmax=-1,non=false;
 const deg=adj.map(x=>x.toString(2).replace(/0/g,"").length);
 function dfs(v,mask,depth,low,seq){
   if(non)return;
   if(v===t){if(len>=0&&len!==depth){non=true;return;}len=depth;lowmax=Math.max(lowmax,low);
     for(let i=1;i<seq.length;i++){let a=seq[i-1],b=seq[i];used[a]|=bit(n,b);used[b]|=bit(n,a);}return;
   }
   for(let w=0;w<n;w++)if((adj[v]&bit(n,w))&&!(mask&bit(n,w)))dfs(w,mask|bit(n,w),depth+1,low+(w!==t&&deg[w]===2?1:0),seq.concat(w));
 }
 dfs(0,1,0,0,[0]);if(non||len<0||adj.some((x,i)=>x!==used[i]||!x))return;exact++;
 function conn(mask,start){let reach=bit(n,start),old=0;while(old!==reach){old=reach;for(let v=0;v<n;v++)if(reach&bit(n,v))reach|=adj[v]&mask;}return reach;}
 function decomp(mask,s,t){
   let verts=[];for(let v=0;v<n;v++)if(mask&bit(n,v))verts.push(v);
   if(verts.length===2){assert(adj[s]&bit(n,t),"leaf");return 1;}
   for(let v of verts)if(v!==s&&v!==t){
     const a=conn(mask^bit(n,v),s);if(!(a&bit(n,t))){const b=(mask^a);assert((a|b)===mask,"split");return decomp(a|bit(n,v),s,v)+decomp(b,v,t);}
   }
   let R=mask^bit(n,s)^bit(n,t),ds=[];
   assert(!(adj[s]&bit(n,t)),"nontrivial exact parallel has direct edge");
   while(R){let v=0;while(!(R&bit(n,v)))v++;let C=conn(R,v);R^=C;ds.push(decomp(C|bit(n,s)|bit(n,t),s,t));}
   assert(ds.length>=2&&ds.every(x=>x===ds[0]),"parallel decomposition");return ds[0];
 }
 assert(decomp((1<<n)-1,0,t)===len,"length decomposition");recursive++;
 let cyc=false;for(let a=0;a<n;a++){function walk(v,mask,d){if((adj[v]&bit(n,a))&&d>=4&&Number.isInteger(Math.log2(d)))cyc=true;for(let w=a+1;w<n;w++)if((adj[v]&bit(n,w))&&!(mask&bit(n,w)))walk(w,mask|bit(n,w),d+1);}walk(a,bit(n,a),1);}
 cycleCheck++;
 let z=deg.slice(1,-1).filter(x=>x===2).length;
 assert(n-2<=3*z,"general low degree bound");
 if(!cyc){noDyadic++;assert(n-2<=2*z,"dyadic low degree bound");assert(len-1<=lowmax*(1+Math.log2(n))+1e-9,"dyadic path degree bound");}
 assert(len-1<=lowmax*(1+2*Math.log2(n))+1e-9,"path degree bound");
}
for(let n=2;n<=6;n++){
 let pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 for(let mask=0;mask<2**pairs.length;mask++){let adj=Array(n).fill(0);for(let k=0;k<pairs.length;k++)if(mask&(1<<k)){let[i,j]=pairs[k];adj[i]|=1<<j;adj[j]|=1<<i;}total++;analyze(adj);}
}
console.log(JSON.stringify({total,exact,noDyadic,recursive,cycleCheck}));
