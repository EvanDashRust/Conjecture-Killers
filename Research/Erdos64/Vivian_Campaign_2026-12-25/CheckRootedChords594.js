// Rooted chorded-switch geometry; synthetic graphs need not be minima.
let s=891594;function rnd(n){s=(Math.imul(s,1664525)+1013904223)>>>0;return s%n;}function ck(c,m){if(!c)throw Error(m);}
let graphs=0,modules=0,firstInterior=0,firstChordEnd=0,options=0,rootedStates=0,absence=0;
for(let tr=0;tr<500;tr++){
 let h=1+rnd(4),n=h+15+rnd(22),A=Array.from({length:n},()=>new Set()),K=new Set(Array.from({length:h},(_,i)=>i)),Z=new Set();
 function add(u,v){if(u!==v){A[u].add(v);A[v].add(u);}}
 for(let i=h;i<n;i++)for(let j=0;j<2+rnd(5);j++)add(i,rnd(n));
 const Q=6,R=4;
 function ball(){let prev=new Map(),q=[];for(let a of K){prev.set(a,{prev:-1,depth:0});q.push(a);}
  for(let i=0;i<q.length;i++){let v=q[i],d=prev.get(v).depth;if(d===R)continue;for(let w of A[v])if(!Z.has(w)&&!prev.has(w)){prev.set(w,{prev:v,depth:d+1});q.push(w);}}
  return prev;
 }
 function chordCycle(B){let cand=[...B.keys()].filter(v=>!K.has(v));for(let start of cand){let path=[start],seen=new Set(path),result=null;
   function dfs(v){if(path.length>=4&&A[v].has(start)){for(let i=0;i<path.length;i++)for(let j=i+2;j<path.length;j++)if(!(i===0&&j===path.length-1)&&A[path[i]].has(path[j])){result={C:path.slice(),a:path[i],b:path[j]};return true;}}
    if(path.length===Q)return false;for(let w of A[v])if(!K.has(w)&&B.has(w)&&!seen.has(w)){seen.add(w);path.push(w);if(dfs(w))return true;path.pop();seen.delete(w);}return false;}
   if(dfs(start))return result;
  }return null;
 }
 function pathOK(p){ck(new Set(p).size===p.length,"repeated path");for(let i=1;i<p.length;i++)ck(A[p[i-1]].has(p[i]),"nonedge");}
 while(true){let B=ball(),hit=chordCycle(B);if(!hit){absence++;break;}rootedStates++;
  let {C,a,b}=hit,cs=new Set(C),closest=C.reduce((u,v)=>B.get(u).depth<=B.get(v).depth?u:v);
  let prefix=[closest],x=closest;while(B.get(x).prev>=0){x=B.get(x).prev;prefix.push(x);}prefix.reverse();pathOK(prefix);
  ck(prefix.slice(1,-1).every(v=>!cs.has(v)),"not first hit");
  // Orient C so a is first; two chord-delimited open arcs.
  if(closest===b)[a,b]=[b,a];let start=C.indexOf(a);C=[...C.slice(start),...C.slice(0,start)];let cut=C.indexOf(b),Aarc=C.slice(0,cut+1),Barc=[C[0],...C.slice(cut).reverse()];
  let four,exit;
  if(closest===a){firstChordEnd++;let len=Aarc.length-1,k=len%2===0?len/2:(len-1)/2;
   exit=Aarc[k];let short=Aarc.slice(0,k+1),long=[a,b,...Aarc.slice(k,-1).reverse()];let delta=long.length-short.length;ck(delta===1||delta===2,"midpoint");
   four=delta===1?[long,long,short,short]:[long,short,short,short];
  }else{firstInterior++;if(!Aarc.includes(closest))[Aarc,Barc]=[Barc,Aarc];let i=Aarc.indexOf(closest),j=1;exit=Barc[j];
   // Last two paths use the chord; first two avoid it.
   let p1=[...Aarc.slice(0,i+1).reverse(),...Barc.slice(1,j+1)];
   let p2=[...Aarc.slice(i),...Barc.slice(j,-1).reverse()];
   let p3=[...Aarc.slice(0,i+1).reverse(),b,...Barc.slice(j,-1).reverse()];
   let p4=[...Aarc.slice(i),a,...Barc.slice(1,j+1)];
   four=[p3,p4,p1,p2];
  }
  let full=four.map(p=>[...prefix.slice(0,-1),...p]);for(let p of full){pathOK(p);ck(p.at(-1)===exit&&K.has(p[0]),"ports");ck(p.length-1<=Q+R,"budget");options++;}
  ck(full[0].length+full[1].length-full[2].length-full[3].length===2,"signed difference");
  for(let v of new Set([...C,...prefix.slice(1)])){ck(!Z.has(v),"overlap preexisting pack");Z.add(v);}modules++;
 }
 graphs++;
}
console.log(JSON.stringify({graphs,modules,firstInterior,firstChordEnd,options,rootedStates,absence}));