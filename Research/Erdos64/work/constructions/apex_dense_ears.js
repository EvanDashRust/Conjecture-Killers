/* Exact closure of dyadic-free simple 2-degenerate graphs with bounded
   2n-m. Every step appends one vertex of degree 0,1,2 to a smaller graph.
   The deficit is monotone, so an empty layer proves termination globally. */
const cp=require("node:child_process");
const fs=require("node:fs");
function decode(row){
 const n=row.charCodeAt(0)-63,g=Array.from({length:n},()=>[]);
 let bit=0,m=0;
 for(let j=1;j<n;j++)for(let i=0;i<j;i++,bit++)
   if((row.charCodeAt(1+Math.floor(bit/6))-63)&(1<<(5-bit%6))){g[i].push(j);g[j].push(i);m++;}
 return [g,m];
}
function append(row,n,ends){
 let bits=[];
 for(let j=0;j<n*(n-1)/2;j++)bits.push(((row.charCodeAt(1+Math.floor(j/6))-63)>>(5-j%6))&1);
 for(let j=0;j<n;j++)bits.push(Number(ends.includes(j)));
 while(bits.length%6)bits.push(0);
 let out=String.fromCharCode(64+n);
 for(let i=0;i<bits.length;i+=6){let v=0;for(let j=0;j<6;j++)v=2*v+bits[i+j];out+=String.fromCharCode(63+v);}
 return out;
}
function closes(g,x,y){
 const seen=new Uint8Array(g.length);seen[x]=1;
 function go(u,k){
  for(const v of g[u])if(!seen[v]){
    if(v===y){const n=k+3;if(!(n&(n-1)))return true;}
    else{seen[v]=1;if(go(v,k+1))return true;seen[v]=0;}
  }return false;
 }
 return go(x,0);
}
function run(D,max){
 let layer=["@"];
 const counts=[];
 for(let n=1;n<=max&&layer.length;n++){
  const by={};const ex=new Set();
  for(const row of layer){
   const [g,m]=decode(row),d=2*n-m;by[d]=(by[d]||0)+1;
   if(d+2<=D)ex.add(append(row,n,[]));
   if(d+1<=D)for(let x=0;x<n;x++)ex.add(append(row,n,[x]));
   for(let y=1;y<n;y++)for(let x=0;x<y;x++)if(!closes(g,x,y))ex.add(append(row,n,[x,y]));
  }
  counts.push(by);console.log(n,layer.length,JSON.stringify(by),ex.size);
  if(ex.size===0){console.log("complete through all orders");break;}
  const child=cp.spawnSync("wsl",["-d","TheoremFactory-Checker","--","sh","-c","cd /tmp/codex-erdos64-constructions-nauty && LD_LIBRARY_PATH=usr/lib/x86_64-linux-gnu:usr/lib usr/bin/nauty-labelg -qg"],{input:[...ex].join("\n")+"\n",encoding:"utf8",maxBuffer:256*1024*1024});
  if(child.status!==0)throw Error(child.stderr);
  layer=[...new Set(child.stdout.trim().split(/\s+/))];
 }
 fs.writeFileSync(__dirname+"/apex_ear_counts_"+D+".json",JSON.stringify(counts));
}
run(Number(process.argv[2]),Number(process.argv[3]||30));
