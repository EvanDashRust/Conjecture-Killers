// Pass 1009: exact perfect matching certificate, no graph/analytic oracle.
function assert(x,m){if(!x)throw Error(m)}
function matchings(a){if(!a.length)return [[]];let x=a[0],out=[];for(let i=1;i<a.length;i++)for(let M of matchings(a.slice(1,i).concat(a.slice(i+1))))out.push([[x,a[i]],...M]);return out}
function connected(A,B,n){
 let adj=Array.from({length:n},()=>[]);for(let [x,y] of [...A,...B]){adj[x].push(y);adj[y].push(x)}
 let s=new Set([0]),q=[0];for(let j=0;j<q.length;j++)for(let y of adj[q[j]])if(!s.has(y)){s.add(y);q.push(y)}return s.size===n
}
function key([a,b]){return Math.min(a,b)+','+Math.max(a,b)}
const n=8,I=[[0,1],[2,3],[4,5],[6,7]],P=[[1,2],[3,4],[5,6],[7,0]],all=matchings(Array.from({length:n},(_,i)=>i)),Q=all.filter(M=>connected(I,M,n)),cands=Q.filter(M=>connected(P,M,n));
assert(all.length===105&&Q.length===48&&cands.length===20,'counts');
const possible=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!I.some(e=>key(e)===key([a,b])))possible.push(key([a,b]));
assert(possible.length===24,'cross pairs');
let hist={},pairChecks=0,tripleChecks=0,blockingTriples=0,star=0,path=0;
for(let q of Q){
 let valid=cands.filter(e=>connected(e,q,n)).map(e=>new Set(e.map(key)));
 assert(valid.length>=6,'universal');
 hist[valid.length]=(hist[valid.length]||0)+1;
 for(let i=0;i<24;i++)for(let j=i+1;j<24;j++){
  assert(valid.some(m=>!m.has(possible[i])&&!m.has(possible[j])),'two-edge robustness');pairChecks++;
  for(let k=j+1;k<24;k++){
   tripleChecks++;let B=[possible[i],possible[j],possible[k]];
   if(valid.every(m=>B.some(e=>m.has(e)))){
    blockingTriples++;let deg=Array(8).fill(0);for(let e of B)for(let x of e.split(',').map(Number))deg[x]++;
    let shape=deg.filter(x=>x).sort((a,b)=>b-a).join('');
    assert(shape==='3111'||shape==='2211','blocker is star or 3-edge path');if(shape==='3111')star++;else path++;
   }
  }
 }
}
// Three intervals really can fail, even with all possible matchings.
let i3=[[0,1],[2,3],[4,5]],p3=[[1,2],[3,4],[5,0]],q3=[[0,3],[1,4],[2,5]];
assert(connected(i3,p3,6)&&connected(i3,q3,6),'valid orders');assert(matchings([0,1,2,3,4,5]).filter(e=>connected(i3,e,6)&&connected(p3,e,6)&&connected(q3,e,6)).length===0,'three interval countercontrol');
// Double-count bad inter-interval pairs for quartets, and direct same-sign
// two-interval constraints for all splits of m intervals.
let doubleChecks=0,signChecks=0;
for(let m=4;m<=100;m++){let quartets=m*(m-1)*(m-2)*(m-3)/24,multip=(m-2)*(m-3)/2;
 assert(3*quartets/multip===m*(m-1)/4,'double count');doubleChecks++;
 for(let a=0;a<=m;a++){let b=m-a,same=a*(a-1)/2+b*(b-1)/2;assert(same>=m*(m-2)/4,'same orientation count');signChecks++}
}
console.log(JSON.stringify({hist,pairChecks,tripleChecks,blockingTriples,star,path,doubleChecks,signChecks}));