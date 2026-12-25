// Exact active four-port signatures of weak-turn order-14 first-square poles.
// Input: explicit order-six Q4 representative, whose full signature is unique.
const fs=require("node:fs"),path=require("node:path"),Q=JSON.parse(fs.readFileSync(path.join(__dirname,"Square22PoleWitness.json"),"utf8")).Q;
function run(Q){
const S={adj:[[]],p:[0,0,0]},pair=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],match=[[0,5],[1,4],[2,3]];
function ring(G){let adj=[],p=[];for(let q of G){let off=adj.length;p.push(q.p.map(a=>a+off));for(let a of q.adj)adj.push(a.map(b=>b+off))}for(let i=0;i<G.length;i++){let a=p[i][1],b=p[(i+1)%G.length][0];adj[a].push(b);adj[b].push(a)}return {adj,p:p.flatMap(a=>a.slice(2))}}
function paths(G,i,j){let a=G.p[i],b=G.p[j],P=new Map;function r(v,m,l){if(v===b){P.set(m,l);return}for(let u of G.adj[v])if(!(m&(1n<<BigInt(u))))r(u,m|1n<<BigInt(u),l+1)}r(a,1n<<BigInt(a),0);return [...P]}
const menu=(G,i,j)=>[...new Set(paths(G,i,j).map(x=>x[1]))].sort((a,b)=>a-b),sum=(a,b)=>[...new Set(a.flatMap(x=>b.map(y=>x+y)))].sort((a,b)=>a-b),pow=x=>x>=4&&!(x&(x-1)),perms=r=>r.length?r.flatMap((x,i)=>perms(r.filter((_,j)=>j!==i)).map(p=>[x,...p])):[[]];
const perm=perms([0,1,2,3]);let O=[];for(let i=0;i<Q.p.length;i++)for(let j=0;j<Q.p.length;j++)if(i!==j)O.push({adj:Q.adj,p:[Q.p[i],Q.p[j],...Q.p.filter((_,k)=>k!==i&&k!==j)]});
let R=new Map,safe=0,designated=0;
for(let q of O)for(let r of O)for(let src of [[S,S,q,r],[S,q,S,r]]){
 if(src.map(z=>menu(z,0,1)).reduce(sum,[4]).some(pow))continue;safe++;let G=ring(src);
 let P=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>i===j?[]:paths(G,i,j)));
 for(let a=0;a<6;a++)for(let b=a+1;b<6;b++){
 let m=[...new Set(P[a][b].map(x=>x[1]))].sort((a,b)=>a-b);if(m.at(-1)-2*m[0]>1)continue;designated++;
 let rem=[0,1,2,3,4,5].filter(x=>x!==a&&x!==b),best=null,W;
 for(let p of perm){let F=pair.map(([i,j])=>P[rem[p[i]]][rem[p[j]]]),M=F.map(a=>[...new Set(a.map(x=>x[1]))].sort((a,b)=>a-b)),D=match.map(([i,j])=>{let s=new Set;for(let [a,x] of F[i])for(let [b,y] of F[j])if(!(a&b))s.add(x+","+y);return [...s].sort()});let k=JSON.stringify([M,D]);if(best===null||k<best){best=k;W={M,D,p:p.map(i=>rem[i])}}}
 let z=R.get(best);if(!z){z={M:W.M,D:W.D,used:new Set,count:0,G:{adj:G.adj,p:[G.p[a],G.p[b],...W.p.map(i=>G.p[i])]}};R.set(best,z)}z.used.add(m.join(","));z.count++;
 }}
let profiles=[...R.values()].map(z=>({...z,used:[...z.used]}));
if(safe!==88||designated!==116||profiles.length!==17)throw Error("family counts");
return {safe,designated,profiles};
}
console.log(JSON.stringify(run(Q),null,2));
