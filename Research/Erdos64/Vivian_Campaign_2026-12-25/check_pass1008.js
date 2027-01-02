// Pass 1008: finite checks of generalized crossings and two-switch compatibility.
function ck(x,m){if(!x)throw Error(m)}
function key(a,b){return a<b?a+','+b:b+','+a}
function es(P){return new Set(P.slice(1).map((v,i)=>key(P[i],v)))}
function paths(G,s,t){let out=[],seen=new Set([s]);function f(x,P){if(x===t){out.push(P);return}for(let y=0;y<G.length;y++)if(G[x][y]&&!seen.has(y)){seen.add(y);f(y,P.concat(y));seen.delete(y)}}f(s,[s]);return out}
function cost(P,G){let c=0;for(let i=1;i<P.length;i++)c+=G[P[i-1]][P[i]];return c}
function xor(A,B){return new Set([...A].filter(x=>!B.has(x)).concat([...B].filter(x=>!A.has(x))))}
function connectedDegrees(E,s=null,t=null){let adj=new Map();for(let k of E){let [a,b]=k.split(',').map(Number);for(let [x,y] of [[a,b],[b,a]]){if(!adj.has(x))adj.set(x,[]);adj.get(x).push(y)}}
 if(!adj.size)return false;for(let [x,ys] of adj)if(ys.length!==((x===s||x===t)?1:2))return false;
 if(s!==null&&(!adj.has(s)||!adj.has(t)))return false;
 let x=[...adj.keys()][0],seen=new Set([x]),q=[x];for(let j=0;j<q.length;j++)for(let y of adj.get(q[j]))if(!seen.has(y)){seen.add(y);q.push(y)}return seen.size===adj.size;
}
function oneEar(P,Q){let i=0,j=0;while(i+1<Math.min(P.length,Q.length)&&P[i+1]===Q[i+1])i++;
 while(j+1<Math.min(P.length,Q.length)-i&&P[P.length-2-j]===Q[Q.length-2-j])j++;
 let A=P.slice(i,P.length-j),B=Q.slice(i,Q.length-j);return A.length>=2&&B.length>=2&&A[0]===B[0]&&A.at(-1)===B.at(-1)&&!A.slice(1,-1).some(x=>B.includes(x))}
const L=[[0,2,1,3,1,6,0],[2,0,4,0,4,4,0],[1,4,0,0,0,1,5],[3,0,0,0,0,7,0],[1,4,0,0,0,7,2],[6,4,1,7,7,0,3],[0,0,5,0,2,3,0]].map(r=>r.map(x=>3*x));
const A=69,B=78,t=256,l=179,u=186;
let ps=paths(L,0,6),lo=ps.filter(P=>cost(P,L)<=A),hi=ps.filter(P=>cost(P,L)>=B),minSingle=Infinity,minGeneral=Infinity,cyclePairs=0;
ck(ps.every(P=>cost(P,L)<=A||cost(P,L)>=B),'gap');
for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)if(L[i][j])ck(lo.some(P=>es(P).has(key(i,j))),'full low hull');
for(let P of lo)for(let Q of hi){let X=xor(es(P),es(Q));if(!connectedDegrees(X))continue;let w=[...X].reduce((a,k)=>{let [i,j]=k.split(',').map(Number);return a+L[i][j]},0);cyclePairs++;minGeneral=Math.min(minGeneral,w);if(oneEar(P,Q))minSingle=Math.min(minSingle,w)}
ck(minGeneral===39&&minSingle===42,'generally smaller crossing');
let pow=n=>n>=4&&(n&(n-1))===0;
for(let P of ps)for(let f=l;f<=u;f++)ck(!pow(cost(P,L)+f),'bank');
let orientChecks=0,twoRailChecks=0;
let P=[0,1,2,3,4,5,6],X=new Set([key(1,2),key(4,5),key(1,4),key(2,5)]);
ck(connectedDegrees(xor(es(P),X),0,6),'base switch');
for(let flip1=0;flip1<2;flip1++)for(let flip2=0;flip2<2;flip2++)for(let order=0;order<2;order++){
 let a=flip1?[2,1]:[1,2],b=flip2?[5,4]:[4,5],q=[0,...(order?b:a),7,...(order?a:b),6];
 ck(connectedDegrees(xor(es(q),X),0,6)===(flip1===flip2),'relative orientation');orientChecks++;
}
// Ordered reverse crosslinks on common outward-oriented rails; each subset
// toggles one simple cycle per selected pair and produces two genuine routes.
for(let k=1;k<=8;k++){
 let rail1=Array.from({length:3*k+1},(_,i)=>i),rail2=Array.from({length:3*k+1},(_,i)=>i+3*k+1);
 let x=rail1.at(-1),y=rail2.at(-1),v=2*(3*k+1);
 let P=rail1.concat([v],rail2.slice().reverse()),Q=rail1.concat([v+1],rail2.slice().reverse());
 for(let mask=0;mask<2**k;mask++){
  let a=es(P),b=es(Q),old=xor(a,b);
  for(let i=0;i<k;i++)if((mask>>i)&1){let a1=rail1[3*i+1],a2=rail1[3*i+2],b1=rail2[3*i+1],b2=rail2[3*i+2];
    let C=new Set([key(a1,a2),key(b1,b2),key(a1,b2),key(a2,b1)]);a=xor(a,C);b=xor(b,C);
    ck(connectedDegrees(a,rail1[0],rail2[0])&&connectedDegrees(b,rail1[0],rail2[0]),'ordered pair switches preserve both paths');
    ck([...xor(a,b)].sort().join() === [...old].sort().join(),'same difference');twoRailChecks++;
  }
 }
}
console.log(JSON.stringify({cyclePairs,minGeneral,minSingle,orientChecks,twoRailChecks,pathCount:ps.length}));