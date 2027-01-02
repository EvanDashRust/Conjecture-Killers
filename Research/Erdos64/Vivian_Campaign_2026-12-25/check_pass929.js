// Pass929 exhaustive small cell tables and exact contraction degree controls.
const assert=(b,m)=>{if(!b)throw Error(m)};
let menus=0,common=0,cross=0,opposite=0,degree=0;
function cell(mask){
 let names=["v","p","w","c","b","s","y",...(mask&1?["u"]:[]),...(mask&2?["z"]:[])],g=names.map(()=>[]);
 function e(a,b){a=names.indexOf(a);b=names.indexOf(b);g[a].push(b);g[b].push(a);}
 for(let i=0;i<5;i++)e(names[i],names[(i+1)%5]);e("v","s");e("b","y");
 if(mask&1){e("u","p");e("u","w");}if(mask&2){e("z","c");e("z","w");}
 const contacts=names.filter(x=>!["v","b","s","y"].includes(x)),data={};
 for(const x of contacts){data[x]=[];
  for(const h of [5,6]){const L=new Set();function dfs(q){if(q.at(-1)===h){L.add(q.length-1);return;}for(const z of g[q.at(-1)])if(!q.includes(z)&&(z!==5&&z!==6||z===h))dfs(q.concat(z));}dfs([names.indexOf(x)]);data[x].push(L);menus++;}
 }
 for(let i=0;i<contacts.length;i++)for(let j=i+1;j<contacts.length;j++){
  const a=contacts[i],b=contacts[j],x=names.indexOf(a),y=names.indexOf(b);
  const shared=g[x].some(z=>z!==5&&z!==6&&g[y].includes(z));
  assert(shared||(a==="p"&&b==="w"&&!(mask&1))||(a==="w"&&b==="c"&&!(mask&2)),"uncovered shared pair");common++;
 }
 return data;
}
const arr=[0,1,2,3].map(cell),min={p:[[2,5],[3,4]],c:[[3,4],[2,5]],w:[[3,4],[3,4]],u:[[3,4,5,6],[4,5]],z:[[4,5],[3,4,5,6]]};
for(const d of arr)for(const [x,sets] of Object.entries(d))for(let h=0;h<2;h++)for(const a of min[x][h])assert(sets[h].has(a),"minimal path menu");
for(const data1 of arr)for(const data2 of arr)for(const x of Object.keys(data1))for(const y of Object.keys(data2)){
 const set=new Set();for(let h=0;h<2;h++)for(let k=0;k<2;k++)for(const a of min[x][h])for(const b of min[y][k])set.add(a+b+(h===k?0:3));
 assert(set.has(7),"no edge closure");assert(set.has(6)||set.has(14),"no common-foot closure");if(!set.has(6)){assert(x==="u"&&y==="z"||x==="z"&&y==="u","unexpected exceptional");opposite++;}cross++;
}
for(let t=0;t<=2;t++)for(let defect=0;defect<=1;defect++)for(let slack=0;slack<=15;slack++){
 const d=3*(5+t)-defect+(t===2?1:0)+slack-2*(5+2*t);
 assert(d-1>=3-defect,"single hub delete");if(t===0)assert(d-2>=3-defect,"bare double delete");degree++;
}
console.log(JSON.stringify({menus,common,cross,opposite,degree}));