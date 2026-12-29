// Pass 497: real exact series/parallel parse and probability controls.
const assert=(b,m)=>{if(!b)throw Error(m)};
let seed=497;function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
let fixtures=0,routes=0,partChecks=0,markChecks=0,depthChecks=0,maxParts=0,maxRoutes=0;
for(let q=0;q<900;q++){
 const d=2+rnd(14),adj=[[],[]],parts=[];
 const node=()=>{adj.push([]);return adj.length-1};
 function edge(a,b){assert(a!==b&&!adj[a].includes(b),"bad real edge");adj[a].push(b);adj[b].push(a)}
 function leaf(a,b){edge(a,b);return {kind:"E",a,b,k:1,verts:new Set([a,b])}}
 function series(ch){return {kind:"S",a:ch[0].a,b:ch[ch.length-1].b,k:ch.reduce((n,z)=>n+z.k,0),ch,verts:new Set(ch.flatMap(z=>[...z.verts]))}}
 function make(a,b,k,depth){
  if(k===1)return leaf(a,b);
  if(k>=3&&depth<6&&(q<50||rnd(3)===0)){
   let id=parts.length;const P={kind:"P",a,b,k,depth,id};parts.push(P);let ch=[];
   for(let j=0;j<2;j++){let x=node(),y=node();ch.push(series([leaf(a,x),make(x,y,k-2,depth+1),leaf(y,b)]))}
   P.ch=ch;P.verts=new Set(ch.flatMap(z=>[...z.verts]));return P;
  }
  let z=1+rnd(k-1),x=node();return series([make(a,x,z,depth),make(x,b,k-z,depth)]);
 }
 const root=make(0,1,d,0);
 function enumR(x){
  if(x.kind==="E")return [{v:[x.a,x.b],vis:[],prob:1}];
  if(x.kind==="P"){let out=[];for(let j=0;j<2;j++)for(let r of enumR(x.ch[j]))out.push({v:r.v,vis:[{id:x.id,branch:j,at:0,k:x.k,dep:x.depth},...r.vis],prob:r.prob/2});return out;}
  let out=[{v:[x.a],vis:[],prob:1}];
  for(let c of x.ch){let more=[];for(let l of out)for(let r of enumR(c)){let at=l.v.length-1;more.push({v:[...l.v,...r.v.slice(1)],vis:[...l.vis,...r.vis.map(z=>({...z,at:z.at+at}))],prob:l.prob*r.prob})}out=more;if(out.length>50000)throw Error("fixture size")}
  return out;
 }
 const rr=enumR(root);let ps=Array(parts.length).fill(0),prob=0,ej=0,L=1+rnd(d),eligible=Array(adj.length).fill(0),biv=adj.map((v,i)=>v.length===2&&i>1?i:-1).filter(i=>i>=0);
 for(let r of rr){
  assert(r.v.length===d+1&&new Set(r.v).size===r.v.length,"physical route");prob+=r.prob;routes++;
  let depths=new Map(), J=0;
  for(let v of r.vis){
   ps[v.id]+=r.prob;J=Math.max(J,v.dep+1);const part=parts[v.id];
   assert(r.v[v.at]===part.a&&r.v[v.at+v.k]===part.b,"true interval");
   if(v.k>L){let z=depths.get(v.dep)||[];z.push([v.at,v.at+v.k]);depths.set(v.dep,z)}
  }
  for(let z of depths.values()){z.sort((a,b)=>a[0]-b[0]);let sum=0;for(let i=0;i<z.length;i++){if(i)assert(z[i-1][1]<=z[i][0],"same depth overlap");sum+=z[i][1]-z[i][0]}assert(sum<=d&&z.length<=d/(L+1),"depth count");depthChecks++}
  ej+=J*r.prob;
  for(let w of biv){
   let ok=r.v.includes(w);
   if(!ok)for(let v of r.vis)if(v.k<=L){let p=parts[v.id];if(w!==p.a&&w!==p.b&&p.ch[1-v.branch].verts.has(w)){ok=true;break}}
   if(ok)eligible[w]+=r.prob;
  }
 }
 assert(Math.abs(prob-1)<1e-12,"measure");
 for(let p of parts){assert(Math.abs(ps[p.id]-2**(-p.depth))<1e-12,"named occurrence visit");partChecks++}
 for(let w of biv){
  let s=parts.filter(p=>p.k>L&&p.a!==w&&p.b!==w&&p.verts.has(w)).length;
  assert(Math.abs(eligible[w]-2**(-s))<1e-12,"long ancestor gate");markChecks++;
 }
 assert(ej<=(parts.length?Math.ceil(Math.log2(parts.length))+2:0)+1e-12,"expected level count");
 fixtures++;maxParts=Math.max(maxParts,parts.length);maxRoutes=Math.max(maxRoutes,rr.length)
}
let algebra=0;
for(let j=0;j<50000;j++){
 let d=33+rnd(2000000),delta=1/(1+rnd(12)),C=1+rnd(50),K=2**Math.floor(Math.log2((d-1)/32)),L=Math.floor(Math.sqrt(K/2));
 assert(K<=(d-1)/32&&K>(d-1)/64,"threshold");
 assert((d-1)/4-2*K+1>=3*d/16,"heavy fraction");
 if(2*L+2*C<=delta*K/4&&C<=delta*K/2){
  assert(delta*K/2-2*C+3>2*L,"good companion contradiction");
  assert(delta*K/2-C-2*L+3>=delta*K/4,"bad companion charge");
  assert(delta*K/4>=delta*d/512,"linear price threshold");
  algebra++;
 }
}
console.log("Exact parse fixtures: "+fixtures+"; routes "+routes+"; largest route count "+maxRoutes+"; max parallel parts "+maxParts);
console.log("Named occurrence probabilities: "+partChecks+"; bivalent long-ancestor gates "+markChecks+"; equal-depth interval ledgers "+depthChecks);
console.log("Large-threshold arithmetic controls: "+algebra);
console.log("All controls passed. Actual finite SP geometry and arithmetic only; not dyadic-free witnesses or inherited theorem replay.");
