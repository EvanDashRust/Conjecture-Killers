function replayModels(){
const pos=[0,0,1,2,3,3],cuts=[];for(let c=1;c<64;c+=2){let n=0;for(let i=0;i<6;i++)n+=c>>i&1;if(n===3)cuts.push(c)}
const power=l=>l>=4&&(l&(l-1))===0;
function expand(n,es){let adj=Array.from({length:n},()=>[]);function edge(a,b){adj[a].push(b);adj[b].push(a)}for(const [a,b,w] of es){let v=a;for(let i=1;i<w;i++){const u=adj.length;adj.push([]);edge(v,u);v=u}edge(v,b)}return adj}
function cycles(g){const lens=new Set();let count=0;const inPath=new Uint8Array(g.length);for(let s=0;s<g.length;s++){inPath[s]=1;function dfs(u,l,first){for(const v of g[u]){if(v===s){if(l>=3&&first<u){lens.add(l);count++}continue}if(v<s||inPath[v])continue;inPath[v]=1;dfs(v,l+1,first<0?v:first);inPath[v]=0}}dfs(s,1,-1);inPath[s]=0}return {lengths:[...lens].sort((a,b)=>a-b),count}}
function exteriorPowers(links){const g=expand(6,links),p=[];for(let a=0;a<6;a++)for(let b=a+1;b<6;b++){let seen=new Uint8Array(g.length);seen[a]=1;function dfs(u,l){if(u===b){if(power(l+2))p.push([a,b,l+2]);return}for(let v of g[u])if(!seen[v]){seen[v]=1;dfs(v,l+1);seen[v]=0}}dfs(a,0)}return p}
const models=[
{name:"single triangle",links:[[0,2,2],[2,3,6],[0,3,14]]},
{name:"pair-only",links:[[0,3,34],[1,5,26],[1,4,38],[3,5,22],[2,5,26],[3,4,34]]}];
return models.map(({name,links})=>{const orig=expand(10,links.concat([[6,7,1],[7,8,1],[8,9,1]],pos.map((v,i)=>[i,6+v,1]))),oc=cycles(orig),quotients=cuts.map(m=>cycles(expand(8,links.concat(pos.map((_,i)=>[i,6+(m>>i&1),1])))).lengths.filter(power));if(oc.lengths.some(power)||quotients.some(x=>!x.length))throw Error("model");const singles=exteriorPowers(links);if(name==="pair-only"&&singles.length)throw Error("single found");return{name,links,order:orig.length,original:oc,singles,quotients}})
}
if(typeof module!=="undefined")module.exports=replayModels;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(replayModels(),null,2));
