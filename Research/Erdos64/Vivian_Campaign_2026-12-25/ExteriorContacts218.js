// Pass 218: exhaustive finite controls. No external modules.
function run() {
 const out={connectivity:[],residues:[]};
 for(let n=4;n<=6;n++){
  const all=(1<<n)-1, pairs=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)pairs.push([u,v]);
  let graphs=0,bad=0,maxBad=0,checks=0;
  function reach(adj,S){let x=S&-S,front=x;while(front){let nb=0;for(let i=0;i<n;i++)if(front>>i&1)nb|=adj[i];front=nb&S&~x;x|=front;}return x;}
  for(let mask=0;mask<(1<<pairs.length);mask++){
   const adj=Array(n).fill(0),es=[];
   for(let k=0;k<pairs.length;k++)if(mask>>k&1){let [u,v]=pairs[k];adj[u]|=1<<v;adj[v]|=1<<u;es.push([u,v]);}
   if(adj.some(a=>a.toString(2).replace(/0/g,"").length<3))continue;
   let ok=true;
   for(let u=0;u<n&&ok;u++)for(let v=u+1;v<n;v++){let S=all&~(1<<u)&~(1<<v);if(reach(adj,S)!==S){ok=false;break;}}
   if(!ok)continue;graphs++;
   const nbad=Array(es.length).fill(0);
   for(let e=0;e<es.length;e++)for(let f=e+1;f<es.length;f++){
    const b=adj.slice();for(const k of [e,f]){const [u,v]=es[k];b[u]&=~(1<<v);b[v]&=~(1<<u);}
    if(reach(b,all)!==all)throw Error("2 edge cut");
    let fails=false;
    for(let v=0;v<n;v++){
     checks++;
     const rem=all&~(1<<v),S0=reach(b,rem);
     if(S0===rem)continue;
     fails=true;let left=rem,parts=[];while(left){let part=reach(b,left);parts.push(part);left&=~part;} const pop=x=>x.toString(2).replace(/0/g,"").length; const S=parts.reduce((a,b)=>pop(a)<=pop(b)?a:b);if(pop(S)>n/2)throw Error("shore size");
     const cross=([u,w])=>((S>>u&1)!==(S>>w&1))&&u!==v&&w!==v;
     if(!cross(es[e])||!cross(es[f]))throw Error("missing crossing");
     let boundary=0;for(let u=0;u<n;u++)if(S>>u&1)boundary|=adj[u];boundary&=~S;
     if(boundary.toString(2).replace(/0/g,"").length>3)throw Error("boundary");
     // S is connected in the graph before removal.
     if(reach(adj,S)!==S)throw Error("connected shore");
    }
    if(fails){bad++;nbad[e]++;nbad[f]++;}
   }
   maxBad=Math.max(maxBad,...nbad);
  }
  out.connectivity.push({n,graphs,checks,bad,maxBad});
 }
 for(const q of [3,5,11,13,19,29,37,53,59,61])for(const H of [q,2*q]){
  let pow=1%H,P=new Set();for(let k=0;k<=2*q+10;k++){if(k>=q)P.add(pow);pow=2*pow%H;}
  if(P.size!==q-1)throw Error("nonprimitive base");
  let checked=0,neutral=0;
  for(let w=q;w<=6*q;w+=q)for(let i=1;i<w;i++)for(let a=1;a<=2*q;a++){
   const hit=x=>P.has((2*x)%H);
   const c=hit(a),l=hit(i+a),r=hit(w-i+a);
   const bad=c||(l&&r);
   if(bad!==(a%q!==0||i%q!==0))throw Error("bad classification");
   if(!bad)neutral++;checked++;
  }
  out.residues.push({q,H,checked,neutral});
 }
 return out;
}
if(typeof module!=="undefined"&&module.exports){console.log(JSON.stringify(run(),null,2));}
