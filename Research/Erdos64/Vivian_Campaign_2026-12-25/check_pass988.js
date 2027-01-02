// Pass 988: exact high-separator debt and two-root directed escape tests.
// Synthetic incidence matrices, not claimed to be physically realizable minima.
const assert=(x,s)=>{if(!x)throw Error(s)};
let checked=0,valid=0,subsets=0,fan=0,triples=0,saturated=0;
function test(R,extra){checked++;let m=R[0].length,k=R.length,D=Array.from({length:m},(_,j)=>Math.max(5,extra[j]+R.reduce((s,a)=>s+a[j],0)));
 let O=R.map(a=>a.map((v,j)=>v>=D[j]-2?j:-1).filter(j=>j>=0));if(O.some(o=>!o.length))return;
 let U=Array(m).fill(0);for(let S=1;S<(1<<k);S++){U.fill(0);for(let i=0;i<k;i++)if(S>>i&1)for(let j=0;j<m;j++)U[j]+=R[i][j];if(U.filter(x=>x>0&&x<=2).length<2)return}
 valid++;assert(new Set(O.flat()).size===O.flat().length,'owner disjoint');
 let T=Array.from({length:m},(_,j)=>R.some(a=>a[j]>0)).filter(Boolean).length;assert(O.flat().length<=T-2,'aggregate debt cap');assert(R.every(a=>a.filter(v=>v>0).length>=3),'3 actual contacts');
 if(m===3){assert(k===1&&O[0].length===1,'triple unique owner');triples++}
 if(k===m-2)saturated++;
 let owner=O.map(o=>o[0]),OS=new Set(owner),arcs=new Map(owner.map((v,i)=>[v,R[i].map((n,j)=>n&&j!==v?j:-1).filter(j=>j>=0)]));
 for(let S=1;S<(1<<k);S++){let I=new Set(owner.filter((_,i)=>S>>i&1)),A=new Set();for(let v of I)for(let w of arcs.get(v))if(!I.has(w))A.add(w);assert(A.size>=2,'Hall+2 escape');subsets++}
 for(let v of owner){let paths=[];function dfs(w,seen,list){if(!OS.has(w)){paths.push(list);return}for(let z of arcs.get(w))if(!seen.has(z)){seen.add(z);dfs(z,seen,[...list,z]);seen.delete(z)}}dfs(v,new Set([v]),[v]);let f=paths.some((p,i)=>paths.slice(i+1).some(q=>p.slice(1).every(w=>!q.includes(w))));assert(f,'directed two escape roots');fan++}
}
for(let k of [1,2])for(let z=0;z<5**(3*k);z++){let R=[],t=z;for(let i=0;i<k;i++){let a=[];for(let j=0;j<3;j++){a.push(t%5);t=Math.floor(t/5)}R.push(a)}for(let e of [[1,1,1],[2,2,2],[0,0,0]])test(R,e)}
let seed=1234567,rnd=n=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n;
for(let i=0;i<40000;i++){let m=3+rnd(5),k=1+rnd(Math.min(5,m)),R=Array.from({length:k},()=>Array.from({length:m},()=>rnd(5))),extra=Array.from({length:m},()=>rnd(4));test(R,extra)}
// Nonvacuous saturated family: each owner row has a large incidence at its
// own site; two shallow global sites, and owner contacts make all row subsets
// satisfy the two-boundary condition. k=2 uses both shallow sites once each.
test([[5,1,1,1],[1,5,1,1]],[1,1,3,3]);
console.log('Incidence matrices tested '+checked+'; passed necessary local screens '+valid);
console.log('Owner-subset escape checks '+subsets+'; two-root route checks '+fan+'; triple cases '+triples+'; saturated cases '+saturated);
assert(valid>0&&fan>0&&triples>0&&saturated>0,'nonvacuity');
console.log('All controls passed. No matrix is asserted to be a true minimum.');
