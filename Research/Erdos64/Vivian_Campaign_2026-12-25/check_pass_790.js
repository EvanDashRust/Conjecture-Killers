// Pass 790 complete interval grammar, prefix ledger, exact isomorphisms and two low-base completion rows.
const rows=(()=>{// Exact bounded six-jump interval generator. No whole graph-order census.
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
function budget(row,picked){
 let A=[],L=[],P=Array.from({length:7},()=>[]);
 const node=d=>{let u=A.length;A.push(new Set());L.push(d);P[d].push(u);return u};
 const add=(u,v)=>{A[u].add(v);A[v].add(u)},pop=()=>{let v=A.length-1;for(const u of A[v])A[u].delete(v);P[L[v]].pop();A.pop();L.pop()};
 let o=node(0),U=Array.from({length:3},()=>node(1)),X=Array.from({length:6},()=>node(2)),Y=picked.map(()=>node(3)),Z=Array.from({length:3+row.dz},()=>node(4)),W=Array.from({length:3},()=>node(5)),v=node(6);
 U.forEach(u=>add(o,u));X.forEach((x,i)=>add(U[i>>1],x));
 let xmap=[];for(let i=0;i<row.nu;i++)for(let j=0;j<1+(i<row.dx?1:0);j++)xmap.push(X[2*i+j]);
 picked.forEach(([B,C],i)=>{B.forEach(x=>add(xmap[x],Y[i]));C.forEach(z=>add(Y[i],Z[z]))});
 let zi=0;for(let j=0;j<3;j++)for(let k=0;k<1+(j<row.dz?1:0);k++)add(Z[zi++],W[j]);W.forEach(w=>add(w,v));
 const inward=v=>[...A[v]].filter(u=>L[u]===L[v]-1);
 const e=Y.reduce((s,y)=>s+inward(y).length-1,0),m=Z.filter(z=>inward(z).length===2).length;
 const group=x=>X.indexOf(x)>>1;
 let stat={joint:{},stubs:{},count:0,emin:100,emax:0,mmax:0,prefixes:[]};
 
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
   
   let k=0;for(let x of X)while(A[x].size<3){star([x],3);k++}
   let ys=P[3].filter(y=>inward(y).length===1&&A[y].size<3),zTypes=[];
   for(let i=0;i<ys.length;i++)for(let j=i+1;j<ys.length;j++){
     let p=inward(ys[i])[0],q=inward(ys[j])[0];if(p!==q&&group(p)===group(q))zTypes.push([ys[i],ys[j]])
   }
   function zSearch(start,c){
     let zfill=0;for(let y of P[3])while(A[y].size<3){star([y],4);zfill++}
 let ex=P[3].reduce((s,y)=>s+inward(y).length-1,0),f=P[4].reduce((s,z)=>s+3-A[z].size,0);
 stat.joint[ex+','+c]=(stat.joint[ex+','+c]||0)+1;stat.stubs[f]=(stat.stubs[f]||0)+1;stat.count++;stat.emin=Math.min(stat.emin,ex);stat.emax=Math.max(stat.emax,ex);stat.mmax=Math.max(stat.mmax,c);if((ex===3&&c===0)||(ex===2&&c===2)||(ex===2&&c===1)||(ex===1&&c===4))stat.prefixes.push({A:A.map(a=>[...a]),L:L.slice(),e:ex,m:c});while(zfill--)pop();
     for(let j=start;j<zTypes.length;j++){let B=zTypes[j];if(!legal(B))continue;
       star(B,4);zSearch(j+1,c+1);pop();
     }
   }
   zSearch(0,m);
   while(k--)pop();
   for(let i=start;i<yTypes.length;i++){
     let B=yTypes[i];
     if(!legal(B))continue;
     star(B,3);ySearch(i+1,excess+B.length-1);pop()
   }
 }
 ySearch(0,e);
 return stat;
}

function signature(G){
 let A=G.A,L=G.L,C=L.slice();let n=A.length;
 for(let iter=0;iter<n;iter++){
   let sig=A.map((aa,i)=>C[i]+"|"+aa.map(x=>C[x]).sort((a,b)=>a-b).join(","));
   let vals=[...new Set(sig)].sort(),D=sig.map(x=>vals.indexOf(x));
   if(new Set(D).size===new Set(C).size){C=D;break}
   C=D;
 }
 return {C,key:C.map((c,i)=>c+":"+L[i]+":"+A[i].map(x=>C[x]).sort((a,b)=>a-b).join(",")).sort().join(";")};
}
function iso(A,B,CA,CB){
 let n=A.A.length;if(n!==B.A.length)return null;
 let f=Array(n).fill(-1),used=Array(n).fill(false),S=A.A.map(a=>new Set(a)),T=B.A.map(a=>new Set(a));
 function rec(k){
   if(k===n)return true;
   let u=-1,best=[];
   for(let i=0;i<n;i++)if(f[i]<0){
     let r=[];
     for(let j=0;j<n;j++)if(!used[j]&&CA[i]===CB[j]&&A.L[i]===B.L[j]&&A.A[i].length===B.A[j].length){
       let ok=true;for(let x=0;x<n;x++)if(f[x]>=0&&S[i].has(x)!==T[j].has(f[x])){ok=false;break}
       if(ok)r.push(j)
     }
     if(!r.length)return false;
     if(u<0||r.length<best.length){u=i;best=r;if(r.length===1)break}
   }
   for(let j of best){f[u]=j;used[j]=true;if(rec(k+1))return true;f[u]=-1;used[j]=false}
   return false;
 }
 if(!rec(0))return null;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(S[i].has(j)!==T[f[i]].has(f[j]))throw Error("invalid map");
 return f;
}
function reduce(ps){let groups=new Map(),reps=[],maps=[];for(let i=0;i<ps.length;i++){
 let p=ps[i],s=signature(p),arr=groups.get(s.key)||[],found=false;
 for(let k of arr){let m=iso(p,reps[k].p,s.C,reps[k].s.C);if(m){maps.push([i,k,m]);reps[k].count++;found=true;break}}
 if(!found){let k=reps.length;reps.push({p,s,count:1});arr.push(k);groups.set(s.key,arr);maps.push([i,k,Array.from({length:p.A.length},(_,j)=>j)])}
 }return {reps,maps}}

function completePrefix(A0,L0,limit=1e6){
 let A=A0.map(a=>a.slice()),L=L0.slice(),P=Array.from({length:7},(_,d)=>L.map((x,i)=>x===d?i:-1).filter(i=>i>=0));
 const add=(u,v)=>{A[u].push(v);A[v].push(u)};
 function star(B,d){let v=A.length;A.push([]);L.push(d);P[d].push(v);for(let u of B)add(u,v);return v}
 function pop(){let v=A.length-1;for(let u of A[v]){if(A[u].at(-1)!==v)throw Error("rollback");A[u].pop()}P[L[v]].pop();A.pop();L.pop()}
 const inward=v=>A[v].filter(u=>L[u]===L[v]-1);
 let dom=[];function getDom(d){for(let v of P[d]){if(d===0){dom[v]=new Set([v]);continue}let pts=inward(v),s=new Set(dom[pts[0]]);for(let u of pts)for(let a of s)if(!dom[u].has(a))s.delete(a);s.add(v);dom[v]=s}}
 for(let d=0;d<=4;d++)getDom(d);
 function lca(B){let s=new Set(dom[B[0]]);for(let u of B)for(let a of s)if(!dom[u].has(a))s.delete(a);return [...s].sort((a,b)=>L[b]-L[a])[0]}
 let stat={calls:0,proposals:0,C4:0,C8:0,C16:0,end5:0,terminalAdds:0,terminalComplete:0,abort:0,survive:0},survivor=null;
 const seen=new Uint8Array(128),dist=new Int16Array(128);
 function path(u,v,len){let useDist=len>=14;if(useDist){dist.fill(127);dist[v]=0;let q=[v];for(let i=0;i<q.length;i++){let z=q[i];if(dist[z]===len)continue;for(let w of A[z])if(dist[w]===127){dist[w]=dist[z]+1;q.push(w)}}if(dist[u]>len)return false}
 seen[u]=1;function dfs(z,k){if(!k)return z===v;if(z===v)return false;if(useDist&&dist[z]>k)return false;if(k===1)return A[z].includes(v);for(let y of A[z])if(y!==v&&!seen[y]){seen[y]=1;if(dfs(y,k-1)){seen[y]=0;return true}seen[y]=0}return false}
 let ret=dfs(u,len);seen[u]=0;return ret}
 function legal(B){for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){
 if(path(B[i],B[j],2)){stat.C4++;return false}if(path(B[i],B[j],6)){stat.C8++;return false}if(path(B[i],B[j],14)){stat.C16++;return false}}return true}
 function finish(free){stat.terminalComplete++;if(free<2)return; if(!A.every(a=>a.length===3))throw Error("not cubic");
 // Relaxation: any full completion is saved without checking larger cycles.
 stat.survive++;survivor={A:A.map(x=>x.slice()),L:L.slice()};
 }
 function fill(i,free,last=-1,lastKey=-1){
 if(stat.abort||survivor)return;stat.calls++;
 let src=P[i-1].filter(v=>A[v].length<3).sort((a,b)=>a-b);
 if(!src.length){if(i===5){stat.end5++;let rem=P[5].reduce((s,v)=>s+3-A[v].length,0);if(rem%3||rem<3)return;getDom(5);fill(6,1)}else finish(free);return}
 const a=src[0],rest=src.slice(1),G=[];
 if(i===5){G.push([a]);for(let b of rest)G.push([a,b])}
 for(let j=0;j<rest.length;j++)for(let k=j+1;k<rest.length;k++)G.push([a,rest[j],rest[k]]);
 for(let B of G){
 let key=(B[1]??0)*256+(B[2]??0);if(a===last&&key<lastKey)continue;
 let more=free;
 if(B.length>=2){let z=lca(B),h=i-L[z];if(i===5){if(h!==3&&h!==5)continue;if(B.length===3&&h!==5)continue}else{if(h!==5&&h!==6)continue;if(h===6)more++}}
 stat.proposals++;if(stat.proposals>limit){stat.abort++;return}
 if(!legal(B))continue;star(B,i);if(i===6)stat.terminalAdds++;fill(i,more,a,key);pop();if(stat.abort||survivor)return;
 }
 }
 fill(5,0);return {stat,survivor}
}

let joint={},p3=[],p22=[],p48=[];
for(let row of rows){let a={count:0,emax:0,mmax:0,joint:{}};for(let picked of row.all){let s=budget(row,picked);a.count+=s.count;a.emax=Math.max(a.emax,s.emax);a.mmax=Math.max(a.mmax,s.mmax);for(let [k,v] of Object.entries(s.joint)){a.joint[k]=(a.joint[k]||0)+v;joint[k]=(joint[k]||0)+v}for(let p of s.prefixes)(p.e===3?p3:p.e===2&&p.m===2?p22:p48).push(p)}
console.log("prefix",row.nu,row.dx,row.dz,row.all.length,JSON.stringify(a));}
console.log("joint",JSON.stringify(joint));
if(p3.length!==12||p22.length!==116||p48.length!==436)throw Error("prefix counts");
const r22=reduce(p22);if(r22.reps.length!==8)throw Error("isomorphism grouping");
console.log("22 equivalence sizes",JSON.stringify(r22.reps.map(x=>x.count)));
const r48=reduce(p48);if(r48.reps.length!==11)throw Error("48 grouping");console.log("48 equivalence sizes",JSON.stringify(r48.reps.map(x=>[x.p.e,x.p.m,x.count])));
for(let [label,ps] of [["30",p3],["22",r22.reps.map(x=>x.p)],["48",r48.reps.map(x=>x.p)]])for(let i=0;i<ps.length;i++){
 let r=completePrefix(ps[i].A,ps[i].L);if(r.stat.abort||r.survivor||r.stat.terminalComplete)throw Error("unfinished "+label+" "+i);
 console.log("complete",label,i,JSON.stringify(r.stat));
}
