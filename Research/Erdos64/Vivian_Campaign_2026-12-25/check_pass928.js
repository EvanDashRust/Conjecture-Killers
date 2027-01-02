// Pass928 physical fixtures and exact exterior reserve calculations.
const assert=(x,m)=>{if(!x)throw Error(m)};
let fixtures=0,reject=0,diag=0,off=0,mixed=0,spectra=0,distanceChecks=0;
let seed=290;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
const m=4,s=0,y=1,v=i=>2+4*i,b=i=>3+4*i,p=i=>4+4*i,c=i=>5+4*i,N=2+4*m;
const A=[s,...Array.from({length:m},(_,i)=>p(i))],B=[y,...Array.from({length:m},(_,i)=>c(i))];
function edge(g,x,z){if(!g[x].includes(z)){g[x].push(z);g[z].push(x);}}
function base(n){const g=Array.from({length:N+n},()=>[]);for(let i=0;i<m;i++)for(const [a,z] of [[s,v(i)],[v(i),b(i)],[b(i),y],[v(i),p(i)],[b(i),c(i)]])edge(g,a,z);return g;}
function has(g,k){for(let a=0;a<g.length;a++){function dfs(q){if(q.length===k)return g[q.at(-1)].includes(a);for(const z of g[q.at(-1)])if(z>a&&!q.includes(z)&&dfs(q.concat(z)))return true;return false;}if(dfs([a]))return true;}return false;}
function lengths(g,a,z,allowed){const set=new Set();function dfs(q){if(q.at(-1)===z){set.add(q.length-1);return;}for(const w of g[q.at(-1)])if(allowed(w)&&!q.includes(w))dfs(q.concat(w));}dfs([a]);return set;}
const G=base(m);for(let i=0;i<m;i++){edge(G,N+i,p(i));edge(G,N+i,c(i));}
for(let i=0;i<m;i++){
 const w=N+i;
 for(let j=0;j<m;j++)if(i!==j){
  const d=lengths(G,w,N+j,x=>x<N||x===w||x===N+j);
  for(let z=6;z<=11;z++){assert(d.has(z),"diagonal spectrum");spectra++;}
  for(const x of [p(j),c(j)]){let a=lengths(G,w,x,z=>z<N||z===w);for(let l=5;l<=10;l++){assert(a.has(l),"port spectrum");spectra++;}}
 }
 for(const x of [s,y]){let a=lengths(G,w,x,z=>z<N||z===w);for(const k of [3,4,6,7]){assert(a.has(k),"hub spectrum");spectra++;}}
 for(const x of [p(i),c(i)]){let a=lengths(G,w,x,z=>z<N||z===w);for(const k of [1,4,8]){assert(a.has(k),"own spectrum");spectra++;}}
}
for(let t=0;t<900;t++){
 const n=1+rnd()%5,g=base(n);
 for(let j=0;j<n;j++){
  const w=N+j; if(rnd()%3!==0)edge(g,w,A[rnd()%A.length]);
  if(rnd()%3!==0)edge(g,w,B[rnd()%B.length]);
  if(rnd()%7===0)edge(g,w,A[rnd()%A.length]);
 }
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rnd()%5===0)edge(g,N+a,N+b);
 if(has(g,4)||has(g,8)||has(g,16)){reject++;continue;}fixtures++;
 let E=[],D=[],hp=0,hh=0;
 for(let j=0;j<n;j++){const w=N+j,aa=g[w].filter(x=>A.includes(x)),bb=g[w].filter(x=>B.includes(x));assert(aa.length<=1&&bb.length<=1,"label cap");
  if(aa.length&&bb.length){mixed++;let x=aa[0],z=bb[0];
   if(x===s&&z===y)hh++;else if(x===s||z===y)hp++;else {
    const i=(x-4)/4,k=(z-5)/4;assert(Number.isInteger(i)&&Number.isInteger(k),"index");
    E.push([i,k,w]);if(i===k){D.push([i,w]);diag++;}else off++;
   }
  }
 }
 assert(new Set(E.map(x=>x[0])).size===E.length&&new Set(E.map(x=>x[1])).size===E.length,"partial matching");
 assert(E.filter(x=>x[0]!==x[1]).length<=3&&hp<=1&&hh<=1&&(!E.length||!hh),"exception count");
 for(const [i,w] of D){
  for(const u of g[w].filter(x=>x>=N)){
   const C=g[u].filter(x=>A.includes(x)||B.includes(x));assert(C.every(x=>x===p(i)||x===c(i))&&C.length<=1,"ordinary-neighbor label");
   for(const z of g[u].filter(x=>x>=N&&x!==w&&!g[w].includes(x)))assert(g[z].filter(x=>A.slice(1).includes(x)||B.slice(1).includes(x)).length===0,"distance-two label");
  }
  for(const [j,z] of D)if(j!==i){const d=lengths(g,w,z,x=>x>=N);for(const a of d){assert(![1,2,5,6,7,8,9,10].includes(a),"diagonal holes");distanceChecks++;}}
 }
}

// Targeted physical path fixtures between two diagonal feet. All powers through the actual order.
let diagPathValid=0,diagPathReject=0;
for(let d=1;d<=64;d++){
 const g=base(d+1),w=N,z=N+d;edge(g,w,p(0));edge(g,w,c(0));edge(g,z,p(1));edge(g,z,c(1));
 for(let a=w;a<z;a++)edge(g,a,a+1);
 let forbidden=false;for(let k=4;k<=g.length;k*=2)if(has(g,k)){forbidden=true;break;}
 let expected=false;for(let k=4;k<=g.length;k*=2)if(d+6<=k&&k<=d+11)expected=true;
 if(expected)assert(forbidden,"missed actual interval closure");
 if(forbidden)diagPathReject++;else{diagPathValid++;assert(!expected,"valid diagonal hole");distanceChecks++;}
}
console.log(JSON.stringify({fixtures,reject,diag,off,mixed,spectra,distanceChecks,diagPathValid,diagPathReject}));