// Pass 291 finite order / degree / budget controls. Mock ordinary pieces
// are K4 minus its terminal edge; their internal cycles are NOT claimed safe.
let seed=0x291c0de;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n;}
class Build{
 constructor(){this.p=[];this.edges=[];}
 v(){const x=this.p.length;this.p.push(x);return x;}
 root(x){while(this.p[x]!==x){this.p[x]=this.p[this.p[x]];x=this.p[x];}return x;}
 id(a,b){a=this.root(a);b=this.root(b);if(a===b)throw Error("cyclic identification");this.p[b]=a;}
 edge(a,b){this.edges.push([a,b]);}
 join(a,b,t){if(t===0)this.id(a,b);else{let x=a;for(let i=1;i<t;i++){const q=this.v();this.edge(x,q);x=q;}this.edge(x,b);}}
 piece(){const a=this.v(),b=this.v(),c=this.v(),d=this.v();for(const [x,y] of [[a,c],[a,d],[b,c],[b,d],[c,d]])this.edge(x,y);return [a,b];}
 string(a,b,k,joins){let x=a;for(let i=0;i<k;i++){let [p,q]=this.piece();this.join(x,p,joins[i]);x=q;}this.join(x,b,joins[k]);}
 result(){const roots=new Set(this.p.map((_,i)=>this.root(i))),cnt=new Map([...roots].map(v=>[v,0])),used=new Set();let dup=0,loop=0;for(const [a,b] of this.edges){const u=this.root(a),v=this.root(b);if(u===v){loop++;continue;}const key=Math.min(u,v)+","+Math.max(u,v);if(used.has(key)){dup++;continue;}used.add(key);cnt.set(u,cnt.get(u)+1);cnt.set(v,cnt.get(v)+1);}
 return {n:roots.size,dup,loop,deg:[...cnt.values()]};}
}
function pay(t,k){const a=Array(k).fill(0);for(let i=0;i<t;i++)a[i%k]++;return a;}
function oldShape(n,links,arms){const b=new Build(),A=Array.from({length:n},()=>b.v()),Y=new Map();for(const e of links)b.string(A[e.u],A[e.v],e.k,pay(e.t,e.k+1));for(const e of arms){if(!Y.has(e.y))Y.set(e.y,b.v());b.string(A[e.u],Y.get(e.y),e.k,pay(e.t,e.k+1));}return b.result();}
function dualShape(n,links,arms){const b=new Build(),A=Array.from({length:n},()=>b.v()),B=Array.from({length:n},()=>b.v());for(const e of links){const j=pay(e.t,e.k+2),a=j.slice(0,e.k+1);b.string(A[e.u],A[e.v],e.k,a);b.string(B[e.u],B[e.v],0,[j.at(-1)]);}for(const e of arms)b.string(A[e.u],B[e.u],e.k,pay(e.t,e.k+1));return b.result();}
let sampled=0,valid=0,shared=0,largest=0,duplicate=0,oneSpare=0;
for(let trial=0;trial<1600;trial++){
 const n=1+rnd(7),links=[],arms=[],d=Array(n).fill(0);
 for(let v=1;v<n;v++){let u=rnd(v);d[v]++;d[u]++;links.push({u,v,k:rnd(4),t:0});}
 for(let u=0;u<n;u++)for(let j=0;j<Math.max(0,3-d[u])+rnd(2);j++)arms.push({u,k:rnd(3),t:0,y:rnd(4)});
 if(arms.length<3)throw Error("too few arms");
 let excess=0;for(let e of [...links,...arms]){e.t=rnd(e.k+(links.includes(e)?3:2));if(e.k===0&&e.t===0)e.t=1;}
 if(rnd(2)===0){let e=[...links,...arms][rnd(links.length+arms.length)];e.t=e.k+(links.includes(e)?3:2);excess=1;}
 const K=[...links,...arms].reduce((s,e)=>s+e.k,0),T=[...links,...arms].reduce((s,e)=>s+e.t,0),Y=new Set(arms.map(e=>e.y)).size,m=arms.length;
 const old=oldShape(n,links,arms),dual=dualShape(n,links,arms);sampled++;
 if(old.loop||old.dup)continue;
 if(old.n!==3*K+T+1-m+Y||dual.n!==3*K+T+2-m||dual.n!==old.n+1-Y)throw Error("order identity "+JSON.stringify({old,dual,K,T,Y,m}));
 if(dual.loop)throw Error("dual loop");
 if(dual.dup){duplicate++;continue;}
 if(dual.deg.some(x=>x<2)||dual.deg.filter(x=>x===2).length>excess)throw Error("degree budget");
 valid++;if(Y<m)shared++;if(excess)oneSpare++;largest=Math.max(largest,dual.n);
}
// In the two-piece ring t=4 indeed gives TWO bivalent sites, not one.
function ring(t){let b=new Build(),[a,c]=b.piece(),[e,f]=b.piece(),j=pay(t,2);b.join(c,e,j[0]);b.join(f,a,j[1]);return b.result();}
const r3=ring(3),r4=ring(4);if(r3.deg.filter(x=>x===2).length!==1||r4.deg.filter(x=>x===2).length!==2)throw Error("ring spare threshold");
// A three-arm bare star of length two needs no ordinary rail piece:
 // each folded-pole arm has k=1,t=2; pair distance charge four
 // misses the ordinary ring's one-spare allowance, but the star budget is zero.
const star=[{u:0,k:1,t:2,y:0},{u:0,k:1,t:2,y:1},{u:0,k:1,t:2,y:0}];
const oldStar=oldShape(1,[],star),newStar=dualShape(1,[],star);
if(oldStar.dup||newStar.dup||newStar.deg.some(x=>x<3)||newStar.n!==oldStar.n-1)throw Error("three-arm comparison");
console.log(JSON.stringify({star:{old:oldStar.n,comparison:newStar.n,bivalent:newStar.deg.filter(x=>x===2).length,pairCharge:4},sampled,valid,shared,duplicate,oneSpare,largest,ring3:{n:r3.n,bivalent:r3.deg.filter(x=>x===2).length},ring4:{n:r4.n,bivalent:r4.deg.filter(x=>x===2).length},seed:"0x291c0de"}));
