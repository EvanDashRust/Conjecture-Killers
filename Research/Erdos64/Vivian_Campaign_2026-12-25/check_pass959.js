// Pass959: induced hull at an empty next price; rank-one activation; short witness basis covers actual edges.
const assert=(x,s)=>{if(!x)throw Error(s)};let seed=959,rnd=()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296;
let hosts=0,gaps=0,induced=0,rankOne=0,ears=0,basisCovers=0,arith=0,fullDeficit=0;
function run(n,ed){let adj=Array.from({length:n},()=>[]);for(let i=0;i<ed.length;i++){let [x,y]=ed[i];adj[x].push([y,i]);adj[y].push([x,i])}
 let ps=[];const dfs=(v,U,p,m)=>{if(v===1){ps.push({p,m,c:p.length-1});return}for(let [w,id] of adj[v])if(!(U&(1<<w)))dfs(w,U|(1<<w),[...p,w],m|(1n<<BigInt(id)))};dfs(0,1,[0],0n);if(!ps.length)return;hosts++;ps.sort((x,y)=>x.c-y.c);
 let values=[...new Set(ps.map(p=>p.c))],hulls=[];
 for(let a of values){let low=ps.filter(p=>p.c<=a),V=new Set(low.flatMap(p=>p.p)),E=low.reduce((u,p)=>u|p.m,0n),cnt=ed.filter((_,i)=>E&(1n<<BigInt(i))).length,beta=cnt-V.size+1;
 let B=new Map(),cover=ps[0].m,picked=1;for(let p of low){let x=p.m^ps[0].m;while(x){let i=x.toString(2).length-1;if(B.has(i))x^=B.get(i);else{B.set(i,x);cover|=p.m;picked++;break}}}
 assert(cover===E&&picked===beta+1,"actual witness basis covers every edge");basisCovers++;
 let inducedE=ed.reduce((m,[x,y],i)=>V.has(x)&&V.has(y)?m|(1n<<BigInt(i)):m,0n);
 if(!ps.some(p=>p.c===a+1)){assert(E===inducedE,"empty next price means induced=edge hull");gaps++}if(E===inducedE)induced++;
 hulls.push({a,V,E,beta})
 }
 for(let i=0;i<hulls.length;i++)for(let j=i+1;j<hulls.length;j++){let A=hulls[i],B=hulls[j],r=B.beta-A.beta;if(r!==1)continue;rankOne++;
 let N=[...B.V].filter(x=>!A.V.has(x)),NE=ed.filter((_,k)=>(B.E&(1n<<BigInt(k)))&&!(A.E&(1n<<BigInt(k))));
 let deg=new Map([[-1,0],...N.map(v=>[v,0])]);for(let [x,y] of NE){let a=A.V.has(x)?-1:x,b=A.V.has(y)?-1:y;deg.set(a,deg.get(a)+1);deg.set(b,deg.get(b)+1)}
 assert([...deg.values()].every(d=>d===2),"rank-one quotient is one cycle");assert(NE.length===N.length+1,"rank one ear count");if(N.length){ears++;let full=N.filter(v=>adj[v].length>=3);fullDeficit+=full.length;for(let v of full)assert(ed.some(([x,y],k)=>(x===v||y===v)&&!(B.E&(1n<<BigInt(k)))),"full site owes future edge")}
 }
}
for(let tr=0;tr<1050;tr++){let n=6+tr%5,ed=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rnd()<.28)ed.push([i,j]);run(n,ed)}
for(let tr=0;tr<100;tr++){let n=5+tr%4,ed=[];for(let i=0;i<n;i++)ed.push([i,i+1]);let N=n+1;for(let i=0;i<n;i+=2){let x=N++,y=N++,z=N++;ed.push([i,x],[x,y],[y,z],[z,i+1])}let edges=ed.map(([x,y])=>[x===n?1:x===1?n:x,y===n?1:y===1?n:y]);run(N,edges)}
// Integer dyadic-window phase and the safe bound a<2d-E.
for(let d=1;d<=100;d++)for(let l=1;l<=80;l++)for(let E=0;E<10;E++){let u=2*l+E,W=u-l,T=4;while(T<d+l)T*=2;if(d+u>=T)continue;let a=T-u-1;assert(a>=d&&a<2*d-E&&T-l+1-a===W+2,"bank phase");arith++}
console.log(JSON.stringify({hosts,gaps,induced,rankOne,ears,basisCovers,arith,fullDeficit}));
