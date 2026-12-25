// Verify residual turn data of the actual N6 witness. 
// node N6CompletionObstruction.js
const fs=require("node:fs"),path=require("node:path");
const G=JSON.parse(fs.readFileSync(path.join(__dirname,"Square22PoleWitness.json"),"utf8")).N6;
function menu(i,j){let a=G.p[i],b=G.p[j],S=new Set;function dfs(v,m,l){if(v===b){S.add(l);return}for(let u of G.adj[v])if(!(m&(1n<<BigInt(u))))dfs(u,m|1n<<BigInt(u),l+1)}dfs(a,1n<<BigInt(a),0);return [...S].sort((a,b)=>a-b)}
const A=[2,3,4,10,11,12],B=[5,6,7,8,9,10,11,12],rows=[];
if(new Set(G.p).size!==6)throw Error("non-distinct terminals");
for(let i=2;i<6;i++)for(let j=i+1;j<6;j++){
 const m=menu(i,j),same=(i===2&&j===3)||(i===4&&j===5);
 if(JSON.stringify(m)!==JSON.stringify(same?A:B))throw Error("unexpected turn");
 rows.push({p:[i,j],m});
}
console.log(JSON.stringify(rows,null,2));
