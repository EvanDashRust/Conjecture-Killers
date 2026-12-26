function materializeParents(P,n=7){
 let reps=[];
 function glue(a,b,p){let G=[],bag=Array(n).fill(-1),mapA=Array(a.G.length).fill(-1),mapB=Array(b.G.length).fill(-1);function root(i){if(bag[i]<0){bag[i]=G.length;G.push([])}return bag[i]}for(let u=0;u<n;u++)if(a.bag[u]>=0)mapA[a.bag[u]]=root(p[u]);for(let v=0;v<n;v++)if(b.bag[v]>=0)mapB[b.bag[v]]=root(v);for(let [r,map] of [[a,mapA],[b,mapB]]){for(let u=0;u<r.G.length;u++)if(map[u]<0){map[u]=G.length;G.push([])}for(let u=0;u<r.G.length;u++)for(let v of r.G[u])if(v>u){let x=map[u],y=map[v];if(G[x].includes(y))throw Error("duplicate join");G[x].push(y);G[y].push(x)}}return{G,bag}}
 for(let [t,h] of P.parents){let r;if(!t)r={G:[],bag:Array(n).fill(-1)};else if(t.join){r=glue(reps[t.join[0]],reps[t.join[1]],t.p);r.bag=t.order.map(u=>r.bag[u])}else{let a=reps[t.i],G=a.G.map(x=>x.slice()),bag=a.bag.slice(),ensure=u=>{if(bag[u]<0){bag[u]=G.length;G.push([])}return bag[u]};let x=ensure(t.x);for(let u of t.ns){let y=ensure(u);G[x].push(y);G[y].push(x)}for(let u=0;u<n;u++)if(t.gone>>u&1){if(bag[u]<0||G[bag[u]].length<3)throw Error("invalid forget");bag[u]=-1}r={G,bag:t.order.map(u=>bag[u])}}reps.push(r)}
 return reps;
}
function auditLarge(P,ids){
 const R=materializeParents(P,7),n=7,U=new Set,degreeHist={},counts={states:0,paths:0,rootPairs:0};
 function L(m){let a=[];for(let i=1;i<16;i++)if(m>>i&1)a.push(i);return a}
 for(let id of ids){let a=R[id],roots=a.bag.flatMap((v,i)=>v>=0&&a.G[v].length<3?[i]:[]),active=a.bag.flatMap((v,i)=>v>=0?[i]:[]);if(roots.length<6||roots.some(i=>a.G[a.bag[i]].length<1))throw Error("residual roots");let Q=Array.from({length:n},()=>new Uint16Array(n)),site=new Int8Array(a.G.length).fill(-1);for(let u=0;u<n;u++)if(a.bag[u]>=0)site[a.bag[u]]=u;
  for(let u of active){function dfs(v,used,len){let w=site[v];if(w>u){Q[u][w]|=1<<len;Q[w][u]|=1<<len;counts.paths++}if(len>=15)return;for(let z of a.G[v])if(!(used>>z&1))dfs(z,used|1<<z,len+1)}dfs(a.bag[u],1<<a.bag[u],0)}
  for(let u of active)for(let v of active)if(u<v){counts.rootPairs++;if(!(Q[u][v]&((1<<3)|(1<<7)|(1<<15))))throw Error("admissible internal")}
  for(let u of roots)for(let v of roots)if(u<v)U.add(Q[u][v]);degreeHist[roots.length]=(degreeHist[roots.length]||0)+1;counts.states++;
 }
 let masks=[...U].sort((a,b)=>a-b),contactPairs=0,badContact=0,D=new Set([2,6,14,30]);for(let i=0;i<masks.length;i++)for(let j=i;j<masks.length;j++){contactPairs++;if(!L(masks[i]).some(a=>L(masks[j]).some(b=>D.has(a+b))))badContact++}
 let S=new Set;for(let i=0;i<masks.length;i++)for(let j=i;j<masks.length;j++){let b=0n;for(let a of L(masks[i]))for(let c of L(masks[j]))if(a+c+2<32)b|=1n<<BigInt(a+c+2);S.add(b.toString())}let A=[...S].map(BigInt),rev=A.map(m=>{let z=0n;for(let k=1;k<32;k++)if(m>>BigInt(k)&1n)z|=1n<<BigInt(32-k);return z}),badQuart=0;for(let i=0;i<A.length;i++)for(let j=i;j<A.length;j++)if(!(A[i]&rev[j]))badQuart++;
 return {counts,degreeHist,uniqueMenus:masks.length,contactPairs,badContact,pairSums:A.length,quartetChecks:A.length*(A.length+1)/2,badQuart,masks};
}
const fs=require("node:fs"),P=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),F=JSON.parse(fs.readFileSync(process.argv[3]||"TreewidthSixLargeMixedFamily.json","utf8"));console.log(JSON.stringify(auditLarge(P,F.ids),null,2));
