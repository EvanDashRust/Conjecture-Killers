/* Independent check of Alice's same-cycle return theorem. */
"use strict";
function* matchings(V){if(!V.length){yield [];return;}for(let i=1;i<V.length;i++){let a=V[0],b=V[i];for(let M of matchings(V.slice(1,i).concat(V.slice(i+1))))yield [[a,b],...M];}}
function cycleMasks(n,E){let G=Array.from({length:n},()=>[]),masks=new Set();for(let i=0;i<E.length;i++){let [a,b]=E[i];G[a].push([b,i]);G[b].push([a,i]);}
 for(let a=0;a<n;a++){function walk(v,mask,prev,first,len){for(let [w,id] of G[v]){if(id===prev)continue;if(w===a&&len>=1&&id!==first)masks.add(mask);else if(w>a&&!(mask&(1<<w)))walk(w,mask|1<<w,id,len===0?id:first,len+1);}}walk(a,1<<a,-1,-1,0);}
 return [...masks];
}
function pairwise(M){for(let i=0;i<M.length;i++)for(let j=i+1;j<M.length;j++){let [a,b]=M[i],[c,d]=M[j];if(!((a<c&&c<b)!==(a<d&&d<b)))return false;}return true;}
const out=[];
for(let m=1;m<=5;m++){let n=2*m,base=Array.from({length:n},(_,i)=>[i,(i+1)%n]);if(m===1)base=[[0,1],[1,0]];
 let total=0,alive=0,crossing=0,unmatched=0;
 for(let M of matchings(Array.from({length:n},(_,i)=>i))){total++;let C=cycleMasks(n,base.concat(M));let bad=C.some(a=>C.some(b=>!(a&b)));let pair=pairwise(M);if(pair)crossing++;if(!bad){alive++;if(!pair)unmatched++;}}
 if(unmatched!==0||m>=4&&alive!==0)throw Error("packing implication");
 out.push({m,total,alive,crossing});
}
console.log(JSON.stringify(out,null,2));
