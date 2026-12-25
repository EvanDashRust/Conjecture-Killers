// Exhaust all physical representatives of the order-14 first-square N6 narrow turn.
// The full old signature catalogue has a unique order-6 Q4 state;
// Square22PoleWitness.json provides its physical representative.
const fs=require("node:fs"),path=require("node:path"),raw=JSON.parse(fs.readFileSync(path.join(__dirname,"CorrectedTurnMenus.json"),"utf8"));
const P=JSON.parse(fs.readFileSync(path.join(__dirname,"Square22PoleWitness.json"),"utf8"));
const narrow=JSON.parse(fs.readFileSync(path.join(__dirname,"NewSquareMenus-6.json"),"utf8")).all.find(r=>r[0]==="60");
if(!narrow||narrow[1]!==14||narrow[2]!==14||raw[6].some(a=>a.join(",")==="5,6"))throw Error("narrow-frontier metadata");
function run(Q){
 const S={adj:[[]],p:[0,0,0]};
 function ring(G){let adj=[],p=[];for(let q of G){let off=adj.length;p.push(q.p.map(a=>a+off));for(let a of q.adj)adj.push(a.map(b=>b+off))}for(let i=0;i<G.length;i++){let a=p[i][1],b=p[(i+1)%G.length][0];adj[a].push(b);adj[b].push(a)}return {adj,p:p.flatMap(a=>a.slice(2))}}
 function paths(G,i,j){let a=G.p[i],b=G.p[j],P=new Map;function r(v,m,l){if(v===b){P.set(m,l);return}for(let u of G.adj[v])if(!(m&(1n<<BigInt(u))))r(u,m|1n<<BigInt(u),l+1)}r(a,1n<<BigInt(a),0);return [...P]}
 const menu=(G,i,j)=>[...new Set(paths(G,i,j).map(x=>x[1]))].sort((a,b)=>a-b);
 const sum=(a,b)=>[...new Set(a.flatMap(x=>b.map(y=>x+y)))].sort((a,b)=>a-b),pow=x=>x>=4&&!(x&(x-1));
 let O=[];for(let i=0;i<Q.p.length;i++)for(let j=0;j<Q.p.length;j++)if(i!==j)O.push({adj:Q.adj,p:[Q.p[i],Q.p[j],...Q.p.filter((_,k)=>k!==i&&k!==j)]});
 const A=[2,3,4,10,11,12],B=[5,6,7,8,9,10,11,12],Bp=[4,6,7,8,9,10,11,12];
 const key=a=>a.join(",");
 let safe=0,designated=0,profiles=new Map;
 for(let q of O)for(let r of O)for(let g of [[S,S,q,r],[S,q,S,r]]){
  if(g.map(z=>menu(z,0,1)).reduce(sum,[4]).some(pow))continue;safe++;let G=ring(g);
  for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)if(key(menu(G,a,b))==="5,6"){
   designated++;
   let rem=[0,1,2,3,4,5].filter(x=>x!==a&&x!==b),pairs=[];
   for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(key(menu(G,rem[i],rem[j]))===key(A))pairs.push([rem[i],rem[j]]);
   if(pairs.length!==2||new Set(pairs.flat()).size!==4)throw Error("A partition");
   let H={adj:G.adj,p:[G.p[a],G.p[b],...pairs.flat().map(i=>G.p[i])]};
   let cross=menu(H,2,4);
   for(let i of [2,3])for(let j of [4,5])if(key(menu(H,i,j))!==key(cross))throw Error("unequal cross turns");
   let type=key(cross)===key(B)?"B":key(cross)===key(Bp)?"Bp":null;if(!type)throw Error("unexpected cross");
   let dis=[];
   for(let pair of [[[2,4],[3,5]],[[2,5],[3,4]]]){
     let z=new Set,ss=new Set;for(let [m,l] of paths(H,...pair[0]))for(let [n,k] of paths(H,...pair[1]))if(!(m&n)){z.add(l+k);ss.add(l+","+k)}
     let sums=[...z].sort((a,b)=>a-b);if(key(sums)!=="10,11,12")throw Error("disjoint cross totals");dis.push({pair,sums,lengthPairs:[...ss].sort()})
   }
   if(!profiles.has(type))profiles.set(type,{type,cross,dis,graph:H});
  }
 }
 if(safe!==88||designated!==4||profiles.size!==2)throw Error("family counts");
 return{safe,designated,profiles:[...profiles.values()]};
}
const result=run(P.Q);
const Bp=result.profiles.find(q=>q.type==="Bp").cross, A=[2,3,4,10,11,12];
const B=result.profiles.find(q=>q.type==="B").cross, pow=x=>x>=4&&!(x&(x-1));
let exceptions=[];
for(let d in raw)for(let [t,L] of [["A",A],["B",B],["Bp",Bp]])for(let M of raw[d])
 if(!L.some(x=>M.some(y=>pow(x+y+2))))exceptions.push({d:Number(d),t,M});
if(exceptions.length!==2||exceptions.some(q=>q.d!==4||q.t!=="A"||!["1,5,6","1,5,6,8,9"].includes(q.M.join(","))))throw Error("variant repeated contact exception");
console.log(JSON.stringify({...result,exceptions},null,2));
