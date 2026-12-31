// Pass 602 independent matching, interval and physical ring controls.
"use strict";
const ok=(x,s)=>{if(!x)throw Error(s);};
let seed=602123;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function gcd(a,b){while(b){[a,b]=[b,a%b];}return a;}
const edges=n=>Array.from({length:n},()=>new Set());
const edge=(adj,a,b)=>{adj[a].add(b);adj[b].add(a);};
function grow(adj,S){let T=new Set(S);for(let v of S)for(let w of adj[v])T.add(w);return T;}
function exp(adj){let n=adj.length,min=1;for(let mask=1;mask<(1<<n);mask++){let S=new Set();for(let i=0;i<n;i++)if(mask>>>i&1)S.add(i);if(S.size<=n/2)min=Math.min(min,(grow(adj,S).size-S.size)/S.size);}return min;}
function makePath(adj,a,b,len){let p=[a];for(let j=1;j<len;j++){p.push(adj.length);adj.push(new Set());}p.push(b);for(let j=1;j<p.length;j++)edge(adj,p[j-1],p[j]);return p;}
function checkPath(adj,p,cycle=false){ok((cycle?p[0]===p[p.length-1]:p[0]!==p[p.length-1]),"endpoints");ok(new Set(cycle?p.slice(0,-1):p).size===p.length-(cycle?1:0),"simple route");for(let x=1;x<p.length;x++)ok(adj.get===undefined&&adj[p[x-1]].has(p[x]),"physical edge");}
let matched={graphs:0,edgesRestored:0,exactExpansions:0,setDistanceTests:0};
for(let trial=0;trial<1000;trial++){
 let n=3+rand(6),h=rand(Math.floor(n/2)+1),H=edges(n);for(let i=1;i<n;i++)edge(H,i,rand(i));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(rand(5)===0)edge(H,i,j);let q=exp(H),G=edges(n+h);
 for(let i=0;i<n;i++)for(let j of H[i])edge(G,i,j);
 for(let i=n;i<n+h;i++)for(let j=0;j<n;j++)if(rand(3)===0)edge(G,i,j);
 let used=new Set(),pairs=[];for(let i=n;i<n+h;i++){let available=[...G[i]].filter(v=>!used.has(v));if(available.length){let v=available[rand(available.length)];used.add(v);pairs.push([i,v]);}}
 let retained=[...Array.from({length:n},(_,i)=>i),...pairs.map(o=>o[0])],remap=new Map(retained.map((v,i)=>[v,i])),R=edges(retained.length);
 for(let [v,i]of remap)for(let w of G[v])if(remap.has(w))edge(R,i,remap.get(w));
 ok(exp(R)+1e-10>=q/(2+3*q),"restored rate");
 for(let i=n;i<n+h;i++)if(!remap.has(i))for(let w of G[i])ok(used.has(w),"unmatched label only matched neighbors");
 matched.graphs++;matched.edgesRestored+=pairs.length;matched.exactExpansions++;
 for(let j=0;j<20;j++){let k=1+rand(Math.floor(n/2)),p=Array.from({length:n},(_,i)=>i);function take(){return p.splice(rand(p.length),1)[0];}let A=new Set(),B=new Set();for(let i=0;i<k;i++)A.add(take());for(let i=0;i<k;i++)B.add(take());let dist=0;while(![...A].some(x=>B.has(x))){A=grow(H,A);dist++;}ok(dist<=Math.ceil(20*(1+Math.log(n/k))/q),"set distance");matched.setDistanceTests++;}
}
let pairStats={trials:0,paths:0,cycles:0,intervalPoints:0};
for(let t=0;t<1800;t++){
 let D=20+rand(350),eta=(1+rand(5))/10,p=D+rand(D),q=p+rand(2*D-p);
 let w=Math.ceil(eta*D),l=1+rand(p-w),u=l+w;
 let d=1+rand(Math.max(1,Math.floor(eta*D/4))),B=[d];let v=d;while(v<q){v=Math.min(q,v+1+rand(w+1));B.push(v);}
 let s=1+rand(Math.max(1,Math.floor(eta*D/2)));
 let lo=l+d+s,hi=u+q+s;ok(hi>=2*lo,"interval positive margin");
 let vals=new Set();for(let a=l;a<=u;a++)for(let b of B)vals.add(a+b+s);
 for(let r=lo;r<=hi;r++){ok(vals.has(r),"full two-menu interval");pairStats.intervalPoints++;}
 let dy=2**Math.floor(Math.log2(hi));ok(dy>=lo&&dy>D/2&&dy<5*D,"eligible power");
 let b=B.find(b=>dy-s-b>=l&&dy-s-b<=u);ok(b!==undefined,"true options");
 let a=dy-s-b,same=rand(2)===0,G=edges(same?3:4),z=0,zz=same?0:3;
 let p1=makePath(G,z,1,a),p2=makePath(G,1,2,s),p3=makePath(G,2,zz,b);
 let pth=[...p1,...p2.slice(1),...p3.slice(1)];checkPath(G,pth,same);ok(pth.length-1===dy,"real power opening");
 pairStats.trials++;if(same)pairStats.cycles++;else pairStats.paths++;
}
let rings={trials:0,arms:0,physicalVertices:0,dyadics:0};
for(let trial=0;trial<50;trial++){
 let gamma=.5,delta=.6,k=Math.ceil(100/(gamma*delta))+1,D=8+rand(12),menus=[],s=[];
 for(let i=0;i<k;i++)s.push(1+rand(Math.floor(gamma*D)));
 for(let i=0;i<2*k;i++){let p=D+rand(D),d=1+rand(Math.max(1,Math.floor((1-gamma)*p/2))),M=[d];for(let v=d+1;v<p;v++)if(rand(10)<9)M.push(v);M.push(p);if(M.length-1<delta*p||M.slice(1).reduce((a,b)=>gcd(a,b-d),0)!==1)M=Array.from({length:p-d+1},(_,j)=>d+j);ok(M.length-1>=delta*p&&p-2*d>=gamma*p-1e-10,"menu hypotheses");menus.push(M);}
 let s0=s.reduce((a,b)=>a+b,0),lo=s0+menus.reduce((a,m)=>a+m[0],0),hi=s0+menus.reduce((a,m)=>a+m[m.length-1],0),E=Math.ceil(24*D/delta);
 ok(hi-2*lo>=3*E,"ring signed margin");let dy=2**Math.floor(Math.log2(hi-E));ok(dy>=lo+E,"dyadic in interval");
 let dp=[1n];for(let m of menus){let mask=0n;for(let v of m)mask|=dp[dp.length-1]<<BigInt(v);dp.push(mask);}
 let goal=dy-s0;ok(((dp[menus.length]>>BigInt(goal))&1n)===1n,"actual menu sum");
 let choice=[];for(let i=menus.length-1;i>=0;i--){let v=menus[i].find(x=>x<=goal&&((dp[i]>>BigInt(goal-x))&1n));ok(v!==undefined,"trace choice");choice.push(v);goal-=v;}choice.reverse();
 let G=edges(3*k),p=[0];for(let i=0;i<k;i++){let path1=makePath(G,i,k+2*i,choice[2*i]),path2=makePath(G,k+2*i,k+2*i+1,s[i]),path3=makePath(G,k+2*i+1,(i+1)%k,choice[2*i+1]);p.push(...path1.slice(1),...path2.slice(1),...path3.slice(1));}
 checkPath(G,p,true);ok(p.length-1===dy,"actual dyadic ring");rings.trials++;rings.arms+=menus.length;rings.physicalVertices+=G.length;rings.dyadics++;
}
console.log(JSON.stringify({matched,pairStats,rings},null,2));
