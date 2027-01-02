// Pass 881 finite controls for a star template repair. node check_pass881.js
const A=(x,m)=>{if(!x)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
let seed=881;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let coreCases=0,cores=0,selected=0;
for(let j=0;j<12000;j++){
 const t=1+R(12),m=1+R(45);
 const inc=range(m).map(()=>{const a=range(t).map(()=>R(5)?0:1+R(3));if(a.every(x=>!x))a[R(t)]=1;return a});
 let I=new Set(range(m)),seen=new Set(),drop=0;
 for(;;){let h=-1;for(let j=0;j<t;j++)if(!seen.has(j)&&[...I].reduce((s,i)=>s+inc[i][j],0)<3){h=j;break}
   if(h<0)break;seen.add(h);for(const i of [...I])if(inc[i][h]){I.delete(i);drop++}
 }
 A(drop<=2*t,"peeling bound");coreCases++;
 if(m<=2*t+2)continue;A(I.size>=3,"three regions survive");cores++;
 const chosen=new Set();
 for(let h=0;h<t;h++){
  const total=[...I].reduce((z,i)=>z+inc[i][h],0);if(!total)continue;
  A(total>=3,"core saturated");let d=0;
  for(const i of I)if(inc[i][h]){chosen.add(i);d+=inc[i][h];if(d>=3)break}
  A(d>=3,"selected witnesses");
 }
 for(const i of I){if(chosen.size>=3)break;chosen.add(i)}
 A(chosen.size>=3&&chosen.size<=3*t+3,"selection budget");
 for(let h=0;h<t;h++){const d=[...chosen].reduce((z,i)=>z+inc[i][h],0);A(d===0||d>=3,"chosen hub degree")}
 selected+=chosen.size;
}
let cycles=0,mixed=0,inside=0,old=0,fixtures=0;
function test(k,t,inc,r){
 let n=k+t+1,center=k+t,E=[];const edge=(u,v,tag)=>E.push({u,v,tag});
 for(let i=0;i<k;i++)for(let h=0;h<t;h++)if(inc[i][h]){const w=n++;edge(i,w,"old");edge(w,k+h,"old")}
 const bridgeCount=range(k).map(()=>0);
 // Each template uses serial triangular test blocks. Internal stars are
 // deliberately not presumed full: this tests only exact cycle geometry.
 for(let i=0;i<k;i++){
  let v=i;
  for(let q=0;q<r[i];q++){
   let w=n++,z=n++;edge(v,w,"pole:"+i+":"+q);edge(v,z,"pole:"+i+":"+q);edge(z,w,"pole:"+i+":"+q);
   const u=q===r[i]-1?center:n++;edge(w,u,"bridge:"+i);bridgeCount[i]++;v=u;
  }
 }
 const adj=range(n).map(()=>[]);
 E.forEach((e,id)=>{adj[e.u].push([e.v,id]);adj[e.v].push([e.u,id])});
 for(let start=0;start<n;start++){
  const seen=new Set([start]),vs=[start],es=[];
  function dfs(v){
   for(const [w,id] of adj[v]){
    if(w===start){if(vs.length<3||vs[1]>=vs.at(-1))continue;
     const tags=[...es,id].map(id=>E[id].tag),oldN=tags.filter(x=>x==="old").length;
     cycles++;
     if(oldN===tags.length){old++;continue}
     if(!oldN){A(tags.every(x=>x===tags[0]&&x.startsWith("pole:")),"template-only cycle confined to one pole");inside++;continue}
     mixed++;A(vs.includes(center),"mixed crosses center");
     const branches=new Set(tags.filter(x=>x!=="old").map(x=>+x.split(":")[1]));
     A(branches.size===2,"mixed uses exactly two branches");
     for(const b of branches)A(tags.filter(x=>x==="bridge:"+b).length===bridgeCount[b],"all branch links");
     let changes=0;for(let j=0;j<tags.length;j++)if((tags[j]==="old")!==(tags[(j+1)%tags.length]==="old"))changes++;
     A(changes===2,"one old path");
    }else if(w>start&&!seen.has(w)){seen.add(w);vs.push(w);es.push(id);dfs(w);es.pop();vs.pop();seen.delete(w)}
   }
  }dfs(start)
 }
 fixtures++;
}
for(let i=0;i<60;i++){const k=3+R(3),t=1+R(3),inc=range(k).map(()=>range(t).map(()=>R(2)));test(k,t,inc,range(k).map(()=>1+R(2)))}
let fits=0,order=0;
for(let i=0;i<10000;i++){
 const a=2+R(40),b=2*a+R(50),l=1+R(500),u=2*l+R(5000),r=Math.ceil(l/(2*a));
 if(b*l+2*b*a<=u*a){A(2*r*a>=l&&2*r*b<=u,"fit sufficient");fits++}
 const t=1+R(8),m=3*t+4+R(40),D=2+R(100),s=3+R(40),k=3*t+3;
 if((m-k)*(D-1)>k*(r*s-1)+1){
  for(let k0=3;k0<=k;k0++)A((m-k0)*(D-1)>k0*(r*s-1)+1,"strict order monotone");order++
 }
}
console.log("peeling fixtures "+coreCases+", nonempty large cores "+cores+", chosen arms "+selected);
console.log("star fixtures "+fixtures+", cycles "+cycles+", mixed "+mixed+", internal template "+inside+", old "+old);
console.log("charged-menu sufficient fits "+fits+", strict order controls "+order);
console.log("PASS: sparse 3-core selection, single star passage per mixed cycle, exact charged price budget");
