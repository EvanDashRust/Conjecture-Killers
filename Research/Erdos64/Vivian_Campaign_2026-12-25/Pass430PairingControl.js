// Pass 430: independent finite path pairing and full-fan splicing controls.
// node Pass430PairingControl.js
let seed=0x430bacc;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)}
function ok(v,m){if(!v)throw Error(m)}
function shuffle(a){for(let i=a.length-1;i;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
let fanCases=0;
for(let q=0;q<2000;q++){
 const p=10+rnd(200), z=Math.floor(p/2),P=Array.from({length:p+1},(_,i)=>"p"+i);
 let hit=[z];for(let i=1;i<p;i++)if(i!==z&&rnd(6)===0)hit.push(i);
 shuffle(hit);if(rnd(2)===0)hit.unshift(0);
 let Q=[];if(hit[0]!==0)Q.push("a1");for(let i=0;i<hit.length;i++){if(i&&rnd(2)===0)Q.push("q"+i);Q.push(P[hit[i]])}Q.push("a2");
 let pos=new Map(Q.map((v,i)=>[v,i])),indices=[];
 for(let i=0;i<=z;i++)if(pos.has(P[i]))indices.push(i);
 ok(indices.at(-1)===z,"z missing from Q");
 let lengths=[Q.length-1];
 const first=indices[0];
 if(first>0){let u=pos.get(P[first]),piece=Q.slice(u);let path=P.slice(0,first).concat(piece);ok(path.at(-1)==="a2"&&new Set(path).size===path.length,"bad initial splice");lengths.push(path.length-1);}
 for(let j=1;j<indices.length;j++){
  let u=indices[j-1],v=indices[j],left=pos.get(P[u]),right=pos.get(P[v]),arc=P.slice(u,v+1);
  if(left>right){[left,right]=[right,left];arc.reverse();}
  let path=Q.slice(0,left).concat(arc,Q.slice(right+1));
  ok(path[0]===Q[0]&&path.at(-1)===Q.at(-1)&&new Set(path).size===path.length,"bad replacement");lengths.push(path.length-1);
 }
 let H=Math.max(...lengths);ok(z<=H*(H+2),"fan bound");fanCases++;
}
// The exact core pairing transformation, including high multiplicity at one rung.
// Each abstract source has its own disjoint reserve neighborhood.
let trials=0,inputs=0,selected=0,paired=0,maxTargetMultiplicity=0,maxConflictDegree=0;
for(let j=0;j<500;j++){
 let n=80+rnd(100),records=[];
 for(let i=0;i<n;i++){
   let local=rnd(2)?null:1000+i; // unique local touch in source's neighborhood
   let target=rnd(5)?(rnd(2)? 1000:1000+rnd(n)):null;
   if(target===local)target=5000;
   // source and destination are private; color red target, blue local
   records.push({i,local,target,rank:rnd(1e8),source:"s"+i,dest:"d"+i});
 }
 let color=new Map();for(let o of records)for(let r of [o.target,o.local])if(r!==null&&!color.has(r))color.set(r,rnd(2));
 let live=records.filter(o=>(o.target===null||color.get(o.target)===1)&&(o.local===null||color.get(o.local)===0));
 let groups=new Map(),links=[];
 function make(arr,target,app){let touched=new Set(arr.map(x=>x.local).filter(x=>x!==null));if(target!==null)touched.add(target);let source=arr[0].i;
 // one reserved rung per source neighborhood (test sparse conflicts incl high indegree).
 let reserve=1000+source;if(touched.has(reserve))reserve=9000+source;
 links.push({arr,target,app,touched,reserve,source,interval:target===null?null:[arr[0].rank,app?1e8:arr.at(-1).rank]});}
 for(let o of live)if(o.target===null)make([o],null,false);else{if(!groups.has(o.target))groups.set(o.target,[]);groups.get(o.target).push(o);}
 for(let [t,os]of groups){os.sort((a,b)=>a.rank-b.rank);for(let i=1;i<os.length;i++)if(os[i].rank<=os[i-1].rank)os[i].rank=os[i-1].rank+1;maxTargetMultiplicity=Math.max(maxTargetMultiplicity,os.length);
  for(let i=0;i<os.length;i+=2){let sub=os.slice(i,i+2);make(sub,t,sub.length===1);if(sub.length===2)paired++;}
 }
 let byTarget=new Map();for(let l of links){ok(l.touched.size<=3,"too many rungs");if(l.target===null)continue;
  if(!byTarget.has(l.target))byTarget.set(l.target,[]);byTarget.get(l.target).push(l.interval);}
 for(let y of byTarget.values()){y.sort((a,b)=>a[0]-b[0]);for(let i=1;i<y.length;i++)ok(y[i-1][1]<y[i][0],"rung segments overlap");}
 let E=new Map(),adj=links.map(()=>new Set()),owner=new Map();links.forEach((l,i)=>{ok(!owner.has(l.reserve),"reserves overlap");owner.set(l.reserve,i);});
 for(let i=0;i<links.length;i++)for(let r of links[i].touched){let z=owner.get(r);if(z!==undefined&&z!==i){E.set(i<z?i+":"+z:z+":"+i,[i,z]);adj[i].add(z);adj[z].add(i);}}
 ok(E.size<=3*links.length,"not sparse");
 maxConflictDegree=Math.max(maxConflictDegree,...adj.map(a=>a.size));
 // greedy min degree in remaining conflict graph; no high-maximum-degree loss.
 let V=new Set(links.map((_,i)=>i)),good=[];
 while(V.size){let best=-1,deg=Infinity;for(let i of V){let d=[...adj[i]].filter(j=>V.has(j)).length;if(d<deg){best=i;deg=d;}}
  good.push(best);V.delete(best);for(let u of adj[best])V.delete(u);}
 ok(good.length>=links.length/7,"constant fraction failed");for(let i of good)for(let j of good)ok(!adj[i].has(j),"reserve struck");
 trials++;inputs+=links.length;selected+=good.length;
}
console.log(JSON.stringify({fan_splice_fixtures:fanCases,pairing_fixtures:trials,projected_links:inputs,pairs_formed:paired,compatible_links:selected,max_target_multiplicity:maxTargetMultiplicity,max_conflict_degree:maxConflictDegree,seed:"0x430bacc",scope:"finite synthetic support controls, not full asymptotic verification"},null,2));
