const fs=require("fs");
function run(k){
 const rows=Array.from({length:k},()=>[]), seen=new Uint8Array(100), counts=[],word=[],best=[];
 function bad(x,y){
   seen[x]=1;
   function dfs(u,d){
     for(const v of rows[u])if(!seen[v]){
       if(v===y){const t=d+3;if(!(t&(t-1)))return true;}
       else{seen[v]=1;const res=dfs(v,d+1);seen[v]=0;if(res)return true;}
     }
     return false;
   }
   const res=dfs(x,0);seen[x]=0;return res;
 }
 function go(used){
    const j=word.length;counts[j]=(counts[j]||0)+1;
    if(j>best.length){best.splice(0,best.length,...word);}
    const top=rows.length-1;
    for(let a=0;a<Math.min(k,used+1);a++){
      if(j&&bad(top,a))continue;
      const t=rows.length,near=j?[top,a]:[a];rows.push(near);
      for(const v of near)rows[v].push(t);
      word.push(a);go(Math.max(used,a+1));word.pop();
      for(const v of near)rows[v].pop();rows.pop();
    }
 }
 go(0);
 console.log(JSON.stringify({k,counts,best}));
}
for(const k of process.argv.slice(2))run(+k);
