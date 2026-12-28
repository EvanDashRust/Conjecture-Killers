console.log(JSON.stringify(// Pass355: additive quartet transfer, bounded-deficit band tests, and tree bare-component charge.
(function(){
let metrics=0,quartets=0,reconPairs=0,signedEdges=0,treePatterns=0,signedBounds=0,oneContact=0,netNegative=0,cycles=0,passingLists=0,two=0,three=0,exactBand=0,seed=355;
const rng=(n)=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};
const assert=(c,m)=>{if(!c)throw Error(m);};
function makeTree(t){
 let E=[[0,t],[1,t],[2,t]],n=t+1;
 for(let i=3;i<t;i++){let j=rng(E.length),[a,b]=E.splice(j,1)[0],v=n++;E.push([a,v],[b,v],[i,v]);}
 return E;
}
function routes(E,t){
 let n=1+Math.max(...E.flat()),A=Array.from({length:n},()=>[]);for(let k=0;k<E.length;k++){let [u,v]=E[k];A[u].push([v,k]);A[v].push([u,k]);}
 let P=Array.from({length:t},()=>[]);
 function go(v,p,t){if(v===t)return [];for(let [u,e] of A[v])if(u!==p){let r=go(u,v,t);if(r)return [e,...r];}return null;}
 for(let i=0;i<t;i++)for(let j=0;j<t;j++)P[i][j]=go(i,-1,j);return P;
}
function recon(E,leaves,D){
 if(leaves.length===2){assert(E.length===1,"two leaf edge");return new Map([[E[0].join(","),D[leaves[0]][leaves[1]]]]);}
 let A=new Map();for(let [u,v] of E){if(!A.has(u))A.set(u,[]);if(!A.has(v))A.set(v,[]);A.get(u).push(v);A.get(v).push(u);}
 let L=new Set(leaves),v=[...A.keys()].find(x=>!L.has(x)&&A.get(x).filter(y=>L.has(y)).length>=2),[a,b]=A.get(v).filter(x=>L.has(x)),i=leaves.find(x=>x!==a&&x!==b);
 let pa=(D[a][b]+D[a][i]-D[b][i])/2,pb=D[a][b]-pa;
 for(let j of leaves)if(j!==a&&j!==b)assert(D[a][j]-D[b][j]===pa-pb,"cherry differences");
 let F=E.filter(([x,y])=>x!==a&&y!==a),supp=A.get(v).length===3,merged;
 if(supp){let u=A.get(v).find(x=>x!==a&&x!==b);F=F.filter(([x,y])=>x!==v&&y!==v);merged=[b,u];F.push(merged);}
 let w=recon(F,leaves.filter(x=>x!==a),D);
 function key(x,y){return E.find(([p,q])=>p===x&&q===y||p===y&&q===x).join(",");}
 if(supp){let k=merged.join(","),m=w.get(k);assert(m!==undefined,"merged edge absent");w.delete(k);w.set(key(v,b),pb);w.set(key(v,merged[1]),m-pb);}
 else assert(w.get(key(v,b))===pb,"unsuppressed leaf weight");
 w.set(key(v,a),pa);return w;
}
for(let i=0;i<3000;i++){
 let t=3+rng(7),E=makeTree(t),P=routes(E,t),w=E.map(()=>rng(40)-10),D=P.map(z=>z.map(q=>q.reduce((s,e)=>s+w[e],0)));
 let p=recon(E,Array.from({length:t},(_,i)=>i),D);
 for(let e of E)if(p.get(e.join(","))<0)signedEdges++;
 for(let a=0;a<t;a++)for(let b=a+1;b<t;b++){let d=P[a][b].reduce((x,e)=>x+p.get(E[e].join(",")),0);assert(d===D[a][b],"tree metric replay");reconPairs++;}
 // Original positive lengths and exact signed lower identities on all tied quartet sums.
 let l=E.map(()=>1+rng(50)),M=P.map(z=>z.map(q=>q.reduce((s,e)=>s+l[e],0)));
 for(let a=0;a<t;a++)for(let b=a+1;b<t;b++)for(let c=b+1;c<t;c++)for(let d=c+1;d<t;d++){
  let X=[M[a][b]+M[c][d],M[a][c]+M[b][d],M[a][d]+M[b][c]],Y=[D[a][b]+D[c][d],D[a][c]+D[b][d],D[a][d]+D[b][c]];
  // The topology gives the vertex-disjoint pair equality independent of signs.
  let pathPairs=[[P[a][b],P[c][d]],[P[a][c],P[b][d]],[P[a][d],P[b][c]]];
  for(let j=0;j<3;j++)for(let k=j+1;k<3;k++){
   let x=pathPairs[j].flat().sort((x,y)=>x-y).join(","),y=pathPairs[k].flat().sort((x,y)=>x-y).join(",");
   if(x===y){assert(X[j]===X[k]&&Y[j]===Y[k],"topological quartet equality");quartets++;}
  }
 }
 metrics++;
 let b=E.map(()=>rng(3)===0),nodes=new Set(Array.from({length:1+Math.max(...E.flat())},(_,i)=>i)),groups=[];
 while(nodes.size){let v=nodes.values().next().value,Q=new Set([v]),q=[v];nodes.delete(v);for(let i=0;i<q.length;i++)for(let j=0;j<E.length;j++)if(b[j]&&E[j].includes(q[i])){let x=E[j][0]===q[i]?E[j][1]:E[j][0];if(!Q.has(x)){Q.add(x);nodes.delete(x);q.push(x);}}
  groups.push(Q);
 }
 let excess=groups.reduce((s,Q)=>s+Math.max(0,[...Q].filter(v=>v<t).length-1),0);
 let a=b.map(x=>x?1:-(1+rng(4))),cost=a.reduce((x,y)=>x+y,0),extra=a.filter(x=>x<0).reduce((s,x)=>s-x-1,0);
 assert(cost<=2*excess-1-extra,"bare component bound");signedBounds++;treePatterns++;
 if(excess===0){oneContact++;assert(cost<=-1,"one contact/component");}
 if(cost<0)netNegative++;
}
// Algebraic pair interval checks on path cores, allowing deficits >1 including negative offsets.
function power(lo,hi){let d=2;while(2*d<lo)d*=2;return d<lo&&hi<2*d?d:0;}
function masks(n,E){let A=Array.from({length:n},()=>[]),S=new Set();for(let i=0;i<E.length;i++){let [u,v]=E[i];A[u].push([v,i]);A[v].push([u,i]);}function go(s,p,es){let u=p.at(-1);for(let [v,e] of A[u]){if(v===s&&p.length>=3)S.add([...es,e].sort((a,b)=>a-b).join(","));else if(v>s&&!p.includes(v))go(s,[...p,v],[...es,e]);}}
 for(let i=0;i<n;i++)go(i,[i],[]);for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++)if(E[i][0]===E[j][0]&&E[i][1]===E[j][1])S.add(i+","+j);
 return [...S].map(s=>s.split(",").map(Number));}
for(let j=0;j<3000;j++){
 let n=4+rng(7),L=n-1,B=2+rng(9),K=L+B+1,G=8*K,E=[];
 for(let i=0;i<n-1;i++)E.push([i,i+1,1,1,null]);
 let k=1+rng(5),F=[];
 for(let i=0;i<k;i++){let x=rng(n-1),y=x+1+rng(n-x-1),len=y-x,delta=3-len+rng(B+len-2),r=Math.ceil((len-delta+1)/2)+rng(Math.max(1,len-Math.ceil((len-delta+1)/2))),P=2**Math.ceil(Math.log2(G+B+L+1)),ell=P-r;if(r>=len||ell<G||delta>B||power(ell+len,2*ell-delta+len)!==P)continue;F.push([x,y,ell,2*ell-delta,{r,P}]);}
 if(!F.length)continue;let edges=[...E,...F],all=true,records=[];
 for(let C of masks(n,edges)){let I=C.filter(i=>i>=E.length).map(i=>i-E.length);if(!I.length)continue;cycles++;let y=C.length-I.length,lo=y,hi=y,r=0,P=0;for(let i of I){lo+=F[i][2];hi+=F[i][3];r+=F[i][4].r;P+=F[i][4].P;}let d=power(lo,hi);if(!d){all=false;continue;}
  if(I.length<=3)assert(Math.abs(d-P)<Math.min(...I.map(i=>F[i][4].P)),"bounded deficit power error");
  if(I.length===2)two++;if(I.length===3)three++;
  records.push([I.length,y,r,d,P]);
 }
 if(all){passingLists++;for(let [k,y,r,d,P] of records){assert(k<=2&&d===P&&y>=r+1,"all-passing band");exactBand++;}}
}
return {metrics,quartets,reconPairs,signedEdges,treePatterns,signedBounds,oneContact,netNegative,cycles,passingLists,two,three,exactBand,status:"passed"};
})(),null,2));
