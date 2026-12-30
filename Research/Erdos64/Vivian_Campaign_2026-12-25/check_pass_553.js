// Pass 553 finite geometric controls in unit physical graphs.
let seed=553;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
function make(n,mask){let a=Array.from({length:n},()=>[]),k=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++,k++)if(mask&(1<<k)){a[i].push(j);a[j].push(i)}return a}
function conn(a,mask){let s=31-Math.clz32(mask&-mask),seen=1<<s,st=[s];while(st.length){for(let w of a[st.pop()])if((mask>>w&1)&&!(seen>>w&1)){seen|=1<<w;st.push(w)}}return seen===mask}
function pop(x){let c=0;while(x){c++;x&=x-1}return c;}
function bi(a,mask){if(pop(mask)<3||!conn(a,mask))return false;for(let i=0;i<a.length;i++)if(mask>>i&1&&!conn(a,mask^(1<<i)))return false;return true}
function cycle4(a){for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)if(a[i].filter(v=>a[j].includes(v)).length>=2)return true;return false;}
function longestRoot(a){let best=[];function dfs(v,seen,p){if(p.length>best.length)best=p.slice();for(let w of a[v])if(!(seen>>w&1)){p.push(w);dfs(w,seen|1<<w,p);p.pop()}}dfs(0,1,[0]);return best}
function cycleLength(a,mask){let best=0;for(let s=0;s<a.length;s++)if(mask>>s&1){function dfs(v,seen,p){for(let w of a[v])if(w===s&&p.length>=3)best=Math.max(best,p.length);else if(w>s&&(mask>>w&1)&&!(seen>>w&1)){p.push(w);dfs(w,seen|1<<w,p);p.pop()}}dfs(s,1<<s,[s])}return best}
function paths(a,x,y,mask){let lens=new Set;function dfs(v,seen,d){if(v===y){lens.add(d);return}for(let w of a[v])if(mask>>w&1&&!(seen>>w&1))dfs(w,seen|1<<w,d+1)}dfs(x,1<<x,0);return [...lens]}
function properMax(a,n){let S=[0,...Array.from({length:a.length-n},(_,i)=>n+i)],q=0;for(let s of S)for(let t of S)if(s<t){function dfs(v,seen,d){if(v===t){q=Math.max(q,d);return}for(let w of a[v])if(!seen.has(w)&&(w>0&&w<n||w===t)){seen.add(w);dfs(w,seen,d+1);seen.delete(w)}}dfs(s,new Set([s]),0)}return q}
let tally={connectedBare:0,leafCases:0,cyclicCases:0,options:0,longCostBound:0,bad:0};
function check(a){let n=a.length;if(!conn(a,(1<<n)-1)||cycle4(a))return;
 tally.connectedBare++;
 let full=a.map(v=>v.slice());for(let i=1;i<n;i++)while(full[i].length<3){let t=full.length;full.push([i]);full[i].push(t)}
 if(a.some((x,i)=>i>0&&x.length===1)){let v=a.findIndex((x,i)=>i>0&&x.length===1),ys=full[v].filter(x=>x>=n);if(ys.length<2)throw Error("leaf failure");tally.leafCases++;return}
 let R=longestRoot(a);if(R.length<3)return;let r=R.length-1,u=R[r],w=a[u].find(j=>j!==R[r-1]);if(w===undefined||R.indexOf(w)<0)throw Error("terminal no back contact");
 let cyc=R.slice(R.indexOf(w)),cm=cyc.reduce((m,v)=>m|1<<v,0),D=0;
 for(let mask=0;mask<1<<n;mask++)if((mask&cm)===cm&&pop(mask)>pop(D)&&bi(a,mask))D=mask;
 if(!D)throw Error("no block");
 let xi=R.findIndex(w=>D>>w&1),x=R[xi];if(R.slice(xi).some(v=>!(D>>v&1)))throw Error("leave reenter");
 let bivs=Array.from({length:n},(_,i)=>i).filter(i=>(D>>i&1)&&a[i].filter(w=>D>>w&1).length===2);
 let y=-1,lens;for(let z of bivs)if(z!==x){let p=paths(a,x,z,D);if(p.some(i=>p.includes(i+1)||p.includes(i+2))){y=z;lens=p;break}}
 if(y===-1)throw Error(JSON.stringify({msg:"no movable exit",a,R,D,bivs}));
 let seen=new Set(R.slice(0,xi));for(let i=0;i<n;i++)if(D>>i&1&&i!==y)seen.add(i);seen.add(y);
 let q=[y],parent=new Map,hit=null;for(let i=0;i<q.length&&!hit;i++){for(let z of full[q[i]])if(!seen.has(z)){seen.add(z);parent.set(z,q[i]);if(z>=n){hit=z;break}q.push(z)}}
 if(hit===null)throw Error(JSON.stringify({msg:"no label exit",a,R,D,y,bivs}));
 let tail=0;for(let w=hit;w!==y;w=parent.get(w))tail++;
 let max=xi+Math.max(...lens)+tail, Q=properMax(full,n);if(max+1e-8<Math.sqrt(Math.max(0,Q-2))/4)throw Error("long bound");
 tally.cyclicCases++;tally.options+=lens.length;tally.longCostBound++;
}
for(let n=2;n<=6;n++)for(let m=0;m<1<<(n*(n-1)/2);m++)check(make(n,m));
for(let k=0;k<10000;k++){let n=7;check(make(n,rnd(1<<(n*(n-1)/2))))}
console.log(JSON.stringify(tally,null,2));
