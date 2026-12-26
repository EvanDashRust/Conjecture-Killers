function run(fam){
 const pc=x=>{let n=0;while(x){x&=x-1;n++}return n},stats={configs:0,params:0,insufficient:0,wNodes:0,crossNodes:0,cycleReject:0,degreeReject:0,rankReject:0,leaf:0,solutions:0},counts={},witnesses=[];
 const unit=[1,2,4,8],ball=[0,...unit];
 const fam0=fam[4].filter(a=>a.includes(0));
 let configs=[];for(let n of [3,4,5])for(let a of fam[n])configs.push([ball,ball,a]);for(let a of fam0)for(let b of fam[4])configs.push([ball,a,b]);
 for(const [A,B,C] of configs){stats.configs++;let labels=[...unit,...A.map(x=>16+x),...B.map(x=>32+x),...C.map(x=>48+x)],y=labels.length,u=y-5;
 let index=new Map(labels.map((x,i)=>[x,i])),lines=[],groups=Array.from({length:4},()=>[]),cross=[];
 for(let i=0;i<y;i++)for(let j=i+1;j<y;j++){let k=index.get(labels[i]^labels[j]);if(k===undefined||k<=j)continue;let a=[i,j,k],id=lines.length;lines.push(a);(i<4?groups[i]:cross).push(id)}
 if(groups.some(g=>g.length<2)||cross.length<u-9){stats.insufficient++;continue}
 const deg=Array(y).fill(0);let adj=Array.from({length:y},()=>[]),selected=[],basis=Array(y).fill(0);for(let i=0;i<4;i++){deg[i]=1;adj[i].push([0,unit.map((_,j)=>j).filter(j=>j!==i)])}
 function cycle(id){let a=lines[id];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let from=a[i],to=a[j];function dfs(v,rows,cols,d){if(v===to)return d===1||d===3||d===7;if(d===7)return false;for(let [c,ns] of adj[v])if(!(cols&(1<<c)))for(let w of ns)if(!(rows&(1<<w))&&dfs(w,rows|(1<<w),cols|(1<<c),d+1))return true;return false}if(dfs(from,1<<from,0,0))return true}return false}
 function add(id){let a=lines[id];if(a.some(i=>deg[i]>=3)){stats.degreeReject++;return -1}let m=a.reduce((s,i)=>s|(1<<i),0);while(m){let i=31-Math.clz32(m);if(!basis[i])break;m^=basis[i]}if(!m){stats.rankReject++;return -1}if(cycle(id)){stats.cycleReject++;return -1}let p=31-Math.clz32(m);basis[p]=m;let c=selected.length+1;selected.push(id);for(let i of a){deg[i]++;adj[i].push([c,a.filter(j=>j!==i)])}return p}
 function remove(id,p){basis[p]=0;if(selected.pop()!==id)throw Error('order');for(let i of lines[id]){deg[i]--;adj[i].pop()}}
 function leaf(){stats.leaf++;let c1=0,c2=0,c3=0;for(let i=4;i<y;i++){if(deg[i]===1)c1++;else if(deg[i]===2)c2++;else if(deg[i]===3)c3++;else return}if(deg.slice(0,4).some(x=>x!==3))throw Error('W');for(let delta of [0,1]){let v=u+delta,M=u+v;if(M<24)continue;if(c1!==5-delta||c2!==4+2*delta)continue;stats.solutions++;counts[M]=(counts[M]??0)+1;witnesses.push({labels,cols:[[0,1,2,3],...selected.map(i=>lines[i])],deg:deg.slice(),delta});if(witnesses.length>=100)throw Error('too many witnesses')}}
 function crossDfs(pos,left){stats.crossNodes++;if(!left){leaf();return}if(cross.length-pos<left)return;let zero=0;for(let i=4;i<y;i++)if(deg[i]===0)zero++;if(zero>3*left)return;for(let j=pos;j<=cross.length-left;j++){let id=cross[j],p=add(id);if(p>=0){crossDfs(j+1,left-1);remove(id,p)}}}
 let ord=[0,1,2,3].sort((i,j)=>groups[i].length-groups[j].length);
 function wDfs(at){stats.wNodes++;if(at===4){crossDfs(0,u-9);return}let g=groups[ord[at]];for(let i=0;i<g.length;i++){let a=g[i],p=add(a);if(p<0)continue;for(let j=i+1;j<g.length;j++){let b=g[j],q=add(b);if(q<0)continue;wDfs(at+1);remove(b,q)}remove(a,p)}}
 wDfs(0);
 }return{stats,counts,witnesses};
}
function audit(fam){let stats={configs:0,insufficient:0,sets:0,rowFail:0,cycleFail:0,valid:0,rankFail:0},by={},ball=[0,1,2,4,8],U=[1,2,4,8];let cs=[];for(let n of [3,4,5])for(let a of fam[n])cs.push([ball,ball,a]);for(let a of fam[4].filter(z=>z.includes(0)))for(let b of fam[4])cs.push([ball,a,b]);
for(let [a,b,c] of cs){stats.configs++;let R=[...U,...a.map(x=>16+x),...b.map(x=>32+x),...c.map(x=>48+x)],n=R.length,u=n-5;
let L=[],W=[[],[],[],[]],X=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)if((R[i]^R[j]^R[k])===0){let t=[i,j,k];if(i<4)W[i].push(t);else X.push(t)}
if(W.some(a=>a.length<2)||X.length<u-9){stats.insufficient++;continue}
function rec(g,S){if(g===4){choose(0,u-9,S);return}for(let i=0;i<W[g].length;i++)for(let j=i+1;j<W[g].length;j++)rec(g+1,[...S,W[g][i],W[g][j]])}
function choose(pos,left,S){if(left===0){check(S);return}for(let j=pos;j<=X.length-left;j++)choose(j+1,left-1,[...S,X[j]])}
function check(S){stats.sets++;let all=[[0,1,2,3],...S],D=Array(n).fill(0);for(let t of all)for(let i of t)D[i]++;let c1=D.filter(x=>x===1).length,c2=D.filter(x=>x===2).length;if(D.some(x=>x===0||x>3)||D.slice(0,4).some(x=>x!==3)||!((c1===5&&c2===4)||(c1===4&&c2===6))){stats.rowFail++;return}
let G=Array.from({length:n+all.length},()=>[]);for(let j=0;j<all.length;j++)for(let i of all[j]){G[i].push(n+j);G[n+j].push(i)}
function cycle(){for(let s=0;s<n;s++){let vis=new Uint8Array(G.length);vis[s]=1;function dfs(x,d){for(let z of G[x]){if(z===s&&(d===4||d===8||d===16))return true;if(d<16&&z>s&&!vis[z]){vis[z]=1;if(dfs(z,d+1))return true;vis[z]=0}}return false}if(dfs(s,1))return true}return false}
if(cycle()){stats.cycleFail++;return}
let span=new Set([0]);for(let t of S){let m=t.reduce((s,i)=>s|(1<<i),0);if(span.has(m)){stats.rankFail++;return}let old=[...span];for(let x of old)span.add(x^m)}
stats.valid++;by[u]=(by[u]??0)+1;
}rec(0,[]);
}return{stats,by}}

const fam={};function pc4(x){let n=0;while(x){x&=x-1;n++}return n}
for(let m=1;m<65536;m++){let n=pc4(m);if(n<3||n>5)continue;let a=Array.from({length:16},(_,i)=>i).filter(i=>m>>i&1);if(a.some(x=>a.some(y=>pc4(x^y)>2)))continue;(fam[n]??=[]).push(a)}
console.log(JSON.stringify({families:Object.fromEntries(Object.entries(fam).map(([n,a])=>[n,[a.length,a.filter(x=>x.includes(0)).length]])),incremental:run(fam),independent:audit(fam)},null,2));
