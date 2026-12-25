// Second order-14 first-square weak-turn family, physical representative enumeration and scale transfer.
const fs=require("node:fs"),path=require("node:path");
const raw=JSON.parse(fs.readFileSync(path.join(__dirname,"CorrectedTurnMenus.json"),"utf8"));
const witness=JSON.parse(fs.readFileSync(path.join(__dirname,"Square22PoleWitness.json"),"utf8"));
const data=JSON.parse(fs.readFileSync(path.join(__dirname,"NewSquareMenus-6.json"),"utf8"));
function run(raw,Q,data){
 const target=[5,6,7,9,10,11],key=a=>a.join(","),narrow=data.all.find(r=>r[0]==="ee0");
 if(!narrow||narrow[1]!==14||narrow[2]!==14||raw[6].some(a=>key(a)===key(target)))throw Error("frontier");
 const S={adj:[[]],p:[0,0,0]},pow=x=>x>=4&&!(x&(x-1)),add=(a,b)=>[...new Set(a.flatMap(x=>b.map(y=>x+y)))].sort((a,b)=>a-b);
 function ring(G){let adj=[],p=[];for(let q of G){let off=adj.length;p.push(q.p.map(a=>a+off));for(let a of q.adj)adj.push(a.map(b=>b+off))}for(let i=0;i<G.length;i++){let a=p[i][1],b=p[(i+1)%G.length][0];adj[a].push(b);adj[b].push(a)}return {adj,p:p.flatMap(a=>a.slice(2))}}
 function menu(G,i,j){let a=G.p[i],b=G.p[j],out=new Set;function dfs(v,m,l){if(v===b){out.add(l);return}for(let u of G.adj[v])if(!(m&(1n<<BigInt(u))))dfs(u,m|1n<<BigInt(u),l+1)}dfs(a,1n<<BigInt(a),0);return [...out].sort((a,b)=>a-b)}
 let O=[];for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j)O.push({adj:Q.adj,p:[Q.p[i],Q.p[j],...Q.p.filter((_,k)=>k!==i&&k!==j)]});
 let safe=0,designated=0,M=new Map;
 for(let q of O)for(let r of O)for(let g of [[S,S,q,r],[S,q,S,r]]){
  if(g.map(z=>menu(z,0,1)).reduce(add,[4]).some(pow))continue;safe++;let G=ring(g);
  for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)if(key(menu(G,a,b))===key(target)){
   designated++;let rem=[0,1,2,3,4,5].filter(x=>x!==a&&x!==b);
   for(let x of rem)for(let y of rem)if(x<y){let z=menu(G,x,y);M.set(key(z),z)}
  }
 }
 if(safe!==88||designated!==8)throw Error("family");
 let N=[...M.values()],contacts=0;
 for(let L of N){if(!L.some(x=>pow(x+1)))throw Error("direct self contact");for(let d in raw)for(let m of raw[d]){contacts++;if(!add(add(L,m),[2]).some(pow))throw Error("double contact")}}
 const mask=a=>a.reduce((m,x)=>m|1n<<BigInt(x),0n),vals=x=>{let r=[];for(;x;x&=x-1n)r.push((x&-x).toString(2).length-1);return r},sum=(x,y)=>{let z=0n;for(let a of vals(y))z|=x<<BigInt(a);return z},min=A=>{let r=[];for(let [,x] of [...new Set(A)].map(x=>[vals(x).length,x]).sort((a,b)=>a[0]-b[0]))if(!r.some(y=>(x&y)===y))r.push(x);return r};
 const power=x=>vals(x).some(pow);
 let singleton=N.map(a=>mask(a.map(x=>x+2))),Smin=min(singleton),Sp=min(Smin.flatMap(x=>Smin.map(y=>sum(x,y))));
 let gap=0,margin=Infinity,seed=Infinity;
 for(let x of singleton){let a=vals(x);gap=Math.max(gap,...a.slice(1).map((v,i)=>v-a[i]));margin=Math.min(margin,a.at(-1)-2*a[0])}
 for(let x of Sp){let a=vals(x),w=-Infinity;for(let i=0,j=0;i<a.length;i=j+1){j=i;while(j+1<a.length&&a[j+1]===a[j]+1)j++;if(a[j]-a[i]>=gap-1)w=Math.max(w,a[j]-2*a[i])}seed=Math.min(seed,w)}
 if(margin<0||seed<0)throw Error("singleton forest");
 let parallels=0;for(let i=0;i<N.length;i++)for(let j=i;j<N.length;j++)for(let c=2;c<=4;c++){parallels++;if(!power(sum(mask(N[i]),mask(N[j]))<<BigInt(c)))throw Error("parallel")}
 let real=[];for(let d in raw)for(let a of raw[d])if(!(d==="3"&&a.length===1&&a[0]===0))for(let L of N)real.push(mask(L.flatMap(i=>a.map(j=>i+j+2))));
 let direct=min([1,2].flatMap(c=>N.map(x=>mask(x.map(a=>a+c))))),C=min([...real,...direct.flatMap(x=>direct.map(y=>sum(x,y)))]),P=[...new Set(C.flatMap(x=>C.map(y=>sum(x,y))))],F=[...new Set(P.flatMap(x=>P.map(y=>sum(x,y))))],rows=C.map(vals);
 if(C.length!==21||P.length!==178||F.length!==2087||P.some(x=>!power(x))||F.some(x=>{let a=vals(x);return a.length!==a.at(-1)-a[0]+1}))throw Error("unit arithmetic");
 let maxGap=Math.max(...rows.map(a=>Math.max(...a.slice(1).map((x,i)=>x-a[i])))),width=Math.min(...F.map(x=>{let a=vals(x);return a.at(-1)-a[0]}));
 if(width<maxGap-1||rows.some(a=>a.at(-1)<15||a[0]>21||2*a.at(-1)<3*a[0]+8||2*a.at(-1)<5*a[0]-16))throw Error("interval envelope");
 return{safe,designated,residualTurns:N,contacts,singleton:{gap,margin,seed},parallels,units:rows,pairMasks:P.length,fourMasks:F.length,width,maxGap};
}
console.log(JSON.stringify(run(raw,witness.Q,data),null,2));
