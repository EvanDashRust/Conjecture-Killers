// Terminal quotient g=1, deficit-three small pole catalogue, matching and physical shortcut tests.
const assert=(v,m)=>{if(!v)throw Error(m)};
function decode(s){let n=s.charCodeAt(0)-63,b=[];for(let c of s.slice(1)){let x=c.charCodeAt(0)-63;for(let k=5;k>=0;k--)b.push((x>>k)&1)}
 let adj=Array.from({length:n},()=>[]),i=0;for(let v=1;v<n;v++)for(let u=0;u<v;u++)if(b[i++]){adj[u].push(v);adj[v].push(u)}return adj}
let poles=[["triangle",[[1,2],[0,2],[0,1]]],["SevenA",decode("FANTO")],["SevenB",decode("FCS~?")],["Fifteen",decode("N???GgIcAOEAIA"+String.fromCharCode(96)+"OGS?")]];
function cycle(adj,D){for(let s=0;s<adj.length;s++){
 let seen=Array(adj.length).fill(false),p=[s];seen[s]=true;
 function dfs(u,l){if(l===D-1)return adj[u].includes(s)?p.slice():null;for(let w of adj[u])if(w>s&&!seen[w]){seen[w]=true;p.push(w);let q=dfs(w,l+1);if(q)return q;p.pop();seen[w]=false}return null}
 let q=dfs(s,0);if(q)return q;
}return null}
let results=[];
for(let [name,K] of poles){
 const n=K.length;assert(K.filter(x=>x.length===2).length===3&&K.every(x=>x.length===2||x.length===3),"three pole");
 let cnt={matching:0,orientation:0,targetConflict:0,C4:0,C8:0,C16:0,C32:0,survive:0},survivors=[],witness={};
 for(let g=0;g<n;g++){
   let m=Array(n).fill(-1);m[g]=-2;
   function match(){
     let u=m.findIndex(x=>x===-1);
     if(u<0){cnt.matching++;orient();return}
     for(let w of K[u])if(m[w]===-1){m[u]=w;m[w]=u;match();m[u]=m[w]=-1}
   }
   function orient(){
     let R=K.map((a,u)=>a.filter(w=>m[u]!==w)),out=Array(n).fill(-1),used=new Set([g]),cycles=[];
     // Paths to g, unique orientation toward g. Reject any cycle through g.
     for(let z of R[g]){
       if(used.has(z))return;
       let prev=g,cur=z;
       while(true){
         if(cur===g||used.has(cur))return;
         used.add(cur);out[cur]=prev;
         const nxt=R[cur].filter(w=>w!==prev);
         if(!nxt.length)break;
         if(nxt.length!==1)return;
         prev=cur;cur=nxt[0]
       }
     }
     // Remaining components must be cycles.
     for(let u=0;u<n;u++)if(!used.has(u)){
       let p=[u],prev=u,cur=R[u][0];if(R[u].length!==2)return;
       used.add(u);
       while(cur!==u){
         if(used.has(cur)||R[cur].length!==2)return;
         used.add(cur);p.push(cur);
         let nxt=R[cur].find(w=>w!==prev);prev=cur;cur=nxt;
       }
       cycles.push(p)
     }
     function options(i){
       if(i===cycles.length){cnt.orientation++;check();return}
       let p=cycles[i],l=p.length;
       for(let d of [1,-1]){for(let j=0;j<l;j++)out[p[j]]=p[(j+d+l)%l];options(i+1)}
     }
     options(0)
     function check(){
       let pairs=[];for(let u=0;u<n;u++)if(m[u]>=0&&u<m[u]){
         let w=m[u];if(out[u]===out[w]){cnt.targetConflict++;return}
         pairs.push([u,w])
       }
       let J=Array.from({length:n},()=>[]),mid=new Map();
       const key=(a,b)=>a<b?a+","+b:b+","+a;
       const add=(a,b)=>{J[a].push(b);J[b].push(a)};
       const newv=()=>{J.push([]);return J.length-1};
       for(let u=0;u<n;u++)for(let w of K[u])if(u<w){let z=newv();mid.set(key(u,w),z);add(u,z);add(w,z)}
       for(let [u,w] of pairs){
         let Y1=newv(),X=newv(),Y2=newv(),W=mid.get(key(u,w));
         add(W,Y1);add(Y1,X);add(X,Y2);
         add(Y2,mid.get(key(u,out[u])));add(Y2,mid.get(key(w,out[w])));
       }
       for(let D of [4,8,16,32])if(D<=J.length){let p=cycle(J,D);if(p){cnt["C"+D]++;console.log("literal",name,"rootfree",g,"matching",m.join(","),"out",out.join(","),"cycle",p.join(","));if(!witness[D])witness[D]={g,m:m.slice(),out:out.slice(),p};return}}
       cnt.survive++;survivors.push({g,m:m.slice(),out:out.slice(),J});
     }
   }
   match()
 }
 results.push({name,cnt,survivors,witness});console.log(name,JSON.stringify(cnt));
}
return results;
