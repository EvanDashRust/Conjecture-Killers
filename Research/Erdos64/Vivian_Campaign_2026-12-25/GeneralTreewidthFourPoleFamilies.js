function materializeParents(P,n=7){
 let reps=[];
 function glue(a,b,p){let G=[],bag=Array(n).fill(-1),mapA=Array(a.G.length).fill(-1),mapB=Array(b.G.length).fill(-1);function root(i){if(bag[i]<0){bag[i]=G.length;G.push([])}return bag[i]}for(let u=0;u<n;u++)if(a.bag[u]>=0)mapA[a.bag[u]]=root(p[u]);for(let v=0;v<n;v++)if(b.bag[v]>=0)mapB[b.bag[v]]=root(v);for(let [r,map] of [[a,mapA],[b,mapB]]){for(let u=0;u<r.G.length;u++)if(map[u]<0){map[u]=G.length;G.push([])}for(let u=0;u<r.G.length;u++)for(let v of r.G[u])if(v>u){let x=map[u],y=map[v];if(G[x].includes(y))throw Error("duplicate join");G[x].push(y);G[y].push(x)}}return{G,bag}}
 for(let [t,h] of P.parents){let r;if(!t)r={G:[],bag:Array(n).fill(-1)};else if(t.join){r=glue(reps[t.join[0]],reps[t.join[1]],t.p);r.bag=t.order.map(u=>r.bag[u])}else{let a=reps[t.i],G=a.G.map(x=>x.slice()),bag=a.bag.slice(),ensure=u=>{if(bag[u]<0){bag[u]=G.length;G.push([])}return bag[u]};let x=ensure(t.x);for(let u of t.ns){let y=ensure(u);G[x].push(y);G[y].push(x)}for(let u=0;u<n;u++)if(t.gone>>u&1){if(bag[u]<0||G[bag[u]].length<3)throw Error("invalid forget");bag[u]=-1}r={G,bag:t.order.map(u=>bag[u])}}reps.push(r)}
 return reps;
}
function poles(R,n=5){
 const E=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)E.push([u,v]);let types=new Map,eligible=0;
 function close(G,u,v){function dfs(a,lo,hi,l){if(a===v)return l===3||l===7||l===15||l===31;if(l>=31)return false;for(let w of G[a]){if(w<32){if(!(lo>>w&1)&&dfs(w,lo|1<<w,hi,l+1))return true}else if(!(hi>>(w-32)&1)&&dfs(w,lo,hi|1<<(w-32),l+1))return true}return false}return dfs(u,1<<u,0,0)}
 for(let [id,R0] of R.entries()){let G=Array.from({length:n},()=>[]),M=Array(R0.G.length).fill(-1);for(let u=0;u<n;u++)if(R0.bag[u]>=0)M[R0.bag[u]]=u;for(let u=0;u<M.length;u++)if(M[u]<0){M[u]=G.length;G.push([])}for(let u=0;u<R0.G.length;u++)for(let v of R0.G[u])if(u<v){let a=M[u],b=M[v];G[a].push(b);G[b].push(a)}
  let active=0,Z=[];for(let u=0;u<n;u++)if(G[u].length)active|=1<<u;else Z.push(u);
  for(let z=0;z<=Z.length;z++){let actual=active;for(let k=0;k<z;k++)actual|=1<<Z[k];function scan(start,mask){let roots=[],ok=true;for(let u=0;u<n;u++)if(actual>>u&1){let d=G[u].length;if(d<2){ok=false;break}if(d===2)roots.push(u)}
    if(ok&&[3,4].includes(roots.length)){eligible++;let menus=new Set;for(let i=0;i<roots.length;i++)for(let j=i+1;j<roots.length;j++){let m=0,v=roots[j];function dfs(a,lo,hi,l){if(a===v){m|=1<<l;return}if(l>=31)return;for(let w of G[a]){if(w<32){if(!(lo>>w&1))dfs(w,lo|1<<w,hi,l+1)}else if(!(hi>>(w-32)&1))dfs(w,lo,hi|1<<(w-32),l+1)}}dfs(roots[i],1<<roots[i],0,0);menus.add(m>>>0)}let A=[...menus].sort((a,b)=>a-b),key=roots.length+"|"+A.join(",");if(!types.has(key))types.set(key,{r:roots.length,menus:A,count:0,example:{state:id,actual,rootEdges:E.flatMap((e,j)=>mask>>j&1?[e]:[]),roots}});types.get(key).count++}
    for(let j=start;j<E.length;j++){let [u,v]=E[j];if(!(actual>>u&1)||!(actual>>v&1)||close(G,u,v))continue;G[u].push(v);G[v].push(u);scan(j+1,mask|1<<j);G[u].pop();G[v].pop()}
  }scan(0,0)}
 }
 return{eligible,types:[...types.values()].map((x,i)=>({...x,id:i}))};
}
function families(T){
 const D=[2,6,14,30,62];function L(m){let a=[];for(let i=1;i<32;i++)if(m>>>i&1)a.push(i);return a}let cache=new Map;function maskBad(a){let z=cache.get(a);if(z!==undefined)return z;z=0;for(let i of L(a))for(let d of D)if(d-i>0&&d-i<32)z|=1<<(d-i);z>>>=0;cache.set(a,z);return z}function contact(a,b){return a.menus.every(x=>b.menus.every(y=>maskBad(x)&y))}
 let pairC=new Map;function pair(a,b){let k=a<=b?a+":"+b:b+":"+a,x=pairC.get(k);if(x!==undefined)return x;x=0n;for(let i of L(a))for(let j of L(b))x|=1n<<BigInt(i+j+2);pairC.set(k,x);return x}
 function quartet(U,target){let S=new Set;for(let i=0;i<U.length;i++)for(let j=i;j<U.length;j++)S.add(pair(U[i],U[j]));let A=[...S],R=A.map(m=>{let z=0n;for(let k=0;k<=target;k++)if(m>>BigInt(k)&1n)z|=1n<<BigInt(target-k);return z});for(let i=0;i<A.length;i++)for(let j=i;j<A.length;j++)if(!(A[i]&R[j]))return{ok:false,masks:U.length,pairSums:A.length};return{ok:true,masks:U.length,pairSums:A.length}}
 let out=[];for(let c of [2,4,8,16,32]){let S=T.filter(a=>contact(a,a)&&quartet(a.menus,4*c).ok),fam=[],U=new Set;S.sort((a,b)=>b.count-a.count||a.id-b.id);for(let a of S){if(!fam.every(b=>contact(a,b)))continue;let V=new Set([...U,...a.menus]);if(quartet([...V],4*c).ok){fam.push(a);U=V}}out.push({c,self:S.length,fam:fam.map(a=>a.id),three:fam.filter(a=>a.r===3).map(a=>a.id),four:fam.filter(a=>a.r===4).length,count:fam.reduce((a,b)=>a+b.count,0),q:quartet([...U],4*c)})}return out;
}
const fs=require("node:fs"),r=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));if(!r.complete||r.n!==5||r.states!==6742)throw Error("need complete general width-four checkpoint");const P=poles(materializeParents(r.checkpoint,5),5);console.log(JSON.stringify({catalogue:P,families:families(P.types)},null,2));
