function materializeParents(P,n=7){
 let reps=[];
 function glue(a,b,p){let G=[],bag=Array(n).fill(-1),mapA=Array(a.G.length).fill(-1),mapB=Array(b.G.length).fill(-1);function root(i){if(bag[i]<0){bag[i]=G.length;G.push([])}return bag[i]}for(let u=0;u<n;u++)if(a.bag[u]>=0)mapA[a.bag[u]]=root(p[u]);for(let v=0;v<n;v++)if(b.bag[v]>=0)mapB[b.bag[v]]=root(v);for(let [r,map] of [[a,mapA],[b,mapB]]){for(let u=0;u<r.G.length;u++)if(map[u]<0){map[u]=G.length;G.push([])}for(let u=0;u<r.G.length;u++)for(let v of r.G[u])if(v>u){let x=map[u],y=map[v];if(G[x].includes(y))throw Error("duplicate join");G[x].push(y);G[y].push(x)}}return{G,bag}}
 for(let [t,h] of P.parents){let r;if(!t)r={G:[],bag:Array(n).fill(-1)};else if(t.join){r=glue(reps[t.join[0]],reps[t.join[1]],t.p);r.bag=t.order.map(u=>r.bag[u])}else{let a=reps[t.i],G=a.G.map(x=>x.slice()),bag=a.bag.slice(),ensure=u=>{if(bag[u]<0){bag[u]=G.length;G.push([])}return bag[u]};let x=ensure(t.x);for(let u of t.ns){let y=ensure(u);G[x].push(y);G[y].push(x)}for(let u=0;u<n;u++)if(t.gone>>u&1){if(bag[u]<0||G[bag[u]].length<3)throw Error("invalid forget");bag[u]=-1}r={G,bag:t.order.map(u=>bag[u])}}reps.push(r)}
 return reps;
}
function auditFamily(R,L,ids){
 const n=7,U=new Set,degreeHist={},D=[4,8,16,32],targets=Array.from({length:4*(L-1)+1},(_,i)=>32-4*(L-1)+i);let paths=0,rootPairs=0;
 function len(m){let a=[];for(let i=1;i<16;i++)if(m>>i&1)a.push(i);return a}
 for(let id of ids){let a=R[id],roots=a.bag.flatMap((v,i)=>v>=0&&a.G[v].length<3?[i]:[]),active=a.bag.flatMap((v,i)=>v>=0?[i]:[]);if(roots.length<6||roots.some(i=>a.G[a.bag[i]].length<1))throw Error("residual roots");let Q=Array.from({length:n},()=>new Uint16Array(n)),site=new Int8Array(a.G.length).fill(-1);for(let u=0;u<n;u++)if(a.bag[u]>=0)site[a.bag[u]]=u;
  for(let u of active){function dfs(v,used,l){let w=site[v];if(w>u){Q[u][w]|=1<<l;Q[w][u]|=1<<l;paths++}if(l>=15)return;for(let z of a.G[v])if(!(used>>z&1))dfs(z,used|1<<z,l+1)}dfs(a.bag[u],1<<a.bag[u],0)}
  for(let u of active)for(let v of active)if(u<v){rootPairs++;if(!(Q[u][v]&((1<<3)|(1<<7)|(1<<15))))throw Error("admissible internal root edge")}
  for(let u of roots)for(let v of roots)if(u<v){let m=Q[u][v];for(let c=2;c<=L;c++)if(!len(m).some(a=>D.includes(a+c)))throw Error("same module connector pair");U.add(m)}degreeHist[roots.length]=(degreeHist[roots.length]||0)+1
 }
 let masks=[...U].sort((a,b)=>a-b),badOffset=0,offsetChecks=0;for(let i=0;i<masks.length;i++)for(let j=i;j<masks.length;j++)for(let c=2;c<=2*L;c++){offsetChecks++;if(!len(masks[i]).some(x=>len(masks[j]).some(y=>D.includes(x+y+c))))badOffset++}
 let S=new Set;for(let i=0;i<masks.length;i++)for(let j=i;j<masks.length;j++){let m=0n;for(let a of len(masks[i]))for(let b of len(masks[j]))m|=1n<<BigInt(a+b+2);S.add(m.toString())}
 let A=[...S].map(BigInt),rev=A.map(m=>targets.map(d=>{let z=0n;for(let k=0;k<=d;k++)if(m>>BigInt(k)&1n)z|=1n<<BigInt(d-k);return z})),badQuart=0;for(let i=0;i<A.length;i++)for(let j=i;j<A.length;j++)for(let k=0;k<targets.length;k++)if(!(A[i]&rev[j][k]))badQuart++;
 return{L,states:ids.length,degreeHist,paths,rootPairs,masks:masks.length,offsetChecks,badOffset,pairSums:A.length,pairChecks:A.length*(A.length+1)/2,quartetTargetChecks:targets.length*A.length*(A.length+1)/2,badQuart,targets,menus:masks};
}
const fs=require("node:fs"),P=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),F=JSON.parse(fs.readFileSync(process.argv[3]||"TreewidthSixBoundedConnectorFamilies.json","utf8")),R=materializeParents(P,7);console.log(JSON.stringify(F.families.map(f=>auditFamily(R,f.L,f.ids)),null,2));
