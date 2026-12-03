const fs=require("fs");
const rows=JSON.parse(fs.readFileSync(__dirname+"/seven_apex_six_eight_unions.json","utf8"));
function examine({E,A}){
  const n=7; const g=Array.from({length:n+E.length},()=>[]);
  const fresh=()=>{g.push([]);return g.length-1;};
  const add=(x,y)=>{g[x].push(y);g[y].push(x);};
  const pop=(x,y)=>{g[x].pop();g[y].pop();};
  E.forEach(([x,y],i)=>{add(n+i,x);add(n+i,y);});
  const centers=[], parts=Array.from({length:g.length},(_,i)=>i<n?-1:8+i-n), ok=[], deg=[];
  for(const [a,b] of A){
    const x=a<n?fresh():a, y=b<n?fresh():b, z=fresh();
    if(x!==a)add(a,x);if(y!==b)add(b,y);
    for(const t of [x,y,z])parts[t]=centers.length;
    if(x!==a)ok.push(x);if(y!==b)ok.push(y);
    ok.push(z);
    add(x,z);add(z,y);centers.push(z);
  }
  function bad(x,y){
    const seen=new Uint8Array(g.length);seen[x]=1;
    const dfs=(v,k)=>{
      for(const t of g[v])if(!seen[t]){
        if(t===y){const L=k+2;if(!(L&(L-1)))return true;}
        else{seen[t]=1;if(dfs(t,k+1))return true;seen[t]=0;}
      }
      return false;
    }; return dfs(x,0);
  }

  for(let t=n;t<n+E.length;t++)if(parts[t]>=8)ok.push(t);
  let paths=[];
  for(let ti=0;ti<ok.length;ti++)for(let tj=ti+1;tj<ok.length;tj++){
    const x=ok[ti],y=ok[tj];if(parts[x]!==parts[y]&&!bad(x,y))paths.push([x,y]);
  }
  const maxBySpokes={};
  function combinations(start,count){
    if(count===4){
      let found=0; for(const [x,y] of paths)if(!bad(x,y))found++;
      maxBySpokes[found]=(maxBySpokes[found]||0)+1;
      return;
    }
    for(let i=start;i<=centers.length-(4-count);i++)for(let h=0;h<n;h++)if(!bad(centers[i],h)){
      add(centers[i],h);combinations(i+1,count+1);pop(centers[i],h);
    }
  }
  combinations(0,0);
  return {n:paths.length,min:Math.min(...Object.keys(maxBySpokes)),max:Math.max(...Object.keys(maxBySpokes))};
}
let counter={};for(const row of rows){const k=JSON.stringify(examine(row));counter[k]=(counter[k]||0)+1;}
console.log(JSON.stringify(counter));
