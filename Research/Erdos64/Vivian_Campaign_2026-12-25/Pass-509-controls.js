{
// Positive three-arm tree arithmetic, logical cap10 and exceptional cap11.
const assert=(x,m)=>{if(!x)throw Error(m)},pow=x=>x>0&&Number.isInteger(Math.log2(x));
let tested=0,low11=[],low12=[];
for(let a=1;a<=20;a++)for(let b=a;b<=20;b++)for(let c=b;c<=20;c++){
 let v=[a+b,a+c,b+c];if(v.some(pow))continue;tested++;assert(v[1]+v[2]>=11,"three-arm lower bound");
 if(v[1]+v[2]<=11)low11.push([a,b,c,pow(a+b+c)]);
 if(v[1]+v[2]<=12)low12.push([a,b,c,pow(a+b+c)]);
}
assert(low11.length===2&&low11[0].join(",")==="1,2,4,false"&&low11[1].join(",")==="2,3,3,true","cap11 triples");
console.log("Power-free arm triples "+tested+"; through-two cap11 "+JSON.stringify(low11)+"; cap12 "+JSON.stringify(low12));
// Physical boundary peeling: incidence-only finite checks on randomly generated small families.
let seed=0xab2d23, rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n},checked=0,rejected=0;
for(let i=0;i<10000;i++){let b=3+rnd(12),c=1+rnd(4*b),sets=[];for(let j=0;j<c;j++){let S=new Set();while(S.size<3+rnd(Math.min(5,b-2)))S.add(rnd(b));sets.push([...S])}
 let remaining=sets.slice(),removed=0,used=new Set();
 while(remaining.length){let deg=Array(b).fill(0);for(let S of remaining)for(let u of S)deg[u]++;let u=deg.findIndex(x=>x>0&&x<=2);if(u<0){assert(deg.every(x=>x===0||x>=3),"invalid closed family");rejected++;break}assert(!used.has(u),"double charge");used.add(u);let k=remaining.length;remaining=remaining.filter(S=>!S.includes(u));removed+=k-remaining.length}
 assert(removed<=2*b,"peel over budget");if(!remaining.length){assert(c<=2*b,"peel accepted excess");checked++}
}
console.log("Boundary-peel fixtures: "+checked+" exhaust; "+rejected+" leave a minimum-three incidence subfamily.");
for(let C of [4,6,8,10,11,20]){let L=5*(C+2),B=4n*3n**BigInt(L+1);console.log("Restored logical band cap C="+C+" L="+L+" B="+B);}
for(let P of [8,16,24,40]){let z=2n*3n**BigInt(4*P*P+1);console.log("Physical core bound P="+P+" decimal digits="+z.toString().length);}

}
{
const pow=x=>x>=2&&Number.isInteger(Math.log2(x));
function chk(n,E,X,Y){
 let G=Array.from({length:n},()=>[]);for(let [u,v,w]of E){G[u].push([v,w]);G[v].push([u,w])}
 let C=new Set(),P=new Set(),pair={};
 for(let i of X){let S=new Set([i]);function f(u,c){if(Y.includes(u)&&u!==i){P.add(c);(pair[i+","+u]??=new Set()).add(c)}for(let [v,w]of G[u])if(!S.has(v)){S.add(v);f(v,c+w);S.delete(v)}}f(i,0)}
 for(let i=0;i<n;i++){let S=new Set([i]);function cyc(u,c,l){for(let [v,w]of G[u]){if(v===i){if(l>=3)C.add(c+w)}else if(v>i&&!S.has(v)){S.add(v);cyc(v,c+w,l+1);S.delete(v)}}}cyc(i,0,1)}
 const cap=G.map(L=>L.map(z=>z[0]));cap.push([...X,n+1],[...Y,n]);for(let x of X)cap[x].push(n);for(let y of Y)cap[y].push(n+1);
 let conn=true;for(let u=0;u<n+2;u++)for(let v=u+1;v<n+2;v++){let s=0;while(s===u||s===v)s++;let Q=[s],S=new Set(Q);for(let i=0;i<Q.length;i++)for(let w of cap[Q[i]])if(w!==u&&w!==v&&!S.has(w)){S.add(w);Q.push(w)}if(Q.length!==n)conn=false}
 return {max:Math.max(...P),cycles:[...C].sort((a,b)=>a-b),dyadic:[...C].filter(pow),pair:Object.fromEntries(Object.entries(pair).map(([k,S])=>[k,[...S].sort((a,b)=>a-b)])),conn};
}

for(let t of [3,4,7]){
 let E=[],n=4+t,X=[0,2],Y=[1,3];for(let i=4;i<n;i++)E.push([0,i,2],[1,i,1],[2,i,4]);E.push([2,3,1],[0,3,3]);
 let interior=chk(n,E,X,Y),capE=E.map(([u,v,w])=>[u,v,2*w]);for(let x of X)capE.push([n,x,1]);for(let y of Y)capE.push([n+1,y,1]);
 let full=chk(n+2,capE,[n],[n+1]);if(!interior.conn||interior.max!==11||interior.dyadic.length||full.dyadic.length)throw Error("counterfamily failed");
 let cap=E.map(([u,v])=>[u,v]);for(let x of X)cap.push([n,x]);for(let y of Y)cap.push([n+1,y]);cap.push([n,n+1]);let cut=0;
 for(let m=0;m<2**(n+2);m++)if((m>>n&1)&&!(m>>(n+1)&1)){let s=0;for(let j=0;j<n+2;j++)s+=m>>j&1;if(s<2||n+2-s<2)continue;let k=cap.filter(([u,v])=>(m>>u&1)!==(m>>v&1)).length;if(k===3)cut++}
 if(cut)throw Error("proper marker cut");
 console.log("Sharp weighted family "+JSON.stringify({t,interior,fullCycles:full.cycles,fullDyadic:full.dyadic,paths:full.pair,properMarkerCuts:cut}));
}

}
