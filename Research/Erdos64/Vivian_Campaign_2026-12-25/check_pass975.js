// Pass 975: actual core-hub block, cut truncation and rigid slot layout controls.
const ck=(b,m)=>{if(!b)throw Error(m)};
let hosts=0,cycles=0,through=0,cuts=0,trunc=0,rigid=0,slots=0;
for(let n=3;n<=16;n++)for(let mode=0;mode<8;mode++){
 const b=0,c=1,x=2,adj=[[],[],[]];const V=()=>{adj.push([]);return adj.length-1};
 const E=(a,b)=>{ck(a!==b&&!adj[a].includes(b),"simple");adj[a].push(b);adj[b].push(a)};
 const P=(a,b,k)=>{let p=[a];for(let i=1;i<k;i++){let z=V();E(p.at(-1),z);p.push(z)}E(p.at(-1),b);p.push(b);return p};
 let core=P(b,c,n+1),marks=core.slice(1,-1),arms=marks.map((v,i)=>P(x,v,3+(i+mode)%4));
 function reach(s,ban){let q=[s],seen=new Set(q);for(let i=0;i<q.length;i++)for(let w of adj[q[i]])if(!ban.has(w)&&!seen.has(w)){seen.add(w);q.push(w)}return seen}
 ck(reach(b,new Set([x])).size===adj.length-1,"x nonarticulation");hosts++;
 const join=(...p)=>p.reduce((a,b)=>{if(!a.length)return [...b];ck(a.at(-1)===b[0],"join");return a.concat(b.slice(1))},[]);
 const rev=p=>[...p].reverse();
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  let cyc=join(arms[i],core.slice(i+1,j+2),rev(arms[j]));ck(new Set(cyc.slice(0,-1)).size===cyc.length-1,"cycle through distinct arms");cycles++;
  let p=join(core.slice(0,i+2),rev(arms[i]),arms[j],core.slice(j+1));ck(new Set(p).size===p.length&&p[0]===b&&p.at(-1)===c,"genuine through path");through++;
 }
 // If a full arm is not captured by a body with at most two actual exit sites, one of those sites hits its own arm or joint.
 for(let a=0;a<adj.length;a++)for(let b= a+1;b<adj.length;b++)if(a!==x&&b!==x){
  let S=reach(x,new Set([a,b])),lost=0,exc=0;
  for(let p of arms){if(p.slice(1).some(w=>!S.has(w)&&w!==a&&w!==b)){ck(p.includes(a)||p.includes(b),"arm lost without cut at own site");lost++}
   if(p.includes(a)||p.includes(b))exc++;
  }ck(exc<=2&&lost<=2,"two truncations");cuts++;trunc+=lost;
 }
}
// Expanded complete rigid skeletons with formal root marker st and expensive original x-arm per vertex.
for(let k=5;k<=18;k++){
 const s=0,t=1,x=2,adj=Array.from({length:k},()=>[]),arms=[];
 const E=(a,b)=>{ck(!adj[a].includes(b),"simple");adj[a].push(b);adj[b].push(a)};
 for(let a=0;a<k;a++)for(let b=a+1;b<k;b++)if((a!==s||b!==t)&&a!==x&&b!==x)E(a,b);
 for(let w=0;w<k;w++)if(w!==x){let p=[x];for(let d=0;d<3;d++){let u=adj.length;adj.push([]);E(p.at(-1),u);p.push(u)}E(p.at(-1),w);p.push(w);arms.push(p)}
 for(let p of arms){let S=new Set(p.slice(1,-1)),bd=new Set([...S].flatMap(v=>adj[v].filter(w=>!S.has(w))));ck(bd.size===2&&bd.has(x)&&bd.has(p.at(-1)),"actual slot contacts");
  ck(adj[x].filter(w=>S.has(w)).length===1,"single intact slot incidence");slots++;
 }
 rigid++;
}
console.log(JSON.stringify({hosts,cycles,through,cuts,trunc,rigid,slots}));
