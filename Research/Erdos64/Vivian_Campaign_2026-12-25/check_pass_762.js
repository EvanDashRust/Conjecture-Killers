// Pass759 local template and middle-deletion controls.
// Every test is supplementary to the structural proof.
function add(g,a,b){g[a].push(b);g[b].push(a)}
function rem(g,a,b){g[a].splice(g[a].indexOf(b),1);g[b].splice(g[b].indexOf(a),1)}
function pathLen(g,a,b,l){let seen=Array(g.length).fill(false);seen[a]=true;
 function go(x,d){if(x===b)return d===l;if(d>=l)return false;
  for(let y of g[x])if(!seen[y]){seen[y]=true;if(go(y,d+1))return true;seen[y]=false}return false}
 return go(a,0)
}
function shapeSingle(leaves,petals,branches){
 let g=Array.from({length:5},()=>[]);for(let i=0;i<4;i++)add(g,i,i+1);
 let depths=Array(5).fill(-1);function v(d){g.push([]);depths.push(d);return g.length-1}
 let a=v(1);add(g,0,a);
 for(let i=0;i<leaves;i++)add(g,a,v(2));
 for(let i=0;i<petals;i++){let b=v(2),c=v(2);add(g,a,b);add(g,a,c);add(g,b,c)}
 for(let k of branches){let b=v(2);add(g,a,b);for(let i=0;i<k;i++)add(g,b,v(3))}
 return {g,depths}
}
function shapeDouble(l,r){
 let g=Array.from({length:5},()=>[]);for(let i=0;i<4;i++)add(g,i,i+1);
 let depths=Array(5).fill(-1);function v(d){g.push([]);depths.push(d);return g.length-1}
 let a=v(1),b=v(1);add(g,0,a);add(g,0,b);add(g,a,b);
 for(let i=0;i<l;i++)add(g,a,v(2));
 for(let i=0;i<r;i++)add(g,b,v(2));
 return {g,depths}
}
let templates=[];for(let l=0;l<=3;l++)for(let t=0;t<=2;t++)for(let p of [[],[1],[2],[3],[1,1],[1,2],[2,2],[1,1,1]])templates.push(shapeSingle(l,t,p));
for(let l=0;l<=3;l++)for(let r=0;r<=3;r++)templates.push(shapeDouble(l,r));

let checked=0,contactCases=0,complete=0,examples=[];
for(let {g,depths} of templates){
 let possible=[];for(let i=5;i<g.length;i++)if(depths[i]!==2)possible.push(i);
 for(let bits=0;bits<(1<<possible.length);bits++){
  let M=new Set([0]);for(let j=0;j<possible.length;j++)if(bits&(1<<j))M.add(possible[j]);
  function forbiddenMarks(){for(let i=0;i<g.length;i++){let cnt=g[i].filter(v=>M.has(v)).length;if(cnt>=2)return true}return false}
  if(forbiddenMarks())continue;checked++;
  function go(i){if(i===g.length){
    let dist=Array(g.length).fill(Infinity),q=[...M];for(let v of M)dist[v]=0;for(let j=0;j<q.length;j++)for(let w of g[q[j]])if(dist[w]===Infinity){dist[w]=dist[q[j]]+1;q.push(w)}
    if(dist.slice(0,5).some((v,j)=>v!==j))return;
    complete++;
    if(g.length!==7||!M.has(5)||M.has(6)||!g[5].includes(0)||!g[5].includes(6)||!g[6].includes(2)||!g[6].includes(3))throw Error("unexpected marked pocket "+JSON.stringify(g));
    examples.push(g.map(a=>a.slice()));return}
    let max=M.has(i)?1:depths[i]+1;
    for(let m=0;m<(1<<max);m++){let opt=[];for(let j=1;j<=max;j++)if(m&(1<<(j-1)))opt.push(j);
       if(g[i].length+opt.length<(M.has(i)?2:3))continue;contactCases++;
       let used=[],ok=true;for(let j of opt){if(pathLen(g,i,j,3)||pathLen(g,i,j,7)){ok=false;break}add(g,i,j);used.push(j);if(forbiddenMarks()){ok=false;break}}
       if(ok)go(i+1);for(let j of used)rem(g,i,j)
    }
  }
  go(5)
 }
}
console.log("rooted marked pocket templates",templates.length,"compatible marked masks",checked,"contact cases",contactCases);
console.log("completed local pockets",complete,JSON.stringify(examples));
console.log("PASS");