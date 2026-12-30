// Pass 576: authored independent small graph controls of bare hub folding and low-base trimming.
// Synthetic graphs deliberately include dyadics and arbitrary exterior degrees.
let seed=576;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);}
const uniq=a=>[...new Set(a)].sort((x,y)=>x-y);
const pow=x=>x>0&&(x&(x-1))===0;
function graph(n,E){let A=Array.from({length:n},()=>[]);for(let [a,b] of E){A[a].push(b);A[b].push(a);}return A;}
function paths(A,s,t,forbid=new Set()){let ans=new Set();function f(v,V){if(v===t){ans.add(V.length-1);return;}for(let w of A[v])if(!V.includes(w)&&!forbid.has(w))f(w,[...V,w]);}f(s,[s]);return uniq([...ans]);}
function cycles(A){let L=new Set();for(let s=0;s<A.length;s++){function f(v,V){for(let w of A[v])if(w===s){if(V.length>=3)L.add(V.length);}else if(w>s&&!V.includes(w))f(w,[...V,w]);}f(s,[s]);}return uniq([...L]);}
function fold(n,E,labels){let target=labels[0],roots=Array.from({length:n},(_,i)=>labels.includes(i)?target:i),V=uniq(roots),ix=new Map(V.map((v,i)=>[v,i])),seen=new Set(),out=[],loop=false,dup=false;for(let [a,b] of E){a=ix.get(roots[a]);b=ix.get(roots[b]);if(a===b){loop=true;continue;}let k=[Math.min(a,b),Math.max(a,b)].join(",");if(seen.has(k)){dup=true;continue;}seen.add(k);out.push([a,b]);}return {A:graph(V.length,out),loop,dup};}
let hub={cases:0,foldClean:0,loops:0,duplicates:0,foldNew:0,starNew:0,goodCases:0,goodBoth:0,goodFoldWitnesses:0,goodStarWitnesses:0};
for(let rep=0;rep<800;rep++){let n=6+rnd(3),k=2+rep%3,y=n-1,X=Array.from({length:k},(_,i)=>i),U=[...X,y],HE=[];
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(rnd(rep%3===0?6:3)===0)HE.push([a,b]);
 let H=graph(n,HE),Hc=cycles(H),F=fold(n,HE,U),star=graph(n+1,[...HE,...U.map(x=>[x,n])]),starC=cycles(star),foldA=[],starA=[],foldPair=[],starPair=[];
 for(let i=0;i<U.length;i++)for(let j=i+1;j<U.length;j++){let s=U[i],t=U[j],T=paths(H,s,t),T0=paths(H,s,t,new Set(U.filter(v=>v!==s&&v!==t)));foldA.push(...T0);starA.push(...T.map(x=>x+2));if(t!==y){foldPair.push(...T0);starPair.push(...T.map(x=>x+2));}}
 hub.cases++;let novelFold=[];
 if(F.loop){hub.loops++;if(!foldA.includes(1))throw Error("fold loop");novelFold=[1];}
 else if(F.dup){hub.duplicates++;if(!foldA.includes(2))throw Error("fold duplicate");novelFold=[2];}
 else{hub.foldClean++;novelFold=cycles(F.A).filter(t=>!Hc.includes(t));hub.foldNew+=novelFold.length;if(novelFold.some(t=>!foldA.includes(t)))throw Error("fold witness");}
 let novelStar=starC.filter(t=>!Hc.includes(t));hub.starNew+=novelStar.length;if(novelStar.some(t=>!starA.includes(t)))throw Error("star witness");
 let good=X.every(x=>paths(H,x,y).every(t=>!pow(t)&&!pow(t+2)));if(good){hub.goodCases++;let f=novelFold.filter(pow),s=novelStar.filter(t=>t>=4&&pow(t));if(f.some(t=>!foldPair.includes(t))||s.some(t=>!starPair.includes(t)))throw Error("unary exclusion");hub.goodFoldWitnesses+=f.length;hub.goodStarWitnesses+=s.length;if(f.length&&s.length)hub.goodBoth++;}
}
// Construct actual low-base slots: raw K4 minus terminal edge, L={2,3}.
// beta=0 or1; adding the unique exterior edge moves the base interface to unit.
const rawE=[[0,2],[0,3],[1,2],[1,3],[2,3]];
function assemble(n,HE,x,y,beta){let roots=Array.from({length:n},(_,i)=>i),E=[...HE];for(let a of x){let s=roots.length;for(let j=0;j<4;j++)roots.push(s+j);roots[s]=a;if(beta)E.push([s+1,y]);else roots[s+1]=y;for(let [u,v]of rawE)E.push([s+u,s+v]);}
 let V=uniq(roots),ix=new Map(V.map((v,i)=>[v,i])),out=[];for(let [a,b]of E)out.push([ix.get(roots[a]),ix.get(roots[b])]);return {A:graph(V.length,out),x:x.map(a=>ix.get(a)),y:ix.get(y),ix};}
let trim={cases:0,sharedNeighbor:0,toReceiver:0,trimmedPaths:0,adjacentCut:0};
for(let rep=0;rep<180;rep++){let k=3,beta=rep%2,x=[0,1,2],y=3,n=7,u=[4,5,6];
 if(rep%3===0)u[1]=u[0];if(rep%5===0)u[2]=y;
 let HE=x.map((a,i)=>[a,u[i]]);let g=assemble(n,HE,x,y,beta),C=cycles(g.A);
 trim.cases++;
 for(let i=0;i<k;i++){let a=g.ix.get(u[i]);if(u[i]===y){trim.toReceiver++;if(!C.includes(4))throw Error("receiver power");continue;}
 let degreeTwoTips=[g.x[i],g.y]; // exact private slot menu after appending unique u_i-x_i edge
 let forbidden=new Set();for(let j=0;j<k;j++)if(j!==i)forbidden.add(g.x[j]);
 let T=paths(g.A,a,g.y,forbidden);let expected=[3+beta,4+beta];if(!expected.every(t=>T.includes(t)))throw Error("trim changed prices");trim.trimmedPaths++;
 for(let j=i+1;j<k;j++)if(u[i]===u[j]){trim.sharedNeighbor++;if(!C.includes(8))throw Error("shared neighbor power");}
 }
 // Two adjacent degree-three bases with no other exterior incident edges form one y-attached component.
 let alt=assemble(n,[[0,1],[2,6]],x,y,beta),A=alt.A,seen=new Set([alt.x[0]]),Q=[alt.x[0]];for(let v of Q)for(let w of A[v])if(w!==alt.y&&!seen.has(w)){seen.add(w);Q.push(w);}
 if(seen.has(alt.x[2]))throw Error("cut");trim.adjacentCut++;
}
console.log(JSON.stringify({hub,trim}));