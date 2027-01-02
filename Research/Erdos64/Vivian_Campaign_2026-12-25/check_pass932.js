// Pass932 literal root pairs, actual hub paths and meeting-path exclusions.
const assert=(b,m)=>{if(!b)throw Error(m)};
let pairs=0,eligible=0,witnessPaths=0,flanks=0;
for(const mask of [0,1,2]){
 const names=["v","p","w","c","b","s","y",...(mask===1?["u"]:mask===2?["z"]:[])];
 const g=names.map(()=>[]),edge=(a,b)=>{let x=names.indexOf(a),y=names.indexOf(b);g[x].push(y);g[y].push(x);};
 for(let i=0;i<5;i++)edge(names[i],names[(i+1)%5]);edge("s","v");edge("y","b");if(mask===1){edge("u","p");edge("u","w");}if(mask===2){edge("z","c");edge("z","w");}
 const contacts=mask===0?["p","w","c"]:mask===1?["v","p","w","c","u"]:["p","w","c","b","z"];
 const expected=mask===0?["cp"]:mask===1?["cp","pu","uw","vw"]:["bw","cp","cz","wz"];
 const found=[];
 for(let i=0;i<contacts.length;i++)for(let j=i+1;j<contacts.length;j++){
  const a=names.indexOf(contacts[i]),b=names.indexOf(contacts[j]),P=new Set();
  function f(q){if(q.at(-1)===b){P.add(q.length-1);return;}for(const z of g[q.at(-1)])if(z!==5&&z!==6&&!q.includes(z))f(q.concat(z));}f([a]);pairs++;
  if(!P.has(4)){found.push([contacts[i],contacts[j]].sort().join(""));eligible++;}
 }
 assert(found.sort().join(",")===expected.sort().join(","),"root pair enumeration");
 function check(Q,n){assert(Q.length-1===n&&new Set(Q).size===Q.length&&Q.slice(1).every((z,i)=>g[names.indexOf(Q[i])].includes(names.indexOf(z))),"actual route");witnessPaths++;}
 check(["s","v","p"],2);check(["c","b","y"],2);
 if(mask===1){check(["s","v","p"],2);check(["u","w","c","b","y"],4);check(["s","v","p","u"],3);check(["w","c","b","y"],3);check(["w","u","p","v","b","y"],5);}
 if(mask===2){check(["s","v","p","w","z"],4);check(["c","b","y"],2);check(["s","v","p","w"],3);check(["z","c","b","y"],3);check(["w","z","c","b","v","s"],5);}
}
// Verify the only required short-cross pairs using certified minimal menus and spare prices 3,6.
const A={p:[[2,5],[3,4]],c:[[3,4],[2,5]],w:[[3,4],[3,4]]};
for(const [x,y,max] of [["p","c",6],["p","w",5],["c","w",5],["w","w",4]]){
 let E=new Set();for(let h=0;h<2;h++)for(let k=0;k<2;k++)for(const a of A[x][h])for(const b of A[y][k])for(const q of h===k?[0]:[3,6])E.add(a+b+q);
 for(let d=1;d<=max;d++){assert([...E].some(a=>[4,8,16,32].includes(a+d)),"missed flank exclusion");flanks++;}
}
console.log(JSON.stringify({pairs,eligible,witnessPaths,flanks}));