const fs=require("fs");
const rows=JSON.parse(fs.readFileSync(__dirname+"/seven_apex_six_eight_unions.json","utf8"));
function examine({E,A}){
  const n=7; const g=Array.from({length:n+E.length},()=>[]);
  const fresh=()=>{g.push([]);return g.length-1;};
  const add=(x,y)=>{g[x].push(y);g[y].push(x);};
  const pop=(x,y)=>{g[x].pop();g[y].pop();};
  E.forEach(([x,y],i)=>{add(n+i,x);add(n+i,y);});
  const centers=[];
  for(const [a,b] of A){
    const x=a<n?fresh():a, y=b<n?fresh():b, z=fresh();
    if(x!==a)add(a,x);if(y!==b)add(b,y);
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
  let best=0;
  function go(i,count){if(count+centers.length-i<=best)return;best=Math.max(count,best);if(i===centers.length)return;
    go(i+1,count);
    for(let h=0;h<n;h++)if(!bad(centers[i],h)){
      add(centers[i],h);go(i+1,count+1);pop(centers[i],h);
    }
  }
  go(0,0);return best;
}
let counter={};for(const row of rows){const k=examine(row);counter[k]=(counter[k]||0)+1;}
console.log(JSON.stringify(counter));
