const fs=require('fs'),{decode}=require('./apex_paired_packing.js');let b={};let good=[];
for(const x of fs.readFileSync(__dirname+'/apex8_leaf_types.g6','ascii').trim().split(/\s+/)){
 const [n,E]=decode(x);const adj=Array.from({length:n},()=>[]);for(const [u,v] of E){adj[u].push(v);adj[v].push(u);}
 function path(u,seen,k){if(k===8)return adj[u].includes(0);return adj[u].some(v=>!(seen&(1<<v))&&path(v,seen|1<<v,k+1));}
 const k=E.length+':'+Number(path(0,1,1));b[k]=(b[k]||0)+1;if(k.endsWith(':0'))good.push(x);
}
console.log(b);fs.writeFileSync(__dirname+'/apex8_max_leaf_types.g6',good.join('\n')+'\n');
