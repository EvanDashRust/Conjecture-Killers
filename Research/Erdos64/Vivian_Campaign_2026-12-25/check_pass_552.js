// Pass 552: proper contact-pair activation and actual fold lifting controls.
let seed=552;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let tally={weightedCases:0,weightedPairs:0,nonbaseMaximum:0,badHalf:0,bareOriginalDyadic:0,bareCases:0,duplicates:0,foldedCycles:0,liftedLinks:0,successLowZ:0,successOneDefect:0};
function make(){const m=1+rnd(5),h=1+rnd(4),n=m+h+1,a=Array.from({length:n},()=>[]),edges=[];
 function add(i,j,w){if(a[i].some(e=>e.to===j))return;a[i].push({to:j,w});a[j].push({to:i,w});edges.push([i,j,w])}
 for(let i=1;i<m;i++)add(i,rnd(i),1+rnd(30));
 for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)if(rnd(3)===0)add(i,j,1+rnd(30));
 for(let y=m;y<n;y++){add(rnd(m),y,1+rnd(30));for(let i=0;i<m;i++)if(rnd(3)===0)add(i,y,1+rnd(30));}
 return {a,edges,m,h,n,base:m};}
function pairMax(g,s,t){let best=0;function dfs(v,seen,d){if(v===t){best=Math.max(best,d);return;}for(let {to,w} of g.a[v])if(!(seen>>to&1)&&(to<g.m||to===t))dfs(to,seen|1<<to,d+w);}
 dfs(s,1<<s,0);return best;}
function cycle(a){let n=a.length;for(let s=0;s<n;s++){let path=[s];function dfs(v,mask){for(let u of a[v])if(u===s&&path.length>=4&&(path.length&(path.length-1))===0)return path.slice();else if(u>s&&!(mask>>u&1)){path.push(u);let r=dfs(u,mask|1<<u);if(r)return r;path.pop()}return null}let x=dfs(s,1<<s);if(x)return x}return null;}
for(let k=0;k<12000;k++){
 let g=make(),Q=0,P=0,arg=null;for(let s=g.m;s<g.n;s++)for(let t=s+1;t<g.n;t++){let p=pairMax(g,s,t);tally.weightedPairs++;if(p>Q){Q=p;arg=[s,t]}if(s===g.base)P=Math.max(P,p)}
 if(Q>2*P)throw Error(JSON.stringify({g,Q,P,arg}));if(arg&&arg[0]!==g.base)tally.nonbaseMaximum++;tally.weightedCases++;
 // Actual simple physical graph with every interior degree >=3, label fold only.
 let a=g.a.map(v=>v.map(e=>e.to));if(a.slice(0,g.m).some(v=>v.length<3))continue;
 if(cycle(a)){tally.bareOriginalDyadic++;continue;}tally.bareCases++;
 let z=g.m+1,b=Array.from({length:g.m+2},()=>[]),lift=new Map,dup=null;for(let [u,v] of g.edges){let i=u>g.m?z:u,j=v>g.m?z:v;
  if(b[i].includes(j)){let old=lift.get(i===z?j:i),lab=u>g.m?u:v,inner=i===z?j:i;if(old===lab)throw Error("same label duplicate");if(!a[old].includes(inner)||!a[lab].includes(inner))throw Error("invalid length2");dup=[old,inner,lab];}
  else {b[i].push(j);b[j].push(i);if(i===z||j===z)lift.set(i===z?j:i,u>g.m?u:v)}
 }if(dup){tally.duplicates++;continue}
 let c=cycle(b);if(c){tally.foldedCycles++;let j=c.indexOf(z);if(j<0)throw Error("old cycle");let p=c.slice(j+1).concat(c.slice(0,j)),u=lift.get(p[0]),v=lift.get(p.at(-1));if(u===v)throw Error("old cycle through same label");let P0=[u,...p,v];if(new Set(P0).size!==P0.length||P0.some((w,i)=>i&&!a[P0[i-1]].includes(w)))throw Error("invalid lifted path");let l=P0.length-1;if(l<4||(l&(l-1)))throw Error("not power");tally.liftedLinks++;
 }else if(b[z].length>=3){let d=b.map(v=>v.length);if(d[g.base]===1){let w=b[g.base][0];d[w]--;d[g.base]=99;}if(d.some(v=>v<2)||d.filter(v=>v===2).length>1)throw Error("not one-defect");tally.successOneDefect++;
 }else tally.successLowZ++;
}
console.log(JSON.stringify(tally,null,2));
