console.log(JSON.stringify((()=>{
// Pass 658 independent finite controls. No repository code is executed.
function permutations(a){if(a.length===0)return [[]];return a.flatMap((x,i)=>permutations(a.slice(0,i).concat(a.slice(i+1))).map(y=>[x,...y]));}
function shuffle(a,b){if(!a.length)return [b];if(!b.length)return [a];return [...shuffle(a.slice(1),b).map(x=>[a[0],...x]),...shuffle(a,b.slice(1)).map(x=>[b[0],...x])];}
function masksEven(E,n,max){let sets=[];for(let mask=1;mask<2**E.length;mask++){let count=0,degree=Array(n).fill(0);for(let i=0;i<E.length;i++)if(mask>>i&1){count++;for(let v of E[i])degree[v]++;}if(count<=max&&degree.every(x=>x%2===0))sets.push({mask,count});}return sets.sort((a,b)=>a.count-b.count||a.mask-b.mask);}
function check(O,mask){let tips=O.flat().filter(x=>mask>>(x>>1)&1);if(tips.length===0)return false;let pos=new Map(tips.map((x,i)=>[x,i])),n=tips.length,adj=Array.from({length:n},()=>[]);function add(a,b){adj[a].push(b);adj[b].push(a);}
for(let i=0;i<n;i++)if(tips[i]%2===0)add(i,pos.get(tips[i]^1));
for(let i=1;i<n-1;i+=2)add(i,i+1); // retain only odd-numbered inner gaps; attach s,t outside.
if(adj[0].length!==1||adj[n-1].length!==1||adj.slice(1,n-1).some(x=>x.length!==2))throw Error("degree");
let visited=new Set([0]),stack=[0];while(stack.length){for(let v of adj[stack.pop()])if(!visited.has(v)){visited.add(v);stack.push(v)}}
return visited.size===n;
}
function reference(E,n){let tips=Array.from({length:n},()=>[]);E.forEach(([a,b],i)=>{tips[a].push({to:b,t:2*i});tips[b].push({to:a,t:2*i+1})});return tips.map((l,i)=>l.sort((a,b)=>((a.to<i?0:1)-(b.to<i?0:1))||b.to-a.to).map(x=>x.t));}
function triangle(){const E=[[0,1],[0,2],[1,2]],ref=reference(E,3),out=[];for(let mask=0;mask<8;mask++){let o=ref.map((a,i)=>mask>>i&1?a.slice().reverse():a);let yes=check(o,7),bad=[0,1,2].filter(i=>mask>>i&1).length;if(yes!==(bad>=2))throw Error("triangle");out.push([mask,yes]);}return out;}
function wedges(){let out=[];for(let center=0;center<3;center++){let ends=[0,1,2].filter(x=>x!==center),E=[];for(let v of ends)for(let k=0;k<2;k++)E.push([Math.min(v,center),Math.max(v,center)]);let tips=Array.from({length:3},()=>[]);E.forEach(([a,b],i)=>{tips[a].push(2*i);tips[b].push(2*i+1)}); // pairwise reverse ordering
for(let v of ends)if(v>center)tips[v].reverse();for(let v of ends)if(v<center){let ct=tips[center];let group=ct.filter(x=>E[x>>1].includes(v)).reverse();let j=0;tips[center]=ct.map(x=>E[x>>1].includes(v)?group[j++]:x);}
let groups=ends.map(v=>tips[center].filter(x=>E[x>>1].includes(v)));let goodFirst=ends.slice().sort((a,b)=>((a<center?0:1)-(b<center?0:1))||b-a)[0];
let good=goodFirst===ends[0]?groups[0]:groups[1],bad=goodFirst===ends[0]?groups[1]:groups[0];
for(let o of shuffle(good,bad)){let l=tips.slice();l[center]=o;let word=o.map(x=>good.includes(x)?"G":"B").join("");let yes=check(l,15);if(yes!==["BBGG","BGBG"].includes(word))throw Error("wedge "+center+" "+word);out.push({center,word,yes});}
}return out;}
function common(a,b,max=6){let E=[],tips=Array.from({length:a+b},()=>[]);for(let i=0;i<a;i++)for(let j=0;j<b;j++){let e=E.length;E.push([i,a+j]);tips[i].push(2*e);tips[a+j].push(2*e+1)}let sets=masksEven(E,a+b,max);let total=0,good={},bad=0,examples=[];for(let p of permutations(Array.from({length:a},(_,i)=>i))){let C=tips.slice(a).map(l=>p.map(x=>l[x]));function visit(R){if(R.length<a){for(let l of permutations(tips[R.length]))visit([...R,l]);return}total++;let O=R.concat(C),w=sets.find(s=>check(O,s.mask));if(w)good[w.count]=(good[w.count]||0)+1;else {bad++;examples.push({p,R});}}visit([]);}return {a,b,total,witnesses:good,bad,examples,evenSets:sets.length};}
let sixE=[[0,3],[0,4],[1,3],[1,5],[2,4],[2,5]],fiveE=[[0,2],[0,3],[1,3],[1,4],[2,4]];
let res={triangle:triangle(),wedges:wedges(),six:{order:reference(sixE,6),works:check(reference(sixE,6),63)},five:{order:reference(fiveE,5),works:check(reference(fiveE,5),31)},common3:common(3,3),common4:common(4,3),common34:common(3,4,8)};
let survive=res.common34.examples;
if(survive.length!==2||survive.some(e=>e.p.join(",")!=="2,1,0"||e.R[0].map(x=>x/2).join(",")!=="3,2,1,0"||e.R[2].map(x=>x/2-8).join(",")!=="3,2,1,0"))throw Error("unexpected 3x4 survivor");
const words=new Set(survive.map(e=>e.R[1].map(x=>x/2-4).join("")));
if(words.size!==2||!words.has("0132")||!words.has("1023"))throw Error("survivor words");
let extensions=permutations([0,1,2,3,4]).filter(p=>[0,1,2,3,4].every(k=>words.has(p.filter(x=>x!==k).map(x=>x-(x>k?1:0)).join(""))));
if(extensions.length)throw Error("extension");
res.extension5={tested:120,survivors:extensions.length};
return res;
})(),null,2));
