// Pass 332: finite menu algebra and grammar controls; synthetic menus do not assert realizability.
let seed=33220261228>>>0;function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
function chk(x,m){if(!x)throw Error(m)}
const bit=L=>L.reduce((z,x)=>z|(1n<<BigInt(x)),0n), max=z=>z.toString(2).length-1;
function vals(z){let a=[],i=0;while(z){if(z&1n)a.push(i);z>>=1n;i++}return a}
function sum(a,b){let c=0n;for(let x of vals(a))c|=b<<BigInt(x);return c}
function append(a,b,j){return sum(a,b)<<BigInt(j)}
function key(l,r,s){return l+":"+r+":"+s}
function dp(cat,P){let open=[],seen=new Set(),out=new Set([key(1,1,2n)]);
 function add(l,x){if(max(x)>P)return;let k=l+":"+x;if(!seen.has(k)){seen.add(k);open.push([l,x])}}
 for(let L of cat)for(let l=0;l<=1;l++)add(l,L<<BigInt(l));
 for(let [l,x] of open){for(let r=0;r<=1;r++){let z=x<<BigInt(r);if(max(z)<=P)out.add(key(l?1:2,r?1:2,z))}
 for(let L of cat)for(let j=0;j<=1;j++)add(l,append(x,L,j))}
 return out
}
function brute(cat,P){let out=new Set([key(1,1,2n)]);function rec(l,x){if(max(x)>P)return;for(let r=0;r<=1;r++){let z=x<<BigInt(r);if(max(z)<=P)out.add(key(l?1:2,r?1:2,z))}for(let L of cat)for(let j=0;j<=1;j++)rec(l,append(x,L,j))}
 for(let L of cat)for(let l=0;l<=1;l++)rec(l,L<<BigInt(l));return out}
function good(z,J,num,den){let m=max(z);if(m<=J)return true;let a=vals(z),first=a[0],last=first;for(let x of a.slice(1)){if(x!==last+1){if(den*(last-2*first)>=num*m)return true;first=x}last=x}return den*(last-2*first)>=num*m}
let count={slotDP:0,slotStates:0,projectionCases:0,physicalPaths:0,physicalCycles:0,bareAtoms:0,bareAdmissible:0};
for(let i=0;i<600;i++){let cat=Array.from({length:1+Math.floor(rnd()*3)},()=>bit([...new Set([1+Math.floor(rnd()*4),3+Math.floor(rnd()*4),3+Math.floor(rnd()*4)])])),P=6+Math.floor(rnd()*8);
 let a=dp(cat,P),b=brute(cat,P);chk(a.size===b.size&&[...a].every(k=>b.has(k)),"slot DP differs");count.slotDP++;count.slotStates+=a.size}
function adj(n,es){let a=Array.from({length:n},()=>[]);for(let [u,v] of es){a[u].push(v);a[v].push(u)}return a}
function connected(a,ban=new Set()){let q=[a.findIndex((_,i)=>!ban.has(i))],v=new Set(q);for(let u of q)for(let w of a[u])if(!ban.has(w)&&!v.has(w)){v.add(w);q.push(w)}return v.size===a.length-ban.size}
function paths(a,s,t){let out=[];function rec(u,vis,p){if(u===t){out.push(p);return}for(let v of a[u])if(!vis.has(v)){vis.add(v);rec(v,vis,[...p,v]);vis.delete(v)}}rec(s,new Set([s]),[s]);return out}
function cycles(a){let out=[];for(let s=0;s<a.length;s++){function rec(u,vis,p){for(let v of a[u]){if(v===s&&p.length>=3&&p[1]<u)out.push(p);if(v>s&&!vis.has(v)){vis.add(v);rec(v,vis,[...p,v]);vis.delete(v)}}}rec(s,new Set([s]),[s])}return out}
function sumMenus(p,map,closed=false){let z=1n;for(let i=0;i<p.length-1+(closed?1:0);i++){let x=p[i],y=p[(i+1)%p.length];z=sum(z,map.get(Math.min(x,y)+":"+Math.max(x,y)))}return z}
for(let tr=0;tr<350;tr++){
 let n=3+Math.floor(rnd()*3),E=[];for(let i=1;i<n;i++)E.push([Math.floor(rnd()*i),i]);for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(!E.some(([x,y])=>x===i&&y===j)&&rnd()<.24)E.push([i,j]);
 let log=adj(n,E),map=new Map(),es=[],N=n,internal=0n;
 for(let [u,v] of E){let L=[...new Set([1+Math.floor(rnd()*4),...(rnd()<.6?[1+Math.floor(rnd()*4)]:[])])];map.set(u+":"+v,bit(L));for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++)internal|=1n<<BigInt(L[i]+L[j]);
 for(let l of L){let a=u;for(let k=1;k<l;k++){es.push([a,N]);a=N++}es.push([a,v])}}
 let phy=adj(N,es),pred=paths(log,0,n-1).reduce((z,p)=>z|sumMenus(p,map),0n),act=bit(paths(phy,0,n-1).map(p=>p.length-1));chk(pred===act,"projecting path menu");count.physicalPaths+=vals(act).length;
 pred=cycles(log).reduce((z,p)=>z|sumMenus(p,map,true),internal);act=bit(cycles(phy).map(p=>p.length));chk(pred===act,"cycle menu includes individual slot cycles");count.projectionCases++;count.physicalCycles+=cycles(phy).length;
}
for(let n=4;n<=6;n++){let ep=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(i||j!==1)ep.push([i,j]);for(let mask=0;mask<(1<<ep.length);mask++){let es=ep.filter((_,i)=>(mask>>i)&1),a=adj(n,[...es,[0,1]]);if(a[0].length!==3||a[1].length!==3||a.some(l=>l.length<3))continue;let con=true;for(let i=0;i<n&&con;i++)for(let j=i+1;j<n&&con;j++)if(!connected(a,new Set([i,j])))con=false;if(!con)continue;count.bareAtoms++;let f=adj(n,es);if(!cycles(f).some(p=>p.length===4||p.length===8))count.bareAdmissible++;}}
function repeatTest(L,J,num,den,stopEarly=false){let l=vals(L),m=max(L)+1,gnum=m-2*(l[0]+1),gapNum=gnum*den-num*m;chk(gapNum>0,"positive gap");let W=Math.ceil(Math.max(m*m,(den*(3*m*m+1)+num)*m/gapNum));let z=1n,tested=0,fail=null;for(let k=1;k<=Math.floor(W/(m-1));k++){z=sum(z,L);for(let j=0;j<=k+1;j++){let out=z<<BigInt(j);if(max(out)>W)continue;tested++;if(!good(out,J,num,den)&&!fail){fail={k,unitJoins:j,menu:vals(out)};if(stopEarly)return {L:l,J,delta:num+"/"+den,cap:W,tested,firstFailure:fail}}}}return {L:l,J,delta:num+"/"+den,cap:W,tested,firstFailure:fail}}
let pass=repeatTest(bit([1,2,3,4,5,6]),1,1,5),fail=repeatTest(bit([6,7,8,14,15,16]),18,1,10,true);chk(!pass.firstFailure&&fail.firstFailure,"synthetic expected outcome");chk(count.bareAdmissible===0,"small bare test");
console.log(JSON.stringify({seed:33220261228,counts:count,syntheticClosure:{pass,fail},status:"PASS",scope:"finite arithmetic and projection controls; small bare atoms only; synthetic menu closure is not realizability or a global fixed-parameter certificate"}));