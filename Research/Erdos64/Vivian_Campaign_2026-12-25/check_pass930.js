// Pass930 exact menus, short connector exclusions and independent interval rules.
const assert=(b,m)=>{if(!b)throw Error(m)};
let pairMenus=0,tableEntries=0,seedCases=0,rigidCases=0;
for(const mask of [0,1,2]){
 const n=mask?6:5,g=Array.from({length:n},()=>[]),edge=(a,b)=>{g[a].push(b);g[b].push(a);};
 for(let i=0;i<5;i++)edge(i,(i+1)%5);if(mask===1){edge(5,1);edge(5,2);}if(mask===2){edge(5,2);edge(5,3);}
 const deleted=mask===1?4:mask===2?0:-1;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const L=new Set();function dfs(q){if(q.at(-1)===j){L.add(q.length-1);return;}for(const x of g[q.at(-1)])if(!q.includes(x))dfs(q.concat(x));}dfs([i]);
  const a=[...L].sort((x,y)=>x-y);
  if(i!==deleted&&j!==deleted){assert(a[0]<=2,"distance3 survived");
   assert(a.join(",")==="1,4"&&mask===0||a.some((x,i)=>a[i+1]===x+1),"no flexible consecutive menu");
   assert(a.every((x,i)=>!i||x-a[i-1]<=3),"gap");pairMenus++;}
 }
}
const M={p:[[2,5],[3,4]],c:[[3,4],[2,5]],w:[[3,4],[3,4]],u:[[3,4,5,6],[4,5]],z:[[4,5],[3,4,5,6]]};
const names=Object.keys(M),expected=[["3","4","","",""],["4","3","","",""],["","","3,4","",""],["","","","","10"],["","","","10",""]];
for(let i=0;i<5;i++)for(let j=0;j<5;j++){
 const S=new Set();for(let h=0;h<2;h++)for(let k=0;k<2;k++)for(const a of M[names[i]][h])for(const b of M[names[j]][k])S.add(a+b+(h!==k?3:0));
 const d=Array.from({length:10},(_,i)=>i+1).filter(d=>![...S].some(e=>[4,8,16,32].includes(d+e)));
 assert(d.join(",")===expected[i][j],"connector matrix");tableEntries++;
}
const menus=[[1,4],[1,4,5],[2,3],[2,3,4],[2,3,4,5],[1,2,4],[1,2,5]];
let seed=871;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
function add(S,L){return new Set([...S].flatMap(a=>L.map(b=>a+b)));}
for(let t=0;t<1500;t++){
 const k=7+rnd()%18,A=Array.from({length:k},()=>menus[rnd()%menus.length]),early=A.flatMap((a,i)=>a[1]===a[0]+1?[i]:[]),late=A.flatMap((a,i)=>a.join(",")==="1,4,5"?[i]:[]);
 let flex=early.concat(late);if(flex.length<2)continue;
 const seeds=early.slice(0,2);for(const i of late)if(seeds.length<2)seeds.push(i);const L=A.reduce((s,a)=>s+a[0],0),U=A.reduce((s,a)=>s+a.at(-1),0);
 let S=new Set([0]),e=0,f=0;
 for(let i=0;i<k;i++){
  let a=A[i];if(seeds.includes(i)){let j=a.findIndex((x,i)=>a[i+1]===x+1);assert(j>=0,"seed");e+=a[j]-a[0];f+=a.at(-1)-a[j+1];a=a.slice(j,j+2);}
  S=add(S,a);
 }
 assert(e<=6&&f<=6&&L+e<=2*k,"seed slack");for(let x=L+e;x<=U-f;x++)assert(S.has(x),"interval gap");seedCases++;
}
for(let T=4;T<=256;T*=2)for(let k=1;k<=T/2;k++){
 const has=Array.from({length:k+1},(_,i)=>T+k+3*i).includes(2*T);
 assert(has===(4*k>=T&&(T-k)%3===0),"rigid residue");rigidCases++;
}
console.log(JSON.stringify({pairMenus,tableEntries,seedCases,rigidCases}));