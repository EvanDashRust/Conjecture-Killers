// Pass 816: actual ring geometry and abstract all-shortening countercontrol.
// Synthetic pieces may contain dyadic cycles. Menus in second part are not claimed realizable.
let seed=816;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,s){if(!x)throw Error(s)}
function sorted(s){return [...s].sort((a,b)=>a-b).join(",")}
function menu(n,edges,s,t){if(s===t)return new Set([0]);let A=Array.from({length:n},()=>[]);for(let [a,b] of edges){A[a].push(b);A[b].push(a)}let seen=new Set([s]),out=new Set;function dfs(v,l){if(v===t){out.add(l);return}for(let u of A[v])if(!seen.has(u)){seen.add(u);dfs(u,l+1);seen.delete(u)}}dfs(s,0);return out;}
function cycleSpectrum(n,es,mark){let A=Array.from({length:n},()=>[]);es.forEach(([a,b],i)=>{A[a].push([b,i]);A[b].push([a,i])});let all=new Set,ring=new Set,cycles=0,ringCycles=0;
 for(let s=0;s<n;s++){let seen=new Set([s]);function dfs(v,l,used,prev){for(let [u,i] of A[v]){if(u===s&&l>=2&&prev!==i){let c=used+(mark.has(i)?1:0);ok(c===0||c===mark.size,"partial class cycle");all.add(l+1);cycles++;if(c){ring.add(l+1);ringCycles++;}}else if(u>s&&!seen.has(u)){seen.add(u);dfs(u,l+1,used+(mark.has(i)?1:0),i);seen.delete(u)}}}dfs(s,0,0,-1)}
 return {all,ring,cycles,ringCycles};}
function connected(n,es,removed){let A=Array.from({length:n},()=>[]);es.forEach(([a,b],i)=>{if(!removed.has(i)){A[a].push(b);A[b].push(a)}});let seen=new Set([0]),q=[0];for(let i=0;i<q.length;i++)for(let u of A[q[i]])if(!seen.has(u)){seen.add(u);q.push(u)}return seen.size===n}
let T={rings:0,components:0,cycleVisits:0,crossCycleVisits:0,pairCuts:0,permutations:0,abstractBanks:0,retainedWithReceiver:0,retainedWithoutReceiver:0,completeShiftFamilies:0};
for(let trial=0;trial<120;trial++){
 let m=3+rng(4),pieces=[],n=0,ints=[];
 for(let j=0;j<m;j++){
  let z=j===0&&trial%2===0?1:3+rng(3),vs=Array.from({length:z},()=>n++),es=[];
  if(z>1){for(let k=0;k<z;k++)es.push([vs[k],vs[(k+1)%z]]);if(z>=4&&rng(2))es.push([vs[0],vs[2]]);}
  ints.push(...es);pieces.push({vs,a:vs[0],b:vs[z-1],es});
 }
 function make(order,rev){let joins=[];for(let i=0;i<m;i++){let j=order[i],k=order[(i+1)%m];joins.push([rev[i]?pieces[j].a:pieces[j].b,rev[(i+1)%m]?pieces[k].b:pieces[k].a]);}let es=[...ints,...joins],mark=new Set(joins.map((_,j)=>ints.length+j));ok(new Set(es.map(([x,y])=>[Math.min(x,y),Math.max(x,y)].join(":"))).size===es.length,"duplicate edge");return {es,mark};}
 let orig=make(pieces.map((_,j)=>j),Array(m).fill(false)),r=cycleSpectrum(n,orig.es,orig.mark),expected=new Set([m]);
 for(let p of pieces){let L=menu(n,p.es,p.a,p.b),next=new Set;for(let x of expected)for(let y of L)next.add(x+y);expected=next;}
 ok(sorted(expected)===sorted(r.ring),"exact ring menu");
 for(let e of orig.mark)for(let f=0;f<orig.es.length;f++)if(f!==e){let cut=!connected(n,orig.es,new Set([e,f]));ok(cut===orig.mark.has(f),"maximal series class");T.pairCuts++;}
 let order=pieces.map((_,j)=>j);for(let i=m-1;i>0;i--){let j=rng(i+1);[order[i],order[j]]=[order[j],order[i]]}
 let re=make(order,order.map(()=>!!rng(2))),rr=cycleSpectrum(n,re.es,re.mark);
 ok(sorted(rr.ring)===sorted(r.ring)&&sorted(rr.all)===sorted(r.all),"reassembly spectrum");
 let degree=es=>{let d=Array(n).fill(0);for(let [x,y] of es){d[x]++;d[y]++}return d.join(",")};
 ok(degree(re.es)===degree(orig.es),"original site degrees");T.rings++;T.components+=m;T.cycleVisits+=r.cycles+rr.cycles;T.crossCycleVisits+=r.ringCycles+rr.ringCycles;T.permutations++;
}
function powerIn(a,b){for(let d=4;d<=b;d*=2)if(d>=a)return true;return false}
for(let h=3;h<=200;h++){
 const a=8,b=18,A=h*a,B=h*b;let D=4;while(D<=B)D*=2;
 const rec=x=>(x>=D-A+1&&x<=D)||(x>=2*D-A+1&&x<=2*D);
 ok(!powerIn(D+1,D+B)&&!powerIn(2*D+1,2*D+B),"original bank not forbidden");
 ok(2*D-2*(D-A+1)>=-1,"receiver additive margin");
 for(let j=2;j<=h;j++)for(let c=0;c<=j+1;c++){
  if(j===h&&c===0)continue;
  let x=j*a-c;ok(x>=0&&x<A&&rec(D-x),"receiver-retaining witness");T.retainedWithReceiver++;
 }
 for(let j=3;j<=h;j++)for(let c=0;c<=j;c++){ok(powerIn(j*a-c,j*b-c),"receiver removed witness");T.retainedWithoutReceiver++;}
 T.abstractBanks++;T.completeShiftFamilies++;
}
console.log(JSON.stringify(T));