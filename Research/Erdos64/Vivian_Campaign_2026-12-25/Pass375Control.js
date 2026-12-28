// Pass 375: exact integer-band and physical tree-quotient controls.
// Standalone, no imports. Synthetic cubic graphs are NOT asserted dyadic-free.
'use strict';
function check(ok,what){if(!ok)throw Error(what);}
function power(n){return n>=4 && (n&(n-1))===0;}
function phaseControls(){
  let ledger=0, feasible=0, borderline=0, positions=0, closure=0;
  for(let h=0;h<=4;h++)for(let c=-8;c<=6;c++)for(let a=1;a<=24;a++){
    const b=2*a+c;
    if(b-a<Math.max(h,1))continue;
    for(let l=1;l<=24;l++){
      if(a+l<3)continue;
      const u=2*l+3,L=a+l,U=b+u; ledger++;
      let allowed=0;
      for(let D=4;D<=U+h;D*=2){
        // All q in [l,u] must have some shorter lift with 0<=delta<=h.
        let ok=true, choices=[];
        for(let q=l;q<=u;q++){
          const v=[];
          for(let j=0;j<=h;j++)
            if(a+q+j>D && b+q+j<2*D)v.push(j);
          if(!v.length){ok=false;break;}
          choices.push(v);
        }
        const d=D-L;
        check(ok===(d>=Math.ceil((c+4)/2)&&d<=h-1),'exact phase equivalence');
        if(!ok)continue;
        feasible++;allowed++;
        check(c<2*h-5,'guaranteed closing threshold');
        if(c===2*h-6){borderline++;check(d===h-1,'boundary phase');}
        for(let q=l;q<=u;q++){
          const v=choices[q-l];positions+=v.length;
          for(const j of v){
            check(j>=d+1-(q-l)&&j<=u-q+2*d-c-4,'endpoint signature');
            if(c===2*h-6&&q===l)check(j===h,'all short shifts');
            if(c===2*h-6&&q===u)check(j===0,'zero high shift');
            for(let p=a+q+j;p<=b+q+j;p++)check(!power(p),'interval avoidance');
          }
        }
      }
      if(c>=2*h-5){check(allowed===0,'closed row');closure++;}
    }
  }
  return {ledger,feasible,borderline,positions,closure};
}
let rng=151375;function rand(n){rng=(1664525*rng+1013904223)>>>0;return rng%n;}
function edge(G,a,b){check(a!==b&&!G[a].has(b),'duplicate');G[a].add(b);G[b].add(a);}
function baseGraph(n){
 const G=Array.from({length:n+1},()=>new Set());
 for(let i=0;i<n;i++)edge(G,i,(i+1)%n);
 const left=Array.from({length:n},(_,i)=>i);
 while(left.length){const a=left.splice(rand(left.length),1)[0];
   const can=left.filter(b=>!G[a].has(b));
   if(!can.length)return null;
   const b=can[rand(can.length)];left.splice(left.indexOf(b),1);edge(G,a,b);
 }
 const a=rand(n), list=[...G[a]],b=list[rand(list.length)],z=n;
 G[a].delete(b);G[b].delete(a);edge(G,a,z);edge(G,b,z);
 for(let i=0;i<=n;i++)for(let j=i+1;j<=n;j++)
   if([...G[i]].filter(v=>G[j].has(v)).length>1)return null;
 const roots=Array.from({length:n},(_,i)=>i).filter(v=>v!==a&&v!==b);
 const x=roots.splice(rand(roots.length),1)[0],y=roots[rand(roots.length)];
 return {G,a,b,z,x,y};
}
function makeQ(G,z,a,b,c,d){
 // Map clusters [c,a,z] (one-sided), or [c,a],[d,b] with z on the new bridge.
 const two=d!==null, omit=new Set(two?[z,a,b]:[z,a]);
 const vertices=G.map((_,i)=>i).filter(i=>!omit.has(i));
 const Q=Array.from({length:G.length},()=>new Set()), dict=new Map();
 function add(u,v,p){
   check(!omit.has(u)&&!omit.has(v)&&!Q[u].has(v),'simple quotient');
   edge(Q,u,v);dict.set(u+','+v,p);dict.set(v+','+u,[...p].reverse());
 }
 for(const u of vertices)for(const v of G[u])if(v>u&&!omit.has(v))add(u,v,[u,v]);
 for(const u of G[a])if(u!==c&&u!==z)add(c,u,[a,u]);
 if(two){
   for(const v of G[b])if(v!==d&&v!==z)add(d,v,[b,v]);
   if(!Q[c].has(d))add(c,d,[a,z,b]);
 }else add(c,b,[z,b]);
 function cluster(v){if(v===c)return two?[c,a]:[c,a,z];if(two&&v===d)return[d,b];return[v];}
 function join(v,from,to){
   const L=cluster(v),i=L.indexOf(from),j=L.indexOf(to);
   check(i>=0&&j>=0,'cluster endpoints');
   return i<=j?L.slice(i,j+1):L.slice(j,i+1).reverse();
 }
 function lift(path,cycle){
   const p=[];
   function append(seg){if(p.length){check(p.at(-1)===seg[0],'join endpoints');p.push(...seg.slice(1));}else p.push(...seg);}
   for(let i=0;i<path.length-(cycle?0:1);i++){
     const u=path[i],v=path[(i+1)%path.length], e=dict.get(u+','+v);
     const prev=i?dict.get(path[i-1]+','+u).at(-1):
       cycle?dict.get(path.at(-1)+','+u).at(-1):u;
     append(join(u,prev,e[0]));append(e);
   }
   if(!cycle){const v=path.at(-1);append(join(v,p.at(-1),v));}
   else check(p.at(-1)===p[0],'cycle closes');
   return p;
 }
 return {Q,vertices,lift};
}
function enumerate(Q,vs,x,y,onPath,onCycle){
 function dfs(path,seen){
   const v=path.at(-1);if(v===y){onPath(path);return;}
   for(const u of Q[v])if(!seen.has(u)){seen.add(u);path.push(u);dfs(path,seen);path.pop();seen.delete(u);}
 }
 dfs([x],new Set([x]));
 for(const s of vs){
  function cyc(path,seen){
   for(const v of Q[path.at(-1)]){
     if(v===s&&path.length>=3&&path[1]<path.at(-1))onCycle(path);
     if(v>s&&!seen.has(v)){seen.add(v);path.push(v);cyc(path,seen);path.pop();seen.delete(v);}
   }
  }cyc([s],new Set([s]));
 }
}
function graphControls(){
 let candidates=0,graphs=0,one=0,two=0,adjacent=0,paths=0,cycles=0;
 const increments=[0,0,0,0], crossing=[0,0,0,0];
 for(let attempt=0;attempt<12000&&graphs<100;attempt++){
   candidates++;
   const B=baseGraph(10+2*(attempt%3));if(!B)continue;
   const {G,a,b,z,x,y}=B;
   function clean(a,c){return [...G[a]].every(u=>u===c||u===z||!G[c].has(u));}
   const A=[...G[a]].filter(c=>c!==z&&clean(a,c));
   const T=[...G[b]].filter(d=>d!==z&&clean(b,d));
   if(!A.length||!T.length)continue;graphs++;
   function run(a,b,c,d){
     const {Q,vertices,lift}=makeQ(G,z,a,b,c,d);
     const tt=d!==null, adj=tt&&G[c].has(d),h=tt&&!adj?3:2;
     if(tt){two++;if(adj)adjacent++;}else one++;
     check(vertices.includes(x)&&vertices.includes(y),'roots retained');
     for(const u of vertices)check(Q[u].size>=(u===x||u===y?2:3),'degree');
     const seen=new Set([x]),queue=[x];for(let i=0;i<queue.length;i++)
       for(const v of Q[queue[i]])if(!seen.has(v)){seen.add(v);queue.push(v);}
     check(queue.length===vertices.length,'connected');
     function test(path,cycle){
       const p=lift(path,cycle),m=p.length-1,
         delta=m-(path.length-(cycle?0:1));
       check(delta>=0&&delta<=h,'price shift');
       check(new Set(p.slice(0,cycle?-1:undefined)).size===p.length-(cycle?1:0),'simple lift');
       for(let i=1;i<p.length;i++)check(G[p[i-1]].has(p[i]),'actual edge');
       if(!cycle){paths++;check(p[0]===x&&p.at(-1)===y,'endpoints');return;}
       cycles++;increments[delta]++;
       const ring=p.slice(0,-1);
       if(!ring.includes(z)){check(delta<= (tt?2:1),'avoiding spare shift');return;}
       crossing[delta]++;
       function branch(s){const i=ring.indexOf(s);check(i!==-1,'spare neighbor');
        return ring[(i+1)%ring.length]===z?ring[(i+ring.length-1)%ring.length]:ring[(i+1)%ring.length];}
       if(tt){check(!adj,'adjacent collapse avoids spare');
         check(delta===1+Number(branch(a)===c)+Number(branch(b)===d),'two-sided incidence shift');}
       else check(delta===1+Number(branch(a)===c),'one-sided incidence shift');
     }
     enumerate(Q,vertices,x,y,p=>test(p,false),p=>test(p,true));
   }
   for(const c of A){run(a,b,c,null);for(const d of T)run(a,b,c,d);}
   for(const d of T)run(b,a,d,null);
 }
 return {candidates,graphs,one,two,adjacent,paths,cycles,increments,crossing};
}
function signatures(){
 let cases=0,allowed=0, min=4, twoImpliesFour=0;
 // Cubic two-by-two masks. No high-offset or spare-avoiding near cycles.
 for(let inside=1;inside<16;inside++){
   if((inside&3)===0||(inside&12)===0||(inside&5)===0||(inside&10)===0)continue;
   for(let outside=0;outside<16;outside++){
     cases++;
     let ok=true;for(let i=0;i<4;i++)
       if(!(inside&(1<<(3-i)))&&!(outside&(1<<i)))ok=false;
     if(!ok)continue;allowed++;
     const count=t=>[0,1,2,3].filter(i=>t&(1<<i)).length;
     const n=count(inside|outside);min=Math.min(min,n);
     check(n>=3,'three directional pairs');
     if(count(inside)===2){check(n===4,'two internal imply four');twoImpliesFour++;}
   }
 }
 return {cases,allowed,min,twoImpliesFour};
}
function generalChain(){
 let rows=0,withinFive=0,six=0,phaseCases=0;
 for(let A=1;A<=20;A++)for(let e0=0;e0<=3;e0++)
 for(let r=0;r<=3-e0;r++)for(let tau=0;tau<=Math.min(A,r);tau++)
 for(let J=0;J<=A-1+e0;J++)for(let h=0;h<=2*(r-tau);h++){
   const e=3*(A-tau)-J;rows++;
   check(e>=-2,'aggregate comparison excess');
   if(h<=5)withinFive++;else{six++;check(r===3&&tau===0&&e0===0,'six shift case');}
   for(let c=0;c<=6;c++)for(let d=Math.ceil((c+e+1)/2);d<=h-1;d++){
     phaseCases++;check(d>=0&&h-d>=1&&h-d<=6,'whole return near phase');
   }
 }
 return {rows,withinFive,six,phaseCases};
}
const result={phase:phaseControls(),graph:graphControls(),signatures:signatures(),chain:generalChain()};
console.log(JSON.stringify(result,null,2));
