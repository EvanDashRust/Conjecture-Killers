// Pass 635: repeated-tip monotone charge and true ordinary paths.
// Synthetic weighted rails; no verification of the asymptotic residual theorem.
let seed=635779;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ck(c,s){if(!c)throw Error(s)}
let increasing=0,decreasing=0,geometry=0,windows=0,groupsChecked=0,billChecks=0,descentChecks=0;
for(let trial=0;trial<5000;trial++){
 let nx=3+rnd(8),ny=2+rnd(5),n=Math.min(nx,2+rnd(nx-1)),rev=!!(trial%2);
 let pick=[];while(pick.length<n){let z=rnd(nx);if(!pick.includes(z))pick.push(z)}pick.sort((a,b)=>a-b);
 let yy=Array.from({length:n},()=>rnd(ny)).sort((a,b)=>rev?b-a:a-b),seen=new Set(),plus=new Set(),minus=new Set(),rungs=[];
 for(let i=0;i<n;i++){
   let x=pick[i],y=yy[i],p=1+rnd(15);
   if(plus.has(y+','+(x+p))||minus.has(y+','+(x-p)))continue;
   plus.add(y+','+(x+p));minus.add(y+','+(x-p));rungs.push({x,y,p});
 }
 let m=rungs.length,adj=Array.from({length:nx+ny},()=>[]);if(m<2)continue;
 function edge(a,b,p,r){adj[a].push([b,p,r]);adj[b].push([a,p,r])}
 for(let i=1;i<nx;i++)edge(i-1,i,1,0);for(let j=1;j<ny;j++)edge(nx+j-1,nx+j,1,0);
 for(let r of rungs)edge(r.x,nx+r.y,r.p,r.p);
 let K=new Set,Z=0;
 function dfs(u,vis,c,b,to,callback){if(u===to){callback(c,b);return}for(let [v,p,q] of adj[u])if(!vis.has(v)){vis.add(v);dfs(v,vis,c+p,b+q,to,callback);vis.delete(v)}}
 dfs(0,new Set([0]),0,0,nx,(c,b)=>K.add(c));dfs(0,new Set([0]),0,0,nx-1,(c,b)=>Z=Math.max(Z,b));
 let groups=[];for(let r of rungs){if(!groups.length||groups.at(-1)[0].y!==r.y)groups.push([]);groups.at(-1).push(r)}
 let g=groups.length;groupsChecked+=g;
 if(!rev){
  let last=new Map,U=new Set;
  for(let r of rungs){let l=r.x+r.y+r.p;ck(K.has(l),'actual one rung');last.set(l,r.x);U.add(l)}
  let B=nx+Z;
  if(g>1){let sumP=groups.reduce((s,G)=>s+Math.max(...G.map(r=>r.p)),0);ck(sumP<=2*Z,'distinct-Y monotone bill');billChecks++}
  else ck(K.size>=m,'tie menu');
  let I=groups.map(G=>({a:G[0].x,b:G.at(-1).x+Math.max(...G.map(r=>r.p)),G}));
  for(let w of I)for(let r of w.G){let x=last.get(r.x+r.y+r.p);ck(x>=w.a&&x<=w.b,'latest origin interval');windows++}
  ck(K.size>=m*m/(24*B),'monotone window bound');increasing++;
 }else{
   ck(m<=K.size+2*g,'reverse grouped ordinary menu');
   decreasing++;
 }
 geometry++;
}
for(let s=10;s<=100;s++){
 let epsilon=10**(-s);if(epsilon>1e-100)continue;
 let ep2=1e13*epsilon**1.5;ck(ep2<=epsilon**1.25,'descent');ck(1e8*epsilon**.125<=1,'bill ratio');descentChecks++
}
console.log(JSON.stringify({increasing,decreasing,geometry,windows,groupsChecked,billChecks,descentChecks},null,2))