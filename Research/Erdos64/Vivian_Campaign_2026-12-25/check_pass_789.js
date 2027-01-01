// Pass 789: bounded local singleton-terminal prefix completion.
// Exact geodesic interval generator, restricted to all three W doubled.
const rows=(()=>{// Exact bounded six-jump interval generator. No whole graph-order census.
// Group sizes sorted under the permitted permutations of U and W branches.
const assert=(v,m)=>{if(!v)throw Error(m)};
const rows=[];
for(let nu of [2,3])for(let dx=0;dx<=nu;dx++)for(let dz=3;dz<=3;dz++){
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
 let tested=0,added=0,valid=0,dead=0,profiles={},examples={},all=[];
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
     valid++;all.push(picked.map(([A,B])=>[A.slice(),B.slice()]));
     const split=picked.filter(([A,B])=>B.length===2).length,merge=picked.filter(([A,B])=>A.length===2).length;
     const singles=nz-Z.length; // unused placeholder
     const wIn=Array(3).fill(0);for(let j=0;j<nz;j++)wIn[Z[j]]++;
     const key=[split,merge,wIn.filter(c=>c===1).length,picked.length].join(",");
     profiles[key]=(profiles[key]||0)+1;
     if(!examples[key])examples[key]=picked.map(([A,B])=>[A.slice(),B.slice()]);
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
 rows.push({nu,dx,dz,tested,added,valid,dead,profiles,examples,all});
 console.log("row",nu,dx,dz,"tested",tested,"added",added,"valid",valid,"profiles",Object.keys(profiles).length);
}
console.log("sum",rows.reduce((s,r)=>s+r.tested,0),rows.reduce((s,r)=>s+r.valid,0));
return rows;
})();
// Independent singleton completion prefix: enumerate multiple-parent stars only.
// Fill all other X stubs by distinct private Y leaves, then enumerate short Z merges.
function audit(row,picked){
 let A=[],L=[],P=Array.from({length:7},()=>[]);
 const node=d=>{let u=A.length;A.push(new Set());L.push(d);P[d].push(u);return u};
 const add=(u,v)=>{A[u].add(v);A[v].add(u)},pop=()=>{let v=A.length-1;for(const u of A[v])A[u].delete(v);P[L[v]].pop();A.pop();L.pop()};
 let o=node(0),U=Array.from({length:3},()=>node(1)),X=Array.from({length:6},()=>node(2)),Y=picked.map(()=>node(3)),Z=Array.from({length:6},()=>node(4)),W=Array.from({length:3},()=>node(5)),v=node(6);
 U.forEach(u=>add(o,u));X.forEach((x,i)=>add(U[i>>1],x));
 let xmap=[];for(let i=0;i<row.nu;i++)for(let j=0;j<1+(i<row.dx?1:0);j++)xmap.push(X[2*i+j]);
 picked.forEach(([B,C],i)=>{B.forEach(x=>add(xmap[x],Y[i]));C.forEach(z=>add(Y[i],Z[z]))});
 Z.forEach((z,i)=>add(z,W[i>>1]));W.forEach(w=>add(w,v));
 const inward=v=>[...A[v]].filter(u=>L[u]===L[v]-1);
 const e=Y.reduce((s,y)=>s+inward(y).length-1,0),m=Z.filter(z=>inward(z).length===2).length;
 const group=x=>X.indexOf(x)>>1;
 let stat={yCases:0,yMergeProposals:0,yMergeAdded:0,zPairProposals:0,zPairAdded:0,maxM:m,threshold:0};
 
 function ptest(s,t,D){let seen=new Set([s]);function f(v,k){if(k===1)return A[v].has(t);for(let w of A[v])if(w!==t&&!seen.has(w)){seen.add(w);if(f(w,k-1))return true;seen.delete(w)}return false}return f(s,D)}
 function legal(B){if(B.some(x=>A[x].size>=3))return false;for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++)for(let D of [2,6,14])if(ptest(B[i],B[j],D))return false;return true}
 function star(B,layer){let z=node(layer);B.forEach(x=>add(x,z));}
 let yTypes=[];
 for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++)if(group(X[i])!==group(X[j])){
   yTypes.push([X[i],X[j]]);
   for(let k=j+1;k<X.length;k++)if(new Set([group(X[i]),group(X[j]),group(X[k])]).size===3)yTypes.push([X[i],X[j],X[k]])
 }
 function ySearch(start,excess){
   // End the multi-parent choice at this point; add one distinct leaf per remaining slot.
   stat.yCases++;
   let k=0;for(let x of X)while(A[x].size<3){star([x],3);k++}
   let ys=P[3].filter(y=>inward(y).length===1&&A[y].size<3),zTypes=[];
   for(let i=0;i<ys.length;i++)for(let j=i+1;j<ys.length;j++){
     let p=inward(ys[i])[0],q=inward(ys[j])[0];if(p!==q&&group(p)===group(q))zTypes.push([ys[i],ys[j]])
   }
   function zSearch(start,c){
     stat.maxM=Math.max(stat.maxM,c);if(c>=3){stat.threshold++;return}
     for(let j=start;j<zTypes.length;j++){let B=zTypes[j];stat.zPairProposals++;if(!legal(B))continue;
       stat.zPairAdded++;star(B,4);zSearch(j+1,c+1);pop();
     }
   }
   zSearch(0,m);
   while(k--)pop();
   for(let i=start;i<yTypes.length;i++){
     let B=yTypes[i];
     stat.yMergeProposals++;if(!legal(B))continue;
     star(B,3);stat.yMergeAdded++;ySearch(i+1,excess+B.length-1);pop()
   }
 }
 ySearch(0,e);
 return stat;
}

function solve(row,picked,limit=Infinity){
 const A=[],dep=[],layer=Array.from({length:7},()=>[]);
 const addv=d=>{let i=A.length;A.push([]);dep.push(d);layer[d].push(i);return i};
 const add=(a,b)=>{A[a].push(b);A[b].push(a)};
 const popv=()=>{let v=A.length-1;for(let u of A[v]){if(A[u].at(-1)!==v)throw Error("rollback");A[u].pop()}layer[dep[v]].pop();A.pop();dep.pop()};
 let root=addv(0),U=Array.from({length:3},()=>addv(1)),X=[],Z=[],YP=[],W=[];
 for(let u=0;u<3;u++)for(let j=0;j<2;j++)X.push(addv(2));
 for(let i=0;i<picked.length;i++)YP.push(addv(3));
 for(let i=0;i<6;i++)Z.push(addv(4));
 for(let i=0;i<3;i++)W.push(addv(5));
 let v=addv(6);
 for(let u of U)add(root,u);
 for(let i=0;i<6;i++)add(U[i>>1],X[i]);
 let xmap=[];for(let i=0;i<row.nu;i++)for(let j=0;j<1+(i<row.dx?1:0);j++)xmap.push(X[2*i+j]);
 let Yinside=new Set(YP),Zinside=new Set(Z);
 for(let i=0;i<picked.length;i++){for(let x of picked[i][0])add(xmap[x],YP[i]);for(let z of picked[i][1])add(YP[i],Z[z]);}
 for(let i=0;i<6;i++)add(Z[i],W[i>>1]);for(let w of W)add(w,v);
 // All six depth-2 sites fixed; the initial interval uses only selected ones.
 const parents=u=>A[u].filter(w=>dep[w]===dep[u]-1);
 const Ulabel=u=>Math.floor(X.indexOf(u)/2);
 const parentX=y=>{let p=parents(y);return p.length===1?p[0]:-1};
 let stats={calls:0,proposals:0,C4:0,C8:0,C16:0,add:[0,0,0,0,0,0,0],end:[0,0,0,0,0,0,0],final:0,cut:0},survive=null,aborted=false;
 let seen=new Uint8Array(80),dist=new Int16Array(80);
 function path(u,v,len){
   // Static distance pruning is optional; all interior vertices actual.
   let useDist=len>=14;
   if(useDist){dist.fill(127);dist[v]=0;let q=[v];for(let i=0;i<q.length;i++){let z=q[i];if(dist[z]===len)continue;for(let w of A[z])if(dist[w]===127){dist[w]=dist[z]+1;q.push(w)}}if(dist[u]>len)return false}
   seen[u]=1;
   function dfs(z,k){
     if(!k)return z===v;
     if(z===v)return false;
     if(useDist&&dist[z]>k)return false;
     if(k===1)return A[z].includes(v);
     for(let y of A[z])if(y!==v&&!seen[y]){seen[y]=1;if(dfs(y,k-1)){seen[y]=0;return true}seen[y]=0}
     return false;
   }
   let ret=dfs(u,len);seen[u]=0;return ret
 }
 function admissible(group){
   for(let i=0;i<group.length;i++)for(let j=i+1;j<group.length;j++){
     let a=group[i],b=group[j];
     if(path(a,b,2)){stats.C4++;return false}
     if(path(a,b,6)){stats.C8++;return false}
     if(path(a,b,14)){stats.C16++;return false}
   }return true
 }
 function finish(){
   stats.final++;
   if(!A.every(x=>x.length===3))throw Error("unfinished cubic");
   // Verify C32 in the fully completed graph only. No C64 fits the certified order.
   for(let i=0;i<A.length;i++){
     seen[i]=1;function cyc(u,k){if(k===31)return A[u].includes(i);for(let w of A[u])if(w>i&&!seen[w]){seen[w]=1;if(cyc(w,k+1)){seen[w]=0;return true}seen[w]=0}return false}
     let bad=cyc(i,0);seen[i]=0;if(bad)return;
   }
   survive={A:A.map(a=>a.slice()),dep:dep.slice()};
 }
 function fill(i,e,m,lastSrc=-1,lastKey=-1){
   if(aborted||survive)return;
   stats.calls++;
   let src=layer[i-1].filter(v=>A[v].length<3).sort((a,b)=>a-b);
   if(!src.length){
     stats.end[i]++;
     if(i===3)fill(4,e,m);
     else if(i===4){if(m>=3&&m<=6&&64-6*e-2*m>=42)fill(5,e,m);else stats.cut++}
     else if(i===5)finish();
     return;
   }
   let rem=src.reduce((s,u)=>s+3-A[u].length,0);
   if(i===4&&m+Math.floor(rem/2)<3){stats.cut++;return}
   if(i===5&&rem%3!==0){stats.cut++;return}
   const a=src[0],rest=src.slice(1),groups=[];
   if(i!==5)groups.push([a]);
   if(i!==5)for(let b of rest)groups.push([a,b]);
   if(i!==4)for(let j=0;j<rest.length;j++)for(let k=j+1;k<rest.length;k++)groups.push([a,rest[j],rest[k]]);
   for(let group of groups){
     let key=(group[1]??0)*128+(group[2]??0);
     if(a===lastSrc&&key<lastKey)continue;
     let en=e,mn=m;
     if(i===3&&group.length>1){
       en+=group.length-1;if(en>2)continue;
       if(new Set(group.map(Ulabel)).size!==group.length)continue;
     }
     if(i===4&&group.length===2){
       mn++;if(mn>6)continue;
       const x=parentX(group[0]),y=parentX(group[1]);
       if(x<0||y<0||x===y||Ulabel(x)!==Ulabel(y))continue;
     }
     if(i===5&&group.length!==3)continue;
     stats.proposals++;if(stats.proposals>limit){aborted=true;return}
     if(!admissible(group))continue;
     let w=addv(i);for(let u of group)add(u,w);
     stats.add[i]++;
     fill(i,en,mn,a,key);
     popv();if(aborted||survive)return;
   }
 }
 let e=YP.reduce((s,y)=>s+parents(y).length-1,0),m=Z.filter(z=>parents(z).length===2).length;
 if(e<=2)fill(3,e,m);else stats.cut++;
 return {stats,survive,aborted};
}

let num=0,ym=0,zp=0,za=0,totalCalls=0,totalProp=0,totalC4=0,totalC8=0,totalC16=0,maxM=0,hist={};
for(let row of rows){
 let s={seeds:row.all.length,yCases:0,yMergeProposals:0,yMergeAdded:0,zPairProposals:0,zPairAdded:0,maxM:0,threshold:0},t={calls:0,proposals:0,C4:0,C8:0,C16:0,add:[0,0,0,0,0,0,0],end:[0,0,0,0,0,0,0],final:0,cut:0};
 for(let picked of row.all){
   let r=audit(row,picked);for(let k of Object.keys(r))s[k]=k==="maxM"?Math.max(s[k],r[k]):s[k]+r[k];
   hist[r.maxM]=(hist[r.maxM]||0)+1;
   let q=solve(row,picked);if(q.aborted||q.survive)throw Error("unresolved full sweep");
   for(let k of Object.keys(t)){if(Array.isArray(t[k]))for(let i=0;i<t[k].length;i++)t[k][i]+=q.stats[k][i];else t[k]+=q.stats[k]}
 }
 if(s.yMergeAdded||s.threshold||t.final||t.end[4])throw Error("unresolved layer4");
 num+=s.seeds;ym+=s.yMergeProposals;zp+=s.zPairProposals;za+=s.zPairAdded;maxM=Math.max(maxM,s.maxM);
 totalCalls+=t.calls;totalProp+=t.proposals;totalC4+=t.C4;totalC8+=t.C8;totalC16+=t.C16;
 console.log("audit",row.nu,row.dx,JSON.stringify(s));console.log("sequential",row.nu,row.dx,JSON.stringify(t));
}
if(num!==1500||maxM!==2)throw Error("unexpected total");
console.log("Prefix audit totals",num,ym,zp,za,maxM,JSON.stringify(hist));
console.log("Sequential totals",totalCalls,totalProp,totalC4,totalC8,totalC16);
