// Pass 575 typed-relation, thread, modular and Ramsey checks, abstract only.
const sat=(n,E)=>{for(let a=0;a<(1<<n);a++)if(E.every(([u,v,c])=>!(((a>>u)&1)===c&&((a>>v)&1)===c)))return true;return false;};
function pathMask(seq){let M=[[true,false],[false,true]];for(let c of seq){let B=Array.from({length:2},()=>[false,false]);for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let z=0;z<2;z++)if(M[a][z]&&!(z===c&&b===c))B[a][b]=true;M=B;}let r=0;for(let a=0;a<2;a++)for(let b=0;b<2;b++)if(M[a][b])r|=1<<(2*a+b);return r;}
let words=0;for(let n=1;n<=12;n++)for(let a=0;a<(1<<n);a++){let seq=Array.from({length:n},(_,i)=>a>>i&1),alt=seq.every((c,i)=>!i||c!==seq[i-1]),pred=alt?(15^(1<<(2*seq[0]+seq[n-1]))):15;if(pathMask(seq)!==pred)throw Error("path projection");words++;}
function components(n,E){let A=Array.from({length:n},()=>[]);E.forEach(([u,v],i)=>{A[u].push([v,i]);A[v].push([u,i]);});let seen=new Set(),out=[];for(let i=0;i<n;i++)if(!seen.has(i)){let Q=[i],id=new Set();seen.add(i);for(let v of Q)for(let [w,e]of A[v]){id.add(e);if(!seen.has(w)){seen.add(w);Q.push(w);}}out.push({V:Q,E:[...id].map(i=>E[i])});}return out;}
function bipartite(n,E){let A=Array.from({length:n},()=>[]);for(let [u,v]of E){A[u].push(v);A[v].push(u);}let color=Array(n).fill(-1);for(let a=0;a<n;a++)if(color[a]<0){color[a]=0;let Q=[a];for(let u of Q)for(let v of A[u])if(color[v]<0){color[v]=1-color[u];Q.push(v);}else if(color[v]===color[u])return false;}return true;}
function implied(n,E){let A=Array.from({length:2*n},()=>[]);for(let [u,v,c]of E){A[2*u+c].push([2*v+1-c,c]);A[2*v+c].push([2*u+1-c,c]);}function route(s,t){let pred=Array(2*n).fill(-1),Q=[s];pred[s]=s;for(let u of Q)for(let [v,c]of A[u])if(pred[v]<0){pred[v]=u;Q.push(v);}if(pred[t]<0)return null;let out=[];for(let x=t;x!==s;x=pred[x])out.push(pred[x]&1);return out.reverse();}
 for(let i=0;i<n;i++){let a=route(2*i,2*i+1),b=route(2*i+1,2*i);if(a&&b){if(a.length%2!==1||b.length%2!==1||a[0]!==0||a.at(-1)!==0||b[0]!==1||b.at(-1)!==1||!a.every((c,j)=>!j||c!==a[j-1])||!b.every((c,j)=>!j||c!==b[j-1]))throw Error("walk type");return false;}}return true;}
function trim(n,E,V){let F=[...E],W=new Set(V),change=true;while(change){change=false;let d=Array(n).fill(0);for(let [u,v]of F){d[u]++;d[v]++;}for(let u of W)if(d[u]<=1){W.delete(u);F=F.filter(e=>e[0]!==u&&e[1]!==u);change=true;break;}}return {V:[...W],E:F};}
function classify(n,E,V){let t=trim(n,E,V),A=Array.from({length:n},()=>[]);t.E.forEach(([u,v,c],i)=>{A[u].push([v,i,c]);A[v].push([u,i,c]);});let B=t.V.filter(v=>A[v].length>2),visited=new Set(),threads=[];
 for(let b of B)for(let [w,e,c]of A[b])if(!visited.has(e)){let seq=[c],v=w,prev=e;visited.add(e);while(A[v].length===2){let z=A[v].find(z=>z[1]!==prev);if(!z)throw Error("bad degree2 loop");[v,prev,c]=z;visited.add(prev);seq.push(c);}threads.push({a:b,b:v,M:pathMask(seq)});}
 if(visited.size!==t.E.length)throw Error("uncovered core");
 let type=B.length===1?"figure8":threads.every(z=>z.a!==z.b)?"theta":"barbell";let good=false;for(let mask=0;mask<(1<<B.length);mask++){if(threads.every(z=>z.M>>(2*(mask>>B.indexOf(z.a)&1)+(mask>>B.indexOf(z.b)&1))&1))good=true;}return {type,good};}
let total=0,unsat=0,rank2=0,rank2Unsat=0,kinds={theta:0,figure8:0,barbell:0},badKinds={theta:0,figure8:0,barbell:0};
for(let n=1;n<=3;n++){let poss=[];for(let u=0;u<n;u++)for(let v=u;v<n;v++)for(let c of [0,1])poss.push([u,v,c]);
 for(let mask=0;mask<(1<<poss.length);mask++){let E=poss.filter((_,i)=>mask>>i&1),v=sat(n,E);total++;if(v!==implied(n,E))throw Error("scc mismatch");if(!v)unsat++;
 for(let C of components(n,E)){let r=C.E.length-C.V.length+1,good=sat(n,C.E);if(!good&&(r<2||bipartite(n,C.E)))throw Error("rank or bipartite obstruction");
 if(r===2){let x=classify(n,C.E,C.V);rank2++;kinds[x.type]++;if(x.good!==good)throw Error("projection mismatch");if(!good){rank2Unsat++;badKinds[x.type]++;if(x.type==="theta")throw Error("theta unsat");}}
 }}
}
const masks=[15,14,13,11,7];let theta=0;for(let a of masks)for(let b of masks)for(let c of masks){theta++;if(!(a&b&c))throw Error("theta unsat");}
let seed=575;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
let matrices=0,valid=0,triples=0,denseChecks=0,maxInd=0;
for(let trial=0;trial<1000;trial++){let n=5+rnd(6),E=Array.from({length:n},()=>Array(n).fill(0)),B=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let x=rnd(4);E[i][j]=E[j][i]=x;if(x===3)B++;}
 let good=true;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){triples++;if(!(E[i][j]&1||E[i][k]&1||E[j][k]&1)||!(E[i][j]&2||E[i][k]&2||E[j][k]&2))good=false;}
 if(good){valid++;let a=0;for(let m=1;m<(1<<n);m++){let V=[];for(let i=0;i<n;i++)if(m>>i&1)V.push(i);if(V.every((i,t)=>V.slice(t+1).every(j=>E[i][j]!==3)))a=Math.max(a,V.length);}if(a>=6)throw Error("Ramsey");maxInd=Math.max(maxInd,a);if(2*B<n*n/5-n-1e-9)throw Error("density");denseChecks++;}
 matrices++;}
function residues(g){let x=1%g,at=new Map(),q=[];while(!at.has(x)){at.set(x,q.length);q.push(x);x=2*x%g;}return q.slice(at.get(x));}
let modular=[];for(let g=3;g<=128;g++){let R=new Set(residues(g)),two=[...R].filter(x=>R.has((x+2)%g)),three=[...R].filter(x=>R.has((x+1)%g)&&R.has((x+2)%g));if(g%4===0&&two.length)throw Error("mod4");if(g%2===0&&three.length)throw Error("parity");for(let k=2;k<=7;k++){if(g%(2**k-1)===0&&three.length)throw Error("Mersenne divisor");if(k>=3&&g%(2**k+1)===0&&three.length)throw Error("Fermat divisor");}if(g<=35&&g%2)modular.push({g,orbit:R.size,two:two.length,three:three.length});}
console.log(JSON.stringify({pathWords:words,typedGraphs:total,unsat,rank2,rank2Unsat:rank2Unsat,kinds,badKinds,thetaCombinations:theta,ramsey:{matrices,valid,triples,denseChecks,maxInd},moduliChecked:126,modular}));