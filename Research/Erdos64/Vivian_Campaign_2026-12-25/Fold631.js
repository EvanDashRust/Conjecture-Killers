// Pass 631 finite controls. Node; tests exact two-block lifting and projection bills.
// No proof of the order-minimum or parity theorem in this script.
let seed=63112345;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function check(ok,msg){if(!ok)throw Error(msg)}
function pow(n){return n>=2&&(n&(n-1))===0}
function cycles(adj,powerOnly=true){let out=[];for(let s=0;s<adj.length;s++){
 function dfs(v,path,seen){for(const u of adj[v]){
  if(u===s&&path.length>=3&&path[1]<path.at(-1)&&(!powerOnly||pow(path.length)))out.push(path.slice());
  else if(u>s&&!seen.has(u)){seen.add(u);path.push(u);dfs(u,path,seen);path.pop();seen.delete(u)}
 }}dfs(s,[s],new Set([s]));
}return out}
let examples=0,duplicate=0,dyadic=0,railOnly=0,cutOnly=0,twoArm=0,addedEdge=0,nonDyadicExamples=0,actualDyadics=0,sameLabelInBoth=0;
for(let trial=0;trial<12000;trial++){
 let m=3+rand(6),r=1+rand(3),s=2+rand(4),n=m+r+s;let rails=Array.from({length:r},(_,i)=>m+i),cuts=Array.from({length:s},(_,i)=>m+r+i),adj=Array.from({length:n},()=>[]),E=[];
 function add(i,j){if(i===j||adj[i].includes(j))return;adj[i].push(j);adj[j].push(i);E.push([i,j])}
 for(let i=1;i<m;i++)add(i,rand(i));
 for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)if(rand(16)===0)add(i,j);
 for(let a of [...rails,...cuts]){add(a,rand(m));for(let i=0;i<m;i++)if(rand(19)===0)add(a,i)}
 if(cycles(adj).length){actualDyadics++;continue}nonDyadicExamples++;
 let X=m,Y=m+1,mu=i=>i<m?i:i<m+r?X:Y;
 let Q=Array.from({length:m+2},()=>[]),orig=new Map();
 function key(a,b){return Math.min(a,b)+','+Math.max(a,b)}
 let dup=false;
 for(const [a,b] of E){let u=mu(a),v=mu(b),k=key(u,v);if(orig.has(k)){
   let old=orig.get(k);check((a<m&&old.includes(a))||(b<m&&old.includes(b)),'duplicate interior');
   let c1=a<m?b:a,c2=old[0]<m?old[1]:old[0];check(c1!==c2&&mu(c1)===mu(c2),'duplicate distinct labels');duplicate++;dup=true;
 }else{orig.set(k,[a,b]);Q[u].push(v);Q[v].push(u)}}
 if(dup)continue;examples++;
 let injectAdded=Q[X].length<=2&&Q[Y].length<=2; if(injectAdded){Q[X].push(Y);Q[Y].push(X)}
 for(let cyc of cycles(Q)){
   dyadic++;
   let marked=cyc.filter(v=>v===X||v===Y);
   check(marked.length>0,'cannot be original dyadic');
   let hasAdded=injectAdded&&cyc.some((v,i)=>key(v,cyc[(i+1)%cyc.length])===key(X,Y));
   function liftPath(path){
      let out=[];
      for(let i=0;i+1<path.length;i++){
        let u=path[i],v=path[i+1],ab=orig.get(key(u,v));check(!!ab,'real edge');
        let a=mu(ab[0])===u?ab[0]:ab[1],b=a===ab[0]?ab[1]:ab[0];
        if(i===0)out.push(a);else check(out.at(-1)===a,'interior continuity');
        out.push(b)
      }
      check(new Set(out).size===out.length,'lifted simple path');
      check(out.slice(1,-1).every(i=>i<m),'proper interior');
      return out
   }
   function rotate(i){return cyc.slice(i).concat(cyc.slice(0,i))}
   if(marked.length===1){
      let rr=rotate(cyc.indexOf(marked[0]));rr.push(rr[0]);let a=liftPath(rr);check(a[0]!==a.at(-1)&&mu(a[0])===mu(a.at(-1))&&pow(a.length-1),'proper power');
      if(marked[0]===X)railOnly++;else cutOnly++;
   }else{
      let rr=rotate(cyc.indexOf(X));rr.push(X);let j=rr.indexOf(Y);
      if(hasAdded){
         let path=j===1?rr.slice(j):rr.slice(0,j+1);
         let a=liftPath(path);check(pow(a.length),'power minus one');addedEdge++;
      }else{
         let a=liftPath(rr.slice(0,j+1)),b=liftPath(rr.slice(j));
         check(!a.slice(1,-1).some(t=>b.slice(1,-1).includes(t)),'private interiors');
         check(pow(a.length+b.length-2),'two-arm exact price');
         check(a[0]!==b.at(-1)||a.at(-1)!==b[0],'not original dyadic');
         if(a[0]===b.at(-1))sameLabelInBoth++;
         twoArm++;
      }
   }
 }
}
// Fixed-price capacity count: at most 2s witnesses per power.
let caps=0;
for(let s=1;s<=40;s++)for(let k=1;k<=20;k++){
 let n=2*s*k+1;let B=2**k;
 check(n>2*s*Math.floor(Math.log2(B)),'capacity');
 caps++;
}
console.log(JSON.stringify({nonDyadicExamples,actualDyadics,examples,duplicate,dyadic,railOnly,cutOnly,twoArm,addedEdge,sameLabelInBoth,caps},null,2))