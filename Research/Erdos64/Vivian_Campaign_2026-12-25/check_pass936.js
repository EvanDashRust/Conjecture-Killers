// Pass936 literal extended bases: independently enumerate true menus, connector holes and all legal internal chord subsets.
const assert=(b,m)=>{if(!b)throw Error(m)};
const names=["v","p","w","c","b","a1","a2","a3","a4","a5","a6","a7","s","y"],N=14,s=12,y=13;
const g=Array.from({length:N},()=>new Set());function edge(a,b){g[a].add(b);g[b].add(a);}function del(a,b){g[a].delete(b);g[b].delete(a);}
for(let i=0;i<5;i++)edge(i,(i+1)%5);edge(0,s);edge(4,y);let prev=1;for(let j=5;j<=11;j++){edge(prev,j);prev=j;}edge(prev,3);
function paths(a,b,allow=()=>true){const L=new Set();function f(q){if(q.at(-1)===b){L.add(q.length-1);return;}for(const x of g[q.at(-1)])if(allow(x)&&!q.includes(x))f(q.concat(x));}f([a]);return [...L].sort((a,b)=>a-b);}
const roots=[1,3,2,5,6,7,8,9,10,11],M={};for(const a of roots)M[names[a]]=[paths(a,s,x=>x<12||x===s),paths(a,y,x=>x<12||x===y)];
const H={};let pairChecks=0,linkChecks=0;
for(let i=0;i<roots.length;i++)for(let j=i;j<roots.length;j++){const a=names[roots[i]],b=names[roots[j]],V=new Set();
 for(let h=0;h<2;h++)for(let k=0;k<2;k++)for(const x of M[a][h])for(const z of M[b][k])for(const R of h===k?[0]:[3,6,12])V.add(x+z+R);
 const d=Array.from({length:20},(_,i)=>i+1).filter(d=>![...V].some(e=>[4,8,16,32,64].includes(d+e)));
 if(d.length)H[a+","+b]=d;else assert(d.length===0,"empty");assert(!d.some(d=>d<=7||d>=16),"forbidden interval");pairChecks++;
}
assert(JSON.stringify(H)===JSON.stringify({"p,p":[13],"c,c":[13],"a2,a3":[8],"a5,a6":[8]}),"connector matrix");
for(let i=2;i<=6;i++)for(let j=2;j<=6;j++){if(i===4||j===4)continue;assert(16+Math.abs(i-j)<=20,"two link span");linkChecks++;}
function hasCycle(k){for(let a=0;a<N;a++){function f(q){if(q.length===k)return g[q.at(-1)].has(a);for(const x of g[q.at(-1)])if(x>a&&!q.includes(x)&&f(q.concat(x)))return true;return false;}if(f([a]))return true;}return false;}
function ok(){if(hasCycle(4)||hasCycle(8))return false;return !paths(s,y).some(x=>[3,6,12].some(a=>{let q=x+a;return q>=4&&(q&(q-1))===0;}));}
const chords=[];for(let i=0;i<roots.length;i++)for(let j=i+1;j<roots.length;j++){const a=roots[i],b=roots[j];if(g[a].has(b))continue;edge(a,b);if(ok())chords.push([a,b]);del(a,b);}
const hist={},clean={};let allowed=0,cleanCount=0,allW=true;
function enumSets(i){if(i===chords.length){allowed++;const L=roots.slice(3).filter(x=>g[x].size===2).length;hist[L]=(hist[L]||0)+1;if(!paths(s,y).includes(8)){cleanCount++;clean[L]=(clean[L]||0)+1;}if(g[2].size!==2)allW=false;return;}
 enumSets(i+1);let [a,b]=chords[i];edge(a,b);if(ok())enumSets(i+1);del(a,b);
}enumSets(0);
assert(chords.length===14&&allowed===86&&cleanCount===26&&allW,"chord census");
assert(JSON.stringify(hist)===JSON.stringify({2:4,3:19,4:30,5:26,6:6,7:1}),"all degree distribution");assert(JSON.stringify(clean)===JSON.stringify({3:3,4:8,5:10,6:4,7:1}),"clean distribution");
console.log(JSON.stringify({M,H,pairChecks,linkChecks,chords:chords.map(([a,b])=>names[a]+"-"+names[b]),allowed,hist,cleanCount,clean,allW}));