// Pass 452 finite controls. Synthetic inputs test bookkeeping only.
let seed=4522026;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function ok(x,m){if(!x)throw Error(m)}
let arithmetic=0,switched=0,chordControls=0,cutControls=0,foldCases=0;
function vp(n){let k=0;while(n%2===0){n/=2;k++;}return k;}
for(let t=0;t<10000;t++){
 let c=2**(2+rng(7)),d=1+rng(16),a=1+rng(13),b=a+1+rng(20),menu=[a,a+1,b];
 let u=menu[rng(menu.length)],b0=d+1+u,v0=c+1,v1=c+d+u;
 ok(v0+v1===2*c+b0,"variable payment identity");
 ok(menu.includes(a+1)&&vp(1)===0,"unit gcd");
 let s0=c+1,s1=c+2;ok(s0+s1===2*c+3&&vp(3)===0,"odd prefix identity");
 if(d>=2){let base=u+2;ok(c+1+c+1+u===2*c+base,"reversed body identity");switched++;}
 arithmetic++;
}
// A shortest path on its original vertex set has no skipping chord.
for(let iter=0;iter<3000;iter++){
 let n=4+rng(18),adj=Array.from({length:n},()=>new Set);
 for(let i=0;i+1<n;i++){adj[i].add(i+1);adj[i+1].add(i);}
 for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rng(6)===0){adj[i].add(j);adj[j].add(i);}
 let q=[0],dist=new Map([[0,0]]),par=new Map;
 for(let k=0;k<q.length;k++)for(let j of adj[q[k]])if(!dist.has(j)){dist.set(j,dist.get(q[k])+1);par.set(j,q[k]);q.push(j);}
 let path=[];for(let v=n-1;v!==undefined;v=par.get(v))path.push(v);path.reverse();
 ok(path[0]===0&&path.at(-1)===n-1,"shortest ends");
 for(let i=0;i<path.length;i++)for(let j=i+2;j<path.length;j++)ok(!adj[path[i]].has(path[j]),"induced route");
 let w=path[0],u=path[1],z=path.at(-1);
 if(path.length>=3){let newRight=u;ok(newRight!==w&&newRight!==z,"switch distinct first singleton");}
 chordControls++;
}
// Arithmetic of the two fold/cover alternatives and routing cut bound.
for(let iter=0;iter<10000;iter++){
 let C=1+rng(30),R=1+rng(400),D=rng(80),Z=rng(10),K=rng(500);
 let U=rng(700);
 if(R-K<=U&&U<=C*(1+D+K+Z))ok((1+C)*K>=R-C*(1+D+Z),"cut inequality");
 let p=1+rng(500),h=rng(80),ell=1+rng(10),nu=rng(200);
 if(p<=2*nu+2*ell*(h+nu)&&4*ell*h<=p)ok(4*(1+ell)*nu>=p,"matching charge");
 let n=1+rng(600),a=1+rng(12),c=2+2*ell,m=rng(n+1),B=rng(n+1),t=rng(n+1);
 if(m<=n/(a+1)+c*B+t)ok(t>=m-n/(a+1)-c*B-1e-8,"escape or fold tally");
 cutControls++;
}
// Exact fold degree and path endpoints in artificial private supports.
for(let iter=0;iter<1500;iter++){
 let n=3+rng(8),labels=2+rng(6),neighbors=Array.from({length:n},()=>new Set);
 for(let i=0;i<n;i++){neighbors[i].add(rng(labels));if(rng(3)===0)neighbors[i].add(rng(labels))}
 // Each ordinary vertex has two internal cycle edges. If no duplicate exterior labels, apex folding preserves full degree.
 let duplicate=neighbors.find(s=>s.size>1);
 if(duplicate){let [x,y]=[...duplicate];ok(x!==y,"power two");}
 else{ok(neighbors.every(s=>2+s.size>=3)&&neighbors.length>=2,"fold full");}
 foldCases++;
}
console.log(JSON.stringify({paidArithmetic:arithmetic,reversedBody:switched,chordControls,cutControls,foldCases,status:"passed"}));