function materializeParents(P,n=7){
 let reps=[];
 function glue(a,b,p){let G=[],bag=Array(n).fill(-1),mapA=Array(a.G.length).fill(-1),mapB=Array(b.G.length).fill(-1);function root(i){if(bag[i]<0){bag[i]=G.length;G.push([])}return bag[i]}for(let u=0;u<n;u++)if(a.bag[u]>=0)mapA[a.bag[u]]=root(p[u]);for(let v=0;v<n;v++)if(b.bag[v]>=0)mapB[b.bag[v]]=root(v);for(let [r,map] of [[a,mapA],[b,mapB]]){for(let u=0;u<r.G.length;u++)if(map[u]<0){map[u]=G.length;G.push([])}for(let u=0;u<r.G.length;u++)for(let v of r.G[u])if(v>u){let x=map[u],y=map[v];if(G[x].includes(y))throw Error("duplicate join");G[x].push(y);G[y].push(x)}}return{G,bag}}
 for(let [t,h] of P.parents){let r;if(!t)r={G:[],bag:Array(n).fill(-1)};else if(t.join){r=glue(reps[t.join[0]],reps[t.join[1]],t.p);r.bag=t.order.map(u=>r.bag[u])}else{let a=reps[t.i],G=a.G.map(x=>x.slice()),bag=a.bag.slice(),ensure=u=>{if(bag[u]<0){bag[u]=G.length;G.push([])}return bag[u]};let x=ensure(t.x);for(let u of t.ns){let y=ensure(u);G[x].push(y);G[y].push(x)}for(let u=0;u<n;u++)if(t.gone>>u&1){if(bag[u]<0||G[bag[u]].length<3)throw Error("invalid forget");bag[u]=-1}r={G,bag:t.order.map(u=>bag[u])}}reps.push(r)}
 return reps;
}
function absorbedSeven(R,n=7,report=()=>{}){
 const E=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)E.push([u,v]);let groups=new Map,visits=0,rootSets=0,eligible=0,additions=0,states=0;
 function close(G,u,v){function dfs(a,used,l){if(a===v)return l===2||l===3||l===7||l===15;if(l>=15)return false;for(let w of G[a])if(!(used>>w&1)&&dfs(w,used|1<<w,l+1))return true;return false}return dfs(u,1<<u,0)}
 for(let [id,R0] of R.entries()){
  let G=Array.from({length:n},()=>[]),M=Array(R0.G.length).fill(-1);for(let u=0;u<n;u++)if(R0.bag[u]>=0)M[R0.bag[u]]=u;for(let u=0;u<M.length;u++)if(M[u]<0){M[u]=G.length;G.push([])}for(let u=0;u<R0.G.length;u++)for(let v of R0.G[u])if(u<v){let a=M[u],b=M[v];G[a].push(b);G[b].push(a)}
  let active=0,Z=[];for(let u=0;u<n;u++)if(G[u].length)active|=1<<u;else Z.push(u);
  for(let z=0;z<=Z.length;z++){let actual=active;for(let i=0;i<z;i++)actual|=1<<Z[i];rootSets++;
   function scan(start,mask){visits++;let roots=[],singles=0,ok=true;for(let u=0;u<n;u++)if(actual>>u&1){let d=G[u].length;if(!d){ok=false;break}if(d<3){roots.push(u);if(d===2)singles++}}
    if(ok&&(roots.length>=6||singles>=4)){eligible++;let menus=new Set;for(let i=0;i<roots.length;i++)for(let j=i+1;j<roots.length;j++){let m=0;function dfs(v,used,l){if(v===roots[j]){m|=1<<l;return}if(l>=15)return;for(let w of G[v])if(!(used>>w&1))dfs(w,used|1<<w,l+1)}dfs(roots[i],1<<roots[i],0);menus.add(m)}
     let A=[...menus].sort((a,b)=>a-b),key=roots.length+":"+singles+"|"+A.join(",");if(!groups.has(key))groups.set(key,{r:roots.length,s:singles,menus:A,count:0,example:{state:id,actual,rootEdges:E.flatMap((e,j)=>mask>>j&1?[e]:[]),roots,caps:roots.map(u=>3-G[u].length)}});groups.get(key).count++;
    }
    for(let j=start;j<E.length;j++){let [u,v]=E[j];if(!(actual>>u&1)||!(actual>>v&1)||close(G,u,v))continue;G[u].push(v);G[v].push(u);additions++;scan(j+1,mask|1<<j);G[u].pop();G[v].pop()}
   }scan(0,0)
  }
  states++;if(id%500===0)report({id,visits,eligible,groups:groups.size});
 }
 return{states,rootSets,visits,eligible,additions,groups:[...groups.values()].map((g,i)=>({...g,id:i}))};
}
function verifyFamilies(C,F){function L(m){let a=[];for(let i=1;i<16;i++)if(m>>i&1)a.push(i);return a}
 const D=[4,8,16,32],R=[];for(let f of F){let Lmax=f.L,A=f.best.ids.map(i=>C[i]);if(A.some(a=>!a||(f.den==="roots"?a.r<6:a.s<4)))throw Error("density criterion");let U=[...new Set(A.flatMap(a=>a.menus))],offsetChecks=0,badOffset=0,badLocal=0;for(let m of U)for(let c=2;c<=Lmax;c++)if(!L(m).some(x=>D.includes(x+c)))badLocal++;for(let i=0;i<U.length;i++)for(let j=i;j<U.length;j++)for(let c=2;c<=2*Lmax;c++){offsetChecks++;if(!L(U[i]).some(x=>L(U[j]).some(y=>D.includes(x+y+c))))badOffset++}
 let S=new Set;for(let i=0;i<U.length;i++)for(let j=i;j<U.length;j++){let m=0n;for(let x of L(U[i]))for(let y of L(U[j]))if(x+y+2<32)m|=1n<<BigInt(x+y+2);S.add(m.toString())}let P=[...S].map(BigInt),targets=Array.from({length:4*(Lmax-1)+1},(_,i)=>32-4*(Lmax-1)+i),rev=P.map(m=>targets.map(d=>{let z=0n;for(let k=0;k<=d;k++)if(m>>BigInt(k)&1n)z|=1n<<BigInt(d-k);return z})),badQuart=0;for(let i=0;i<P.length;i++)for(let j=i;j<P.length;j++)for(let t=0;t<targets.length;t++)if(!(P[i]&rev[j][t]))badQuart++;
 R.push({den:f.den,L:Lmax,types:A.length,configurations:A.reduce((a,b)=>a+b.count,0),masks:U.length,offsetChecks,badOffset,badLocal,pairSums:P.length,quartetTargetChecks:targets.length*P.length*(P.length+1)/2,badQuart})}return R}
const fs=require("node:fs"),P=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),F=JSON.parse(fs.readFileSync(process.argv[3]||"TreewidthSixAbsorbedMixedFamilies.json","utf8")),R=materializeParents(P,7),catalogue=absorbedSeven(R,7,x=>console.error(JSON.stringify(x)));console.log(JSON.stringify({catalogue,verification:verifyFamilies(catalogue.groups,F.families)},null,2));
