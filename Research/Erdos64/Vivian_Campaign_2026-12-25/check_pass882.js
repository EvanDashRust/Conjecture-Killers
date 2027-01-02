// Pass 882 finite cycle-partition and colored core selection checks.
const A=(x,m)=>{if(!x)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
let seed=882;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let cores=0,fixtures=0,old=0,internal=0,cross=0,one=0,two=0;
for(let test=0;test<12000;test++){
 const t=1+R(8),n0=2*t+2+R(10),n1=2*t+2+R(10),n=n0+n1;
 const colors=range(n).map(i=>i<n0?0:1);
 const inc=range(n).map(()=>{const a=range(t).map(()=>R(4)?0:1+R(3));if(a.every(x=>!x))a[R(t)]=1;return a});
 let I=new Set(range(n)),seen=new Set(),drop=0;
 for(;;){let h=-1;for(let k=0;k<t;k++)if(!seen.has(k)&&[...I].reduce((s,i)=>s+inc[i][k],0)<3){h=k;break}
  if(h<0)break;seen.add(h);for(const i of [...I])if(inc[i][h]){I.delete(i);drop++}
 }
 A(drop<=2*t,"peeling");
 for(const c of [0,1])A([...I].filter(i=>colors[i]===c).length>=2,"colored core survives");
 const C=new Set();
 for(let h=0;h<t;h++){let total=[...I].reduce((s,i)=>s+inc[i][h],0);if(!total)continue;
  let z=0;for(const i of I)if(inc[i][h]){C.add(i);z+=inc[i][h];if(z>=3)break}A(z>=3,"hub repair");
 }
 for(const c of [0,1])for(const i of I){if([...C].filter(j=>colors[j]===c).length>=2)break;if(colors[i]===c)C.add(i)}
 A(C.size<=3*t+4,"colored support budget");
 for(let h=0;h<t;h++){const d=[...C].reduce((s,i)=>s+inc[i][h],0);A(d===0||d>=3,"hub degree")}
 cores++;
}
function test(k0,k1,t,branchLength,bankLength){
 const k=k0+k1,cent=[k+t,k+t+1];let n=k+t+2,E=[];
 const add=(u,v,tag)=>E.push({u,v,tag});
 for(let i=0;i<k;i++)for(let h=0;h<t;h++)if(R(2)){let v=n++;add(i,v,"old");add(v,k+h,"old")}
 function chain(v,end,num,tag){
  for(let q=0;q<num;q++){
   const w=n++,x=n++;add(v,w,tag+"pole:"+q);add(v,x,tag+"pole:"+q);add(x,w,tag+"pole:"+q);
   const u=q===num-1?end:n++;add(w,u,tag+"link");v=u;
  }
 }
 for(let i=0;i<k;i++){
  const c=i<k0?0:1;
  if(!branchLength[i])add(i,cent[c],"arm:"+c+":"+i+":link");
  else chain(i,cent[c],branchLength[i],"arm:"+c+":"+i+":");
 }
 if(!bankLength)add(cent[0],cent[1],"bank:link");else chain(cent[0],cent[1],bankLength,"bank:");
 const adj=range(n).map(()=>[]);E.forEach((e,id)=>{adj[e.u].push([e.v,id]);adj[e.v].push([e.u,id])});
 for(let a=0;a<n;a++){
  const V=[a],S=new Set([a]),es=[];
  function dfs(v){
   for(const [w,id] of adj[v]){
    if(w===a){if(V.length<3||V[1]>=V.at(-1))continue;
     const tags=[...es,id].map(i=>E[i].tag);
     const o=tags.filter(x=>x==="old").length;
     if(o===tags.length){old++;continue}
     if(!o){A(tags.every(x=>x===tags[0]&&x.includes("pole")),"one template block cycle");internal++;continue}
     const hasBank=tags.some(x=>x.startsWith("bank:")),used=[0,1].map(c=>new Set(tags.filter(x=>x.startsWith("arm:"+c+":")).map(x=>+x.split(":")[2])));
     let changes=0;for(let i=0;i<tags.length;i++)if((tags[i]==="old")!==(tags[(i+1)%tags.length]==="old"))changes++;
     if(hasBank){A(used.every(s=>s.size===1)&&changes===2&&cent.every(z=>S.has(z)),"one cross passage");cross++}
     else{const count=used.filter(s=>s.size).length;A(used.every(s=>s.size===0||s.size===2),"side passage pairs");A(changes===2*count,"old segments");if(count===1)one++;else{A(count===2,"two side passages");two++}}
    }else if(w>a&&!S.has(w)){S.add(w);V.push(w);es.push(id);dfs(w);es.pop();V.pop();S.delete(w)}
   }
  }dfs(a)
 }
 fixtures++;
}
for(let j=0;j<90;j++){const n0=2+R(2),n1=2+R(2),t=2+R(2);test(n0,n1,t,range(n0+n1).map(()=>R(2)),R(3))}
console.log("colored core controls "+cores+", graph fixtures "+fixtures);
console.log("cycles: old "+old+", template internal "+internal+", one cross "+cross+", one side "+one+", two sides "+two);
console.log("PASS: exact single central-bank traversal or disjoint side cycle passages");
