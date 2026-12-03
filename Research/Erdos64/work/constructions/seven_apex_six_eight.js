const fs=require('fs'),{decode,search}=require('./apex_paired_packing.js');
const all=[];
for(const g6 of fs.readFileSync(__dirname+'/seven_apex_six_leaves.g6','ascii').trim().split(/\s+/)){
 const [n,E]=decode(g6);let by={};search(n,E,8, A=>{
  const leaves=A.reduce((a,b)=>a+(4-b[2]),0);
  by[leaves]=(by[leaves]||0)+1;
  all.push({g6,E,A});
 });
 if(Object.keys(by).length)console.log(g6,JSON.stringify(E),by);
}
fs.writeFileSync(__dirname+'/seven_apex_six_eight_unions.json',JSON.stringify(all));
