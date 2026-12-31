function enumerate(n,maxVisits=2000000){
 let A=Array.from({length:n},()=>new Set()),rem=Array.from({length:n},(_,i)=>i<3?2:3),visits=0,complete=0,connected=0,triangleClaw=0,survivors=[],aborted=false;
 const forbidden=[4,7,8,13,14,15,16].filter(l=>l<=n);
 function creates(u,v){
  let seen=1<<u;
  function walk(x,len,mask){
   if(x===v)return forbidden.includes(len+1);
   if(len>=Math.max(...forbidden)-1)return false;
   for(let y of A[x])if(!(mask>>y&1)&&walk(y,len+1,mask|(1<<y)))return true;
   return false
  }return walk(u,0,seen)
 }
 function add(u,v){if(A[u].has(v)||creates(u,v))return false;A[u].add(v);A[v].add(u);rem[u]--;rem[v]--;return true}
 function del(u,v){A[u].delete(v);A[v].delete(u);rem[u]++;rem[v]++}
 function rec(){
  if(++visits>maxVisits){aborted=true;return}
  let u=rem.findIndex(x=>x>0);
  if(u<0){complete++;let Q=[0],s=new Set(Q);for(let j=0;j<Q.length;j++)for(let x of A[Q[j]])if(!s.has(x)){s.add(x);Q.push(x)}if(s.size===n){connected++;if(n===7){let u=[3,4,5,6].find(v=>[...A[v]].every(x=>x<3)&&A[v].size===3);if(u!==undefined&&[3,4,5,6].filter(v=>v!==u).every(v=>[...A[v]].filter(x=>x>=3).length===2))triangleClaw++;}if(survivors.length<4)survivors.push(A.flatMap((a,i)=>[...a].filter(j=>j>i).map(j=>[i,j])))}return}
  for(let v=u+1;v<n;v++)if(rem[v]>Array.from({length:n-u},(_,j)=>j+u).filter(w=>w!==v&&rem[w]>0&&!A[v].has(w)).length)return;
  function choose(start){if(rem[u]===0){rec();return}for(let v=start;v<n;v++){
   if(aborted)return;if(rem[v]<=0||A[u].has(v))continue;if(add(u,v)){choose(v+1);del(u,v)}
  }}choose(u+1)
 }
 rec();return {n,visits,complete,connected,triangleClaw,aborted,survivors}
}
console.log(JSON.stringify([3,5,7,9].map(n=>enumerate(n,1000000))));
