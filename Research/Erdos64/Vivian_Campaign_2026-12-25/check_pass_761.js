// Pass761 finite contact-level checks (not a graph census or proof substitute).
function cycleGraph(d){let n=2*d,g=Array.from({length:n+1},()=>[]),lev=Array(n+1).fill(-1);function e(x,y){g[x].push(y);g[y].push(x)}for(let i=0;i<n;i++){e(i,(i+1)%n);lev[i]=Math.min(i,n-i)}return {g,lev,e,n,x:d}}
function c4(g){for(let a=0;a<g.length;a++)for(let b=a+1;b<g.length;b++)if(g[a].filter(x=>g[b].includes(x)).length>=2)return true;return false}
let zMasks=0,wMasks=0,markW=0,nonMarkW=0,barriers=0,oddCycles=0;
for(let d=3;d<=25;d++){
 let {g,lev,e,n,x}=cycleGraph(d),opts=[];
 for(let i=0;i<n;i++)if(lev[i]>=d-2)opts.push(i);
 for(let mask=0;mask<(1<<opts.length);mask++){
   let take=opts.filter((_,j)=>mask&(1<<j));if(!take.includes(x)||take.length<3)continue;
   zMasks++;let q=g.map(a=>a.slice());for(let i of take){q[i].push(n);q[n].push(i)}if(!c4(q))throw Error("cycle barrier");
 }
 barriers++;
 // Path labels: s=0, q_1,...,q_d=x, y_1,...,y_(d-1)=2d-1, w=2d.
 // Distance lower bounds on new escape labels: d-j; w either level 0 or 1.
 let last=2*d-1,secondLast=last-1,w=2*d,g0=Array.from({length:w+1},()=>[]);
 for(let i=0;i<last;i++){g0[i].push(i+1);g0[i+1].push(i)}g0[0].push(w);g0[w].push(0);
 for(let marked of [true,false]){
   let allowed=[];for(let i=1;i<=last;i++){let lo=i<=d?i:2*d-i;if(lo<=(marked?1:2))allowed.push(i)}
   for(let mask=0;mask<(1<<allowed.length);mask++){
     let take=allowed.filter((_,j)=>mask&(1<<j));if(1+take.length<(marked?2:3))continue;wMasks++;
     let q=g0.map(a=>a.slice());for(let i of take){q[i].push(w);q[w].push(i)}
     if(c4(q))continue;
     if(marked&&take.includes(1))continue; // genuine two-edge path between s and w
     if(marked)markW++;else nonMarkW++;
     if(take.includes(last)){oddCycles++;continue}
     if(marked||!take.includes(1)||!take.includes(secondLast))throw Error("unclassified endpoint");
   }
 }
}
console.log("even-cycle barrier dimensions",barriers,"admissible adjacency masks tested",zMasks);
console.log("longest-path endpoint masks",wMasks,"marked survivors",markW,"nonmarked survivors",nonMarkW,"odd cycle alternatives",oddCycles);
for(let d=3;d<=25;d++){
 let n=2*d+1,dist=(i,j)=>Math.min(Math.abs(i-j),n-Math.abs(i-j));
 let levels=Array.from({length:n},(_,i)=>Math.min(dist(i,0),dist(i,n-1)));
 if(levels.filter(z=>z===d).length!==1||levels.filter(z=>z===d-1).length!==2)throw Error("odd-cycle adjacent marks");
}
console.log("adjacent-mark odd-cycle level controls",23);
if(6478+6479*42!==278596||208+209*36!==7732)throw Error("arithmetic");
console.log("PASS");