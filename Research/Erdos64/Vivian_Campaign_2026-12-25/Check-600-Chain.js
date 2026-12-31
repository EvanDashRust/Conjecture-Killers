// Physical path controls for hexagon-chain stations/switches and ordinary triples.
"use strict";
const ok=(x,s)=>{if(!x)throw Error(s);};
let seed=6002026;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
let counts={chains:0,triples:0,cycles:0,paths:0,stationPairs:0,physicalAdjustments:0,disjointBlockTests:0};
for(let test=0;test<2000;test++){
 let S=8+rand(50),h=2+rand(12),nv=h,adj=new Map(),cells=[],labels=Array.from({length:h},(_,i)=>i);
 function edge(x,y){if(!adj.has(x))adj.set(x,new Set());if(!adj.has(y))adj.set(y,new Set());adj.get(x).add(y);adj.get(y).add(x);}
 let polys=0;
 for(let j=0;j<S;j++){
   if(rand(3)===0){
     let v=nv++,k=labels[rand(h)];edge(v,k);cells.push({p:[v],last:v,first:v,poly:false,arm:k});continue;
   }
   let vs=Array.from({length:6},()=>nv++);for(let i=0;i<6;i++)edge(vs[i],vs[(i+1)%6]);edge(vs[0],vs[2]);
   let pair=[[1,3],[1,5],[3,5]][rand(3)],ports=[1,3,4,5].filter(x=>!pair.includes(x));
   let kmap=new Map(ports.map(i=>[vs[i],labels[rand(h)]]));for(let [v,k]of kmap)edge(v,k);
   let x=vs[pair[0]],y=vs[pair[1]],paths=[],seen=new Set([x]),p=[x],local=new Set(vs);
   function dfs(v){if(v===y){paths.push([...p]);return;}for(let w of adj.get(v))if(local.has(w)&&!seen.has(w)){seen.add(w);p.push(w);dfs(w);p.pop();seen.delete(w);}}dfs(x);
   let station=(polys++%2===0),obj={first:x,last:y,poly:true,station};
   if(station){obj.p=paths.find(p=>p.some(v=>kmap.has(v)));ok(obj.p,"reference visits mark");obj.base=obj.p.find(v=>kmap.has(v));obj.arm=kmap.get(obj.base);}
   else{paths.sort((a,b)=>a.length-b.length);obj.p=paths[0];obj.alt=paths.find(p=>p.length===obj.p.length+1);ok(obj.alt,"unit adjustment");}
   cells.push(obj);
 }
 for(let j=1;j<S;j++)edge(cells[j-1].last,cells[j].first);
 let baseline=[],stations=[],runs=[],r=[];
 for(let j=0;j<S;j++){
   let c=cells[j],pos=baseline.length;
   // Seam is the edge between final old path vertex and first new one.
   baseline.push(...c.p);if(c.station)stations.push({j,pos:pos+c.p.indexOf(c.base),base:c.base,k:c.arm});
   if(c.poly){if(r.length)runs.push(r);r=[];}else r.push(j);
 }
 if(r.length)runs.push(r);
 function valid(p){let same=p[0]===p[p.length-1],q=same?p.slice(0,-1):p;ok(new Set(q).size===q.length,"simple actual path");for(let i=1;i<p.length;i++)ok(adj.get(p[i-1]).has(p[i]),"actual seam or arm");}
 let interiors=new Set();
 for(let run of runs)for(let j=0;j+2<run.length;j+=3){
   let a=cells[run[j]],b=cells[run[j+1]],c=cells[run[j+2]],p=[a.arm,a.first,b.first,c.first,c.arm];valid(p);ok(p.length-1===4,"triple price");counts.triples++;
   for(let v of p.slice(1,-1)){ok(!interiors.has(v),"triples disjoint");interiors.add(v);}
 }
 function make(a,b,u){
   let p=[a.k], v0=cells[a.j], v1=cells[b.j];
   p.push(...v0.p.slice(v0.p.indexOf(a.base)));
   let switches=0;
   for(let j=a.j+1;j<b.j;j++){let c=cells[j];if(c.alt&&switches<u){p.push(...c.alt);switches++;}else p.push(...c.p);}
   p.push(...v1.p.slice(0,v1.p.indexOf(b.base)+1),b.k);
   ok(switches===u,"enough unit increments");ok(p.length-1===b.pos-a.pos+2+u,"actual price formula");valid(p);return p;
 }
 for(let i=0;i<stations.length;i++)for(let j=i+1;j<stations.length;j++){
   let a=stations[i],b=stations[j];counts.stationPairs++;
   for(let u of [0,rand(j-i+1),j-i]){
      let p=make(a,b,u);counts.physicalAdjustments++;if(p[0]===p[p.length-1])counts.cycles++;else counts.paths++;
   }
 }
 let used=new Set();for(let j=0;j+2<stations.length;j+=3){let p=make(stations[j],stations[j+2],1);for(let v of p.slice(1,-1)){ok(!used.has(v),"marker blocks private");used.add(v);}counts.disjointBlockTests++;}
 counts.chains++;
}
console.log(JSON.stringify(counts,null,2));
