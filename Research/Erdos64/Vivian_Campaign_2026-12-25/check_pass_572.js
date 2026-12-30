// Pass 572: exact synthetic graph cycle-set controls for whole-body and one-pole fusion.
// No synthetic body is asserted dyadic-free. Run with node check_pass_572.js.
let seed=572;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
const uniq=a=>[...new Set(a)].sort((a,b)=>a-b),sum=(A,B,c=0)=>uniq(A.flatMap(a=>B.map(b=>a+b+c)));
function eq(a,b){return a.length===b.length&&a.every((x,i)=>x===b[i]);}
function graph(n,E){let A=Array.from({length:n},()=>[]),seen=new Set();for(let [a,b] of E){if(a===b)throw Error("loop");let k=[Math.min(a,b),Math.max(a,b)].join(",");if(seen.has(k))throw Error("duplicate");seen.add(k);A[a].push(b);A[b].push(a);}return A;}
function paths(A,s,t){let ans=[];function walk(v,V){if(v===t){ans.push(V);return;}for(let w of A[v])if(!V.includes(w))walk(w,[...V,w]);}walk(s,[s]);return ans;}
function lengths(A,s,t){return uniq(paths(A,s,t).map(V=>V.length-1));}
function cyc(A){let out=new Set();for(let s=0;s<A.length;s++){function walk(v,V){for(let w of A[v]){if(w===s){if(V.length>=3)out.add(V.length);}else if(w>s&&!V.includes(w))walk(w,[...V,w]);}}walk(s,[s]);}return uniq([...out]);}
function disjoint(a,b){return !a.some(x=>b.includes(x));}
const B=[{n:4,E:[[0,2],[0,3],[1,2],[1,3],[2,3]]},{n:6,E:[[0,1],[0,2],[1,3],...[2,3,4,5].flatMap(a=>[2,3,4,5].filter(b=>b>a).map(b=>[a,b]))]}].map(b=>{let A=graph(b.n,b.E);return {...b,L:lengths(A,0,1),C:cyc(A)}});
let full=0,one=0,common=0,multiple=0,cross=0,wholeNew=0,oneNew=0,twoHubTerms=0,commonWholeNew=0,commonOneNew=0;
for(let z=0;z<420;z++){let n=5+rnd(2),E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rnd(3)===0)E.push([a,b]);let H=graph(n,E),k=2+rnd(2),x=[],y=[];
 for(let i=0;i<k;i++){let a=rnd(n),b=rnd(n-1);if(b>=a)b++;x.push(a);y.push(b);}
 // Mode 0 and 1 force one common attachment site; mode 2 general.
 if(z%3===0){let hub=rnd(n);x=Array(k).fill(hub);y=Array.from({length:k},(_,i)=>(hub+1+i)%n);common++;}
 else if(z%3===1){let hub=rnd(n);y=Array(k).fill(hub);x=Array.from({length:k},(_,i)=>(hub+1+i)%n);}
 if(new Set(x).size<x.length||new Set(y).size<y.length)multiple++;if(x.some(a=>y.includes(a)))cross++;
 const raw=B[rnd(B.length)],L=raw.L,C0=uniq([...cyc(H),...raw.C]);
 // Original graph: disjoint copies with all unit leads.
 let original=[...E],origN=n;for(let i=0;i<k;i++){let q=origN;origN+=raw.n;for(let [a,b] of raw.E)original.push([q+a,q+b]);original.push([x[i],q],[y[i],q+1]);}
 let orig=cyc(graph(origN,original));
 // Complete copy fusion: one raw body, merge both respective poles, retain distinct unit leads.
 const X=uniq(x),Y=uniq(y);let fused=[...E,...raw.E.map(([a,b])=>[n+a,n+b]),...X.map(a=>[a,n]),...Y.map(b=>[b,n+1])];
 let actual=cyc(graph(n+raw.n,fused)),pred=[...C0];
 for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++)pred.push(...lengths(H,X[i],X[j]).map(q=>q+2));
 for(let i=0;i<Y.length;i++)for(let j=i+1;j<Y.length;j++)pred.push(...lengths(H,Y[i],Y[j]).map(q=>q+2));
 for(let a of X)for(let b of Y)pred.push(...sum(lengths(H,a,b),L,2));
 for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++)for(let h=0;h<Y.length;h++)for(let l=0;l<Y.length;l++)if(h!==l)
   for(let P of paths(H,X[i],Y[h]))for(let Q of paths(H,X[j],Y[l]))if(disjoint(P,Q)){pred.push(P.length+Q.length+2);twoHubTerms++;}
 if(!eq(actual,uniq(pred)))throw Error("whole-cycle classification");
 full++;wholeNew+=actual.filter(v=>!orig.includes(v)).length;
 // If x is the common receiver, only new cycles can bypass raw through two y bases+2.
 if(X.length===1){let U=[];for(let i=0;i<Y.length;i++)for(let j=i+1;j<Y.length;j++)U.push(...lengths(H,Y[i],Y[j]).map(q=>q+2));let newC=actual.filter(v=>!orig.includes(v));if(newC.some(v=>!U.includes(v)))throw Error("common whole");commonWholeNew+=newC.length;}
 // One-pole fusion at raw port 0: keep raw copies, identify only that private pole.
 let OneN=n+1,hub=n,oneE=[...E,...X.map(a=>[a,hub])];for(let i=0;i<k;i++){let idx=[hub];for(let j=1;j<raw.n;j++)idx.push(OneN++);for(let [a,b] of raw.E)oneE.push([idx[a],idx[b]]);oneE.push([idx[1],y[i]]);}
 actual=cyc(graph(OneN,oneE));pred=[...C0];
 // Legs at shared pole are either one lead to x, or raw passage + unit to y.
 for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++)pred.push(...lengths(H,X[i],X[j]).map(q=>q+2));
 for(let a of X)for(let b of y)pred.push(...sum(lengths(H,a,b),L,2));
 let pairs=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)pairs.push(...sum(lengths(H,y[i],y[j]),sum(L,L),2));
 pred.push(...pairs);
 if(!eq(actual,uniq(pred)))throw Error("one-pole cycle classification");
 one++;oneNew+=actual.filter(v=>!orig.includes(v)).length;
 if(X.length===1){let newC=actual.filter(v=>!orig.includes(v));if(newC.some(v=>!pairs.includes(v)))throw Error("common one");commonOneNew+=newC.length;}
}
console.log(JSON.stringify({full,one,commonReceiverCases:common,withRepeatedContacts:multiple,crossSharedContacts:cross,wholeNewLengthCount:wholeNew,oneNewLengthCount:oneNew,disjointTwoHubPathPairs:twoHubTerms,commonWholeNewLengths:commonWholeNew,commonOneNewLengths:commonOneNew}));