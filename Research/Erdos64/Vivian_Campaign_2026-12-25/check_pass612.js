// Pass 612 independent finite controls: vertex-expansion through bounded connected bags.
let rng=0x612BEEF;function rnd(n){rng=(Math.imul(rng,1664525)+1013904223)>>>0;return rng%n}
function pc(v){let c=0;while(v){v&=v-1;c++}return c}
function edges(n){return Array(n).fill(0)}
function add(a,i,j){a[i]|=1<<j;a[j]|=1<<i}
function expansion(a){let num=1,den=1,n=a.length,full=(1<<n)-1;let ct=0;
 for(let s=1;s<=full;s++){let k=pc(s);if(2*k>n)continue;let z=0;for(let i=0;i<n;i++)if(s>>i&1)z|=a[i];let v=pc(z&~s);if(v*den<num*k){num=v;den=k}ct++}
 return {num,den,ct}}
let graphs=0,subsets=0,minors=0;
for(let n=2;n<=5;n++){const es=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)es.push([i,j]);for(let mask=1;mask<(1<<es.length);mask++){let a=edges(n);for(let i=0;i<es.length;i++)if(mask>>i&1)add(a,...es[i]);const h=expansion(a);if(!h.num)continue;graphs++;
 for(let rep=0;rep<4;rep++){let sizes=Array.from({length:n},()=>1+rnd(3));let offsets=[],N=0;for(let b of sizes){offsets.push(N);N+=b}if(N>14)continue;let g=edges(N);
 for(let i=0;i<n;i++)for(let j=1;j<sizes[i];j++)add(g,offsets[i]+j,offsets[i]+rnd(j));
 for(let i=0;i<es.length;i++)if(mask>>i&1){let [u,v]=es[i];add(g,offsets[u]+rnd(sizes[u]),offsets[v]+rnd(sizes[v]))}
 let k=expansion(g);let b=Math.max(...sizes);if(k.num*b*(h.den+h.num)<h.num*k.den)throw Error('bad lift '+JSON.stringify({a,g,h,k,b}));subsets+=k.ct;minors++;
 }}}
console.log(JSON.stringify({graphs,models:minors,subsets}));

// Grid-cell augmentation: independent H recomputation, no use of a preselected diagonal.
function nonsingular(P,Q){let n=P.length,pos=new Map(Q.map((v,i)=>[v,i])),h=[];for(let i=0;i<n;i++){let r=0,k=0;for(let j=0;j<n;j++)if(i!==j&&((i<j)!==(pos.get(P[i])<pos.get(P[j])))){r|=1<<j;k++}if(k%2===0)r|=1<<i;h.push(r)}for(let c=0;c<n;c++){let i=c;while(i<n&&!(h[i]>>c&1))i++;if(i===n)return false;[h[c],h[i]]=[h[i],h[c]];for(let j=c+1;j<n;j++)if(h[j]>>c&1)h[j]^=h[c]}return true}
function perm(n){let q=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){let j=rnd(i+1);[q[i],q[j]]=[q[j],q[i]]}return q}
let seeds=0,positive=0,negative=0,multi=0;
for(let rep=0;rep<16000;rep++){let n=8+rnd(13),q=perm(n),p=Array.from({length:n},(_,i)=>i),pos=new Map(q.map((x,i)=>[x,i])),r=2+2*rnd(Math.floor(n/2)-1),ss=new Set(perm(n).slice(0,r)),P=p.filter(x=>ss.has(x)),Q=q.filter(x=>ss.has(x));if(!nonsingular(P,Q))continue;seeds++;let grid=new Map();for(let x of p)if(!ss.has(x)){let i=P.filter(y=>y<x).length,j=Q.filter(y=>pos.get(y)<pos.get(x)).length,k=i+','+j;if(!grid.has(k))grid.set(k,{i,j,names:[]});grid.get(k).names.push(x)}
let rows=new Set(),cols=new Set(),chosen=new Set(ss),count=0;for(let g of grid.values())if(g.names.length>=2){if((g.i+g.j)%2){let set=new Set([...ss,...g.names.slice(0,2)]);if(nonsingular(p.filter(x=>set.has(x)),q.filter(x=>set.has(x))))throw Error('odd passed');negative++}else if(!rows.has(g.i)&&!cols.has(g.j)){rows.add(g.i);cols.add(g.j);g.names.slice(0,2).forEach(x=>chosen.add(x));count++}}
if(count){if(!nonsingular(p.filter(x=>chosen.has(x)),q.filter(x=>chosen.has(x))))throw Error('even failed');positive++;if(count>1)multi++}}
console.log(JSON.stringify({seeds,positive,negative,multi}));
