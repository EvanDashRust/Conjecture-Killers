// Pass 823 exact minimal crossing exchange and strict skew checks, synthetic graphs.
let seed=823;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,s){if(!x)throw Error(s)}
function paths(adj,s,t,allow=()=>true){let out=[],P=[s],seen=new Set(P);function dfs(x){if(x===t){out.push(P.slice());return}for(let y of adj[x])if(!seen.has(y)&&allow(y)){seen.add(y);P.push(y);dfs(y);P.pop();seen.delete(y)}}dfs(s);return out}
function exchange(P,Q){let a=0;while(a+1<Math.min(P.length,Q.length)&&P[a+1]===Q[a+1])a++;
 let z=0;while(z+1<Math.min(P.length,Q.length)-a-1&&P.at(-z-2)===Q.at(-z-2))z++;
 let U=P.slice(a,P.length-z),V=Q.slice(a,Q.length-z);
 if(U.length<2||V.length<2||U[0]!==V[0]||U.at(-1)!==V.at(-1))return null;
 if(U.slice(1,-1).some(x=>V.slice(1,-1).includes(x)))return null;
 return {U,V,c:a+z,pre:P.slice(0,a),suf:P.slice(P.length-z)};
}
let T={hosts:0,pairs:0,gaps:0,minExchanges:0,exactOriginalPairs:0,connectors:0,shortConnectors:0,strictSkews:0,wideConnectors:0,selfEars:0};
function check(adj,s,t){
 let ps=paths(adj,s,t),ls=[...new Set(ps.map(P=>P.length-1))].sort((a,b)=>a-b);T.pairs++;
 for(let z=1;z<ls.length;z++){
  let a=ls[z-1],b=ls[z];if(b<=a+1)continue;T.gaps++;
  let best=null;
  for(let P of ps)if(P.length-1<=a)for(let Q of ps)if(Q.length-1>=b){let E=exchange(P,Q);if(!E)continue;let g=Q.length-P.length,m=E.U.length+E.V.length-2;if(!best||g<best.g||g===best.g&&m<best.m)best={...E,g,m,P,Q};}
  ok(best,"crossing exchange exists");T.minExchanges++;if(best.P.length-1===a&&best.Q.length-1===b)T.exactOriginalPairs++;
  let {U,V,g}=best,l=U.length-1,L=V.length-1,used=new Set([...best.P,...best.Q]);
  for(let p=1;p<l;p++)for(let q=1;q<L;q++){
   let x=U[p],y=V[q];for(let R of paths(adj,x,y,z=>z===y||!used.has(z))){
    let r=R.length-1,d=q-p;T.connectors++;
    ok(l+d+r<l||l+d+r>L,"cross route one enters closed band");
    ok(L-d+r<l||L-d+r>L,"cross route two enters closed band");
    if(2*r<=g){ok(d< -r||d>g+r,"strict short skew");T.shortConnectors++;T.strictSkews++}
    else{ok(d< -r||d>g+r||d>g-r&&d<r,"wide connector allowed ranges");T.wideConnectors++}
   }
  }
  for(let [P,N,isUpper] of [[U,l,false],[V,L,true]])for(let i=0;i<N;i++)for(let j=i+1;j<=N;j++){
   if(i===0&&j===N)continue;let x=P[i],y=P[j];
   for(let R of paths(adj,x,y,z=>z===y||!used.has(z))){
    let change=R.length-1-(j-i);if(isUpper)ok(change>=0||change< -g,"upper shortened within gap");else ok(change<=0||change>g,"lower lengthened within gap");T.selfEars++;
   }
  }
 }
}
for(let trial=0;trial<200;trial++){
 let n=4+rng(5),adj=Array.from({length:n},()=>[]);function e(a,b){if(a!==b&&!adj[a].includes(b)){adj[a].push(b);adj[b].push(a)}}
 for(let i=0;i<n;i++)e(i,(i+1)%n);for(let i=0;i<rng(n+1);i++)e(rng(n),rng(n));
 for(let j=0;j<4;j++){let s=rng(n),t=rng(n-1);if(t>=s)t++;check(adj,s,t)}T.hosts++;
}
for(let t=0;t<50;t++){
 let adj=[[],[]];function e(a,b){adj[a].push(b);adj[b].push(a)}
 for(let j=0;j<3;j++){let L=2+rng(9),p=0;for(let i=1;i<L;i++){let v=adj.length;adj.push([]);e(p,v);p=v}e(p,1)}
 check(adj,0,1);T.hosts++;
}

// Deliberate skew and long-cross fixtures: gap between the two base routes, crossed options outside it.
for(let trial=0;trial<120;trial++){
 let l=7+rng(6),g=5+rng(10),L=l+g,adj=[[],[]];function e(a,b){adj[a].push(b);adj[b].push(a)}function branch(len){let P=[0];for(let i=1;i<len;i++){let v=adj.length;adj.push([]);P.push(v)}P.push(1);for(let j=0;j<len;j++)e(P[j],P[j+1]);return P}
 let U=branch(l),V=branch(L),p,q,r;if(trial%3===0){r=1+rng(2);p=l-2;q=1;}else if(trial%3===1){r=1+rng(2);p=1;q=L-2;}else{r=g+2;p=2;q=2+Math.floor(g/2);}
 let x=U[p];for(let j=1;j<r;j++){let v=adj.length;adj.push([]);e(x,v);x=v}e(x,V[q]);check(adj,0,1);T.hosts++;
}
console.log(JSON.stringify(T));