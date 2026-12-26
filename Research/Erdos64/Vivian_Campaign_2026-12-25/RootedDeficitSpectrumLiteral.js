function materializeParents(P,n=7){
 let reps=[];
 function glue(a,b,p){let G=[],bag=Array(n).fill(-1),mapA=Array(a.G.length).fill(-1),mapB=Array(b.G.length).fill(-1);function root(i){if(bag[i]<0){bag[i]=G.length;G.push([])}return bag[i]}for(let u=0;u<n;u++)if(a.bag[u]>=0)mapA[a.bag[u]]=root(p[u]);for(let v=0;v<n;v++)if(b.bag[v]>=0)mapB[b.bag[v]]=root(v);for(let [r,map] of [[a,mapA],[b,mapB]]){for(let u=0;u<r.G.length;u++)if(map[u]<0){map[u]=G.length;G.push([])}for(let u=0;u<r.G.length;u++)for(let v of r.G[u])if(v>u){let x=map[u],y=map[v];if(G[x].includes(y))throw Error("duplicate join");G[x].push(y);G[y].push(x)}}return{G,bag}}
 for(let [t,h] of P.parents){let r;if(!t)r={G:[],bag:Array(n).fill(-1)};else if(t.join){r=glue(reps[t.join[0]],reps[t.join[1]],t.p);r.bag=t.order.map(u=>r.bag[u])}else{let a=reps[t.i],G=a.G.map(x=>x.slice()),bag=a.bag.slice(),ensure=u=>{if(bag[u]<0){bag[u]=G.length;G.push([])}return bag[u]};let x=ensure(t.x);for(let u of t.ns){let y=ensure(u);G[x].push(y);G[y].push(x)}for(let u=0;u<n;u++)if(t.gone>>u&1){if(bag[u]<0||G[bag[u]].length<3)throw Error("invalid forget");bag[u]=-1}r={G,bag:t.order.map(u=>bag[u])}}reps.push(r)}
 return reps;
}
function literalDeficitTable(R,n,targets,report=()=>{}){
 const E=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)E.push([u,v]);let max=Array(2*n+1).fill(-1),counts=Array(2*n+1).fill(0),orders=Array.from({length:2*n+1},()=>new Set),min=Array(40).fill(Infinity),sets=0,visits=0,W=[],T=new Set(targets.map(x=>x-1)),maxL=Math.max(...T);
 function close(G,u,v){function dfs(a,lo,hi,l){if(a===v)return T.has(l);if(l>=maxL)return false;for(let w of G[a]){if(w<32){if(!(lo>>w&1)&&dfs(w,lo|1<<w,hi,l+1))return true}else if(!(hi>>(w-32)&1)&&dfs(w,lo,hi|1<<(w-32),l+1))return true}return false}return dfs(u,1<<u,0,0)}
 function pc(x){let c=0;for(;x;x&=x-1)c++;return c}
 for(let [id,R0] of R.entries()){let G=Array.from({length:n},()=>[]),M=Array(R0.G.length).fill(-1);for(let u=0;u<n;u++)if(R0.bag[u]>=0)M[R0.bag[u]]=u;for(let u=0;u<M.length;u++)if(M[u]<0){M[u]=G.length;G.push([])}for(let u=0;u<R0.G.length;u++)for(let v of R0.G[u])if(u<v){let a=M[u],b=M[v];G[a].push(b);G[b].push(a)}let active=0,Z=[];for(let u=0;u<n;u++)if(G[u].length)active|=1<<u;else Z.push(u);
  for(let z=0;z<=Z.length;z++){let actual=active;for(let k=0;k<z;k++)actual|=1<<Z[k];sets++;let order=G.length-n+pc(actual);
   function scan(start,mask){visits++;let d=0,ok=order>0;for(let u=0;u<n;u++)if(actual>>u&1){if(!G[u].length){ok=false;break}d+=Math.max(0,3-G[u].length)}if(ok){counts[d]++;orders[d].add(order);min[order]=Math.min(min[order],d);if(order>max[d]){max[d]=order;W[d]={state:id,actual,rootEdges:E.flatMap((e,j)=>mask>>j&1?[e]:[]),order}}}
    for(let j=start;j<E.length;j++){let [u,v]=E[j];if(!(actual>>u&1)||!(actual>>v&1)||close(G,u,v))continue;G[u].push(v);G[v].push(u);scan(j+1,mask|1<<j);G[u].pop();G[v].pop()}}
   scan(0,0)
  }if(id%1000===0)report({id,sets,visits})
 }
 return{rootSets:sets,visits,maxBy:max,counts,orderSets:orders.map(x=>[...x].sort((a,b)=>a-b)),minByOrder:min.map(x=>Number.isFinite(x)?x:null),witness:W};
}
const fs=require("node:fs"),G=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),T=JSON.parse(fs.readFileSync(process.argv[3],"utf8")),report=x=>console.error(JSON.stringify(x));console.log(JSON.stringify({general:literalDeficitTable(materializeParents(G,5),5,[4,8,16,32],report),triangleFree:literalDeficitTable(materializeParents(T,7),7,[3,4,8,16],report)},null,2));
