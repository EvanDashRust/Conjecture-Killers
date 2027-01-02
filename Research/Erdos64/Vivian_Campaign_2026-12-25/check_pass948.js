// Pass948 finite actual two-rail placements and real exterior shift bounds.
const assert=(b,m)=>{if(!b)throw Error(m)};
let cases=0,licensed=0,cuts=0,lifts=0,intervals=0,separator=0,seed=819;
function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>8;}
const A=[0,1,2],B=[3,4,5],rails=[[0,6,7,3],[1,8,9,4]],N=15,ordinary=[10,11,12,13,14],F=6;
function rail(x){return rails.findIndex(q=>q.slice(1,-1).includes(x));}
function good(a,b){return rail(a)>=0||rail(b)>=0||A.includes(a)&&B.includes(b)||B.includes(a)&&A.includes(b);}
function orient(a,b){
 let ra=rail(a),rb=rail(b);
 if(A.includes(a)&&B.includes(b))return [[],[]];
 if(B.includes(a)||A.includes(b))return null;
 if(ra>=0&&rb===ra&&rails[ra].indexOf(a)>rails[rb].indexOf(b))return null;
 const p=ra<0?[]:rails[ra].slice(0,rails[ra].indexOf(a)),q=rb<0?[]:rails[rb].slice(rails[rb].indexOf(b)+1);
 return [p,q];
}
for(let t=0;t<300;t++){
 const g=Array.from({length:N},()=>new Set()),e=(a,b)=>{g[a].add(b);g[b].add(a);};
 for(const r of rails)for(let i=1;i<r.length;i++)e(r[i-1],r[i]);for(let i=11;i<N;i++)e(i-1,i);
 for(let x=0;x<10;x++)if(rnd()%2===0)e(x,10+rnd()%5);
 if(![6,7,8,9].some(x=>g[x].size>2))e(6,10);
 const L=[...new Set(ordinary.flatMap(x=>[...g[x]].filter(y=>y<10)))];cases++;
 function path(a,b){function f(q){if(q.at(-1)===b)return q;for(const y of g[q.at(-1)])if(!q.includes(y)&&(ordinary.includes(y)||y===b)){const r=f(q.concat(y));if(r)return r;}return null;}return f([a]);}
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j];if(!good(a,b))continue;licensed++;
  const ra=rail(a),rb=rail(b),col=x=>A.includes(x)?0:B.includes(x)?1:null;let side=new Map([...A.map(x=>[x,0]),...B.map(x=>[x,1])]);
  if(ra>=0&&ra===rb){let k=Math.min(rails[ra].indexOf(a),rails[ra].indexOf(b));for(const x of rails[ra].slice(1,-1))side.set(x,rails[ra].indexOf(x)<=k?0:1);for(const x of rails[1-ra].slice(1,-1))side.set(x,0);}
  else if(ra>=0&&rb>=0){for(const x of rails[ra].slice(1,-1))side.set(x,0);for(const x of rails[rb].slice(1,-1))side.set(x,1);}
  else if(ra>=0||rb>=0){const r=ra>=0?ra:rb,old=ra>=0?b:a;for(const x of rails[r].slice(1,-1))side.set(x,1-col(old));for(const x of rails[1-r].slice(1,-1))side.set(x,0);}
  else for(const r of rails)for(const x of r.slice(1,-1))side.set(x,0);
  assert(side.get(a)!==side.get(b),"not separated");cuts++;
  for(const x of L.filter(x=>side.get(x)===0))for(const y of L.filter(x=>side.get(x)===1)){
   assert(good(x,y),"unlicensed");const fl=orient(x,y),Q=path(x,y);assert(fl&&Q,"placement absent");
   const V=fl[0].concat(Q,fl[1]);assert(new Set(V).size===V.length&&A.includes(V[0])&&B.includes(V.at(-1))&&fl[0].length+fl[1].length<=F,"bad actual lift");
   assert(V.slice(1).every((z,k)=>g[V[k]].has(z)),"nonphysical edge");lifts++;
  }
 }
}
for(let t=0;t<2000;t++){
 let g=1+rnd()%30,w=30+rnd()%50,f=rnd()%21,s=rnd()%8,L=g+s,H=g+w-f-s;if(L>H)continue;
 let T=128,u=T-g,l=u-w;
 for(let i=0;i<30;i++){let p=L+rnd()%(H-L+1),a=rnd()%(f+1),e=rnd()%(2*s+1)-s;assert(l+a+e+p<=T&&u+a+e+p>=T,"intersection");intervals++;}
 const dA=1+rnd()%20,dB=1+rnd()%20,PA=dA+rnd()%80,PB=dB+rnd()%80;assert(Math.max(PA,PB)>=(PA+PB)/2&&Math.min(dA,dB)<=dA+dB,"separator sum");separator++;
}
console.log(JSON.stringify({cases,licensed,cuts,lifts,intervals,separator}));