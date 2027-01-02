// Pass937: independent finite short geodesic conditions and prefix bounds.
const assert=(b,m)=>{if(!b)throw Error(m)};
const names=["v","p","w","c","b","a1","a2","a3","a4","a5","a6","a7","s","y"],g=names.map(()=>[]),e=(a,b)=>{g[a].push(b);g[b].push(a);};
for(let i=0;i<5;i++)e(i,(i+1)%5);e(0,12);e(4,13);let prev=1;for(let j=5;j<=11;j++){e(prev,j);prev=j;}e(prev,3);
function paths(a,b,allow){let L=new Set();function f(q){if(q.at(-1)===b){L.add(q.length-1);return;}for(const z of g[q.at(-1)])if(allow(z)&&!q.includes(z))f(q.concat(z));}f([a]);return [...L].sort((a,b)=>a-b);}
const R=["p","c","a2","a3","a5","a6"],M={};for(const x of R)M[x]=[paths(names.indexOf(x),12,z=>z<12||z===12),paths(names.indexOf(x),13,z=>z<12||z===13)];
function permitted(a,b,d){const V=new Set();for(let h=0;h<2;h++)for(let k=0;k<2;k++)for(const x of M[a][h])for(const y of M[b][k])for(const r of h===k?[0]:[3,6,12])V.add(x+y+r);return ![...V].some(x=>[4,8,16,32,64,128].includes(d+x));}
let finite=0,unit=0,intersect=0,midpoint=0;
for(const a of R)for(const b of R)for(let d=1;d<=26;d++){
 const pp=["p","c"].includes(a)&&["p","c"].includes(b),mixed=["p","c"].includes(a)!==["p","c"].includes(b);
 if(pp&&(a===b||d<=24)){assert(permitted(a,b,d)===(a===b&&d===13),"p/c extended table");finite++;}
 if(mixed&&d<=19){assert(!permitted(a,b,d),"mixed table");finite++;}
 if(!pp&&!mixed&&d<=14){const yes=["a2,a3","a3,a2","a5,a6","a6,a5"].includes(a+","+b)&&d===8;assert(permitted(a,b,d)===yes,"a table");finite++;}
 if(a===b&&!pp&&d===16){assert(!permitted(a,b,d),"equal a price16");finite++;}
}
for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){const L=paths(names.indexOf(R[i]),names.indexOf(R[j]),z=>z<12),a=L.find(x=>L.includes(x+1));assert(a>=2&&a<=9,"unit menu");unit++;}
const links=[["p","p",13],["c","c",13],["a2","a3",8],["a3","a2",8],["a5","a6",8],["a6","a5",8]];
for(const [a,b,l] of links)for(const [c,d,r] of links){
 // Disjoint endpoint pairs meeting internally: select nearer endpoints. If both midpoint 8-links,
 // some cross pair is forbidden through length8, regardless of loop erasure.
 for(let i=1;i<l;i++)for(let j=1;j<r;j++){
  const E=[[a,i],[b,l-i]],F=[[c,j],[d,r-j]];
  let anyForbidden=E.some(([x,k])=>F.some(([y,z])=>Array.from({length:k+z},(_,i)=>i+1).every(len=>!permitted(x,y,len))));
  assert(anyForbidden,"disjoint index overlap not excluded");intersect++;
 }
 // Adjacent links with an internal overlap: a shortcut of an allowed <=20 price is the only possibility.
 for(let d0=1;d0<=l+r-2;d0++)if(permitted(a,d,d0))assert(d0<=20,"overlap not shortcut");
 midpoint++;
}
const step=26,r0=26,Rmax=128,Amax=25+(r0-1)*step,upper=10*Rmax+2+Rmax-1;
assert(upper>=2*Amax&&r0>=step,"prefix interval");
let K=1n,p=1n;for(let i=0;i<127;i++){K+=6n*p;p*=5n;}
console.log(JSON.stringify({finite,unit,intersect,midpoint,Amax,upper,K_link:K.toString()}));