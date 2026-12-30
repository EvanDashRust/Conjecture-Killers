// Extra Pass 573 controls: globally degree-safe subbank via balanced trail coloring.
let seed=5735;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
let totals={banks:0,raw:0,pairSafe:0,balanced:0,subsetChecks:0,positiveRoles:0,zeroRoles:0};
for(let trial=0;trial<500;trial++){let n=8+rnd(9),k=15+rnd(45),A=Array.from({length:n},(_,i)=>i<Math.floor(n/2)?0:1),d=Array(n).fill(0),alpha=trial%2,beta=(trial>>1)%2,bank=[];
 for(let i=0;i<k;i++){let x=rnd(Math.floor(n/2)),y=Math.floor(n/2)+rnd(n-Math.floor(n/2));bank.push({x,y});d[x]+=2-alpha;d[y]+=2-beta;}
 for(let i=0;i<n;i++)d[i]=Math.max(d[i],i===0?2:3)+rnd(2);
 let g=[];function conflict(p,q){return(p.x===q.x&&d[p.x]<=(alpha?3:4))||(p.y===q.y&&d[p.y]<=(beta?3:4));}
 for(let p of bank)if(!g.some(q=>conflict(p,q)))g.push(p);
 if(g.length*5<k)throw Error("pair extraction");
 // Pair incidences at each original vertex independently. A cycle of the edge adjacency graph must be even.
 let inc=Array.from({length:n},()=>[]),adj=Array.from({length:g.length},()=>[]);g.forEach((p,i)=>{inc[p.x].push(i);inc[p.y].push(i);});
 for(let at of inc)for(let j=1;j<at.length;j+=2){let a=at[j-1],b=at[j];adj[a].push(b);adj[b].push(a);}
 let colors=Array(g.length).fill(-1);for(let i=0;i<g.length;i++)if(colors[i]===-1){colors[i]=0;let queue=[i];for(let a of queue)for(let b of adj[a])if(colors[b]===-1){colors[b]=1-colors[a];queue.push(b);}else if(colors[b]===colors[a])throw Error("odd paired cycle");}
 for(let at of inc){let z=at.filter(i=>colors[i]===0).length;if(Math.abs(2*z-at.length)>1)throw Error("not balanced");}
 let c=colors.filter(x=>x===0).length*2>=colors.length?0:1,S=g.filter((_,i)=>colors[i]===c);if(S.length*2<g.length)throw Error("not half");
 totals.banks++;totals.raw+=k;totals.pairSafe+=g.length;totals.balanced+=S.length;
 function test(F){if(F.length<2)return;totals.subsetChecks++;
 for(let [role,bit] of [["x",alpha],["y",beta]]){let counts=new Map();for(let f of F)counts.set(f[role],(counts.get(f[role])??0)+1);
 if(bit){totals.positiveRoles++;for(let [v,s] of counts)if(d[v]-s+1<Math.min(3,d[v]))throw Error("positive role degree");}
 else {totals.zeroRoles++;let h=0;for(let [v,s] of counts)h+=d[v]-2*s;if(h<1)throw Error("zero hub loses degree");}
 }}
 test(S);if(S.length<=12){for(let mask=0;mask<(1<<S.length);mask++)test(S.filter((_,i)=>mask>>i&1));}else for(let j=0;j<500;j++)test(S.filter(()=>rnd(2)===1));
}
console.log(JSON.stringify(totals));