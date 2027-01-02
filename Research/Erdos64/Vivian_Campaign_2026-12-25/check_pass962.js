// Pass962: first activation old-leaf incidences, rank-one ear, future degree/rank checks.
const assert=(x,s)=>{if(!x)throw Error(s)};
let seed=962,rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296;
let hosts=0,steps=0,leafChecks=0,rankOne=0,interior=0,returnChecks=0,shared=0,gapChecks=0,bills=0;
function run(adj){let n=adj.length,es=[];for(let i=0;i<n;i++)for(let j of adj[i])if(i<j)es.push([i,j]);let ids=new Map(es.map(([x,y],i)=>[x+":"+y,i]));let id=(x,y)=>ids.get(Math.min(x,y)+":"+Math.max(x,y));let pp=[];const dfs=(v,U,p,mask)=>{if(v===1){pp.push({p,c:p.length-1,mask});return}for(let w of adj[v])if(!U.has(w)){U.add(w);dfs(w,U,[...p,w],mask|(1n<<BigInt(id(v,w))));U.delete(w)}};dfs(0,new Set([0]),[0],0n);if(!pp.length||new Set(pp.flatMap(x=>x.p)).size!==n)return;hosts++;
 let age=Array(n).fill(Infinity);for(let P of pp)for(let v of P.p)age[v]=Math.min(age[v],P.c);let vals=[...new Set(age)].sort((x,y)=>x-y);
 let edges=(ps)=>es.filter((_,i)=>ps.some(p=>(p.mask&(1n<<BigInt(i)))));let finalEdges=edges(pp),finalBeta=finalEdges.length-n+1;
 for(let j=1;j<vals.length;j++){let a=vals[j-1],m=vals[j],D=m-a;if(D<3)continue;let low=pp.filter(p=>p.c<=a),high=pp.filter(p=>p.c<=m),F=new Set(low.flatMap(p=>p.p)),G=new Set(high.flatMap(p=>p.p)),Y=[...G].filter(v=>!F.has(v)),E=edges(low),H=edges(high),r=H.length-G.size+1-(E.length-F.size+1);steps++;
 for(let v of Y)for(let x of adj[v])if(F.has(x)){for(let P of pp.filter(o=>o.c===m&&o.p.includes(v))){let i=P.p.indexOf(v),j=P.p.indexOf(x);assert(Math.abs(i-j)===1&&j>=0,"every min witness uses old neighbor");leafChecks++}}
 if(r!==1)continue;rankOne++;
 let P=pp.find(p=>p.c===m&&p.p.some(x=>!F.has(x))).p,i=P.findIndex(x=>!F.has(x)),j2=i;while(!F.has(P[j2]))j2++;let ear=P.slice(i-1,j2+1),h=ear.length-1,pts=new Set(P),inners=ear.slice(1,-1),extra=new Map();
 assert(h>=D&&inners.length===Y.length,"one ear");
 for(let k=1;k<h;k++){let v=ear[k];interior++;let N=adj[v].filter(x=>x!==ear[k-1]&&x!==ear[k+1]);assert(N.every(x=>!pts.has(x)&&!F.has(x)&&!G.has(x)),"all extra neighbors outside first activation");
 if(adj[v].length>=3&&N.length){extra.set(v,N[0]);for(let x of N)for(let l=1;l<h;l++)if(l!==k&&adj[ear[l]].includes(x)){assert(Math.abs(k-l)===1&&pp.some(p=>p.c===m+1),"shared triangle tip");shared++}}
 }
 let g=Math.min(...pp.filter(p=>p.c>m).map(p=>p.c))-m;
 let chosen=new Set(extra.values()),I=inners.reduce((z,v)=>z+finalEdges.filter(e=>e.includes(v)).length-H.filter(e=>e.includes(v)).length,0),sur=[...chosen].reduce((s,v)=>s+Math.max(0,finalEdges.filter(e=>e.includes(v)).length-2),0);
 assert(2*(finalBeta-(H.length-G.size+1))>=I+sur,"later rank bill");bills++;
 if(g>=2)assert(chosen.size===extra.size,"missing m+1 means private extra neighbors");
 // test arbitrary physical off-P replacement distances between near neighbors.
 for(let [v,x] of extra){let q=[x],dist=new Map([[x,0]]);for(let w of q)for(let u of adj[w])if(!pts.has(u)&&!dist.has(u)){dist.set(u,dist.get(w)+1);q.push(u)}
 for(let [w,y] of extra)if(v<w&&dist.has(y)){let span=Math.abs(ear.indexOf(v)-ear.indexOf(w));assert(dist.get(y)+2>=span+g,"off-P excess costs next actual price");returnChecks++;gapChecks++}}
 }
}
for(let tr=0;tr<1100;tr++){let n=8+tr%4,adj=Array.from({length:n},()=>[]);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<.24){adj[i].push(j);adj[j].push(i)}run(adj)}
// Long ear over old pole path, with true later triangle tips or longer returns.
for(let tr=0;tr<32;tr++){let adj=[[],[]],node=()=>{adj.push([]);return adj.length-1},edge=(x,y)=>{adj[x].push(y);adj[y].push(x)},rail=(x,y,len)=>{let arr=[x];for(let i=1;i<len;i++){let w=node();edge(x,w);x=w;arr.push(w)}edge(x,y);arr.push(y);return arr};
 rail(0,1,2+tr%3);let S=rail(0,1,9+tr%5);for(let i=1;i<S.length-2;i+=2)rail(S[i],S[i+1],tr%2?2:4);run(adj)}
console.log(JSON.stringify({hosts,steps,leafChecks,rankOne,interior,returnChecks,shared,gapChecks,bills}));
