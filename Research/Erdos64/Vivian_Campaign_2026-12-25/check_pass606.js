// Pass 606 independent exact H=48 combined local/global station test.
const mod=(x,h)=>(x%h+h)%h;
function periods(h){let a=1%h,s=[],seen=new Map();while(!seen.has(a)){seen.set(a,s.length);s.push(a);a=(2*a)%h;}return new Set(s.slice(seen.get(a)));}
function maximal(h,cb,cap=2000000){
 const P=periods(h),V=Array.from({length:h},(_,i)=>i).filter(i=>!P.has(2*i%h)),bits=Array.from({length:h},(_,i)=>1n<<BigInt(i)),N=Array(h).fill(0n);
 let all=0n;for(const i of V){all|=bits[i];for(const j of V)if(i!==j&&!P.has((i+j)%h))N[i]|=bits[j];}
 const list=m=>V.filter(v=>m&bits[v]);let nodes=0,cliques=0,stopped=false;
 function dfs(R,P,X){if(stopped)return;if(++nodes>cap){stopped=true;return;}if(!P&&!X){cliques++;cb(list(R));return;}
 let p=-1,b=-1;for(const v of list(P|X)){const k=list(P&N[v]).length;if(k>b){p=v;b=k;}}
 let can=P&~N[p];for(const v of list(can)){dfs(R|bits[v],P&N[v],X&N[v]);P&=~bits[v];X|=bits[v];if(stopped)return;}}
 dfs(0n,all,0n);return {nodes,cliques,complete:!stopped};}
function scan(h,cap){let solutions=0,good=0,cover=0,maxSize=0,best=null,allMax=0;const d=h/(h%2?1:2),required=Array.from({length:d},(_,i)=>2*i%h).filter(x=>h%4!==0||x!==h/2);
 const info=maximal(h,B=>{if(!B.length)return;const s=new Set(B),D=new Set(B.flatMap(x=>B.map(y=>mod(x-y,h))));if(!required.every(x=>D.has(x)))return;solutions++;maxSize=Math.max(maxSize,B.length);const pair=B.filter(x=>s.has((x+1)%h));const dt=new Set(pair.flatMap(x=>pair.map(y=>mod(x-y,h))));let n=Array.from({length:d},(_,i)=>2*i%h).filter(x=>dt.has(x)).length;if(n>good){good=n;best=B;}if(required.every(x=>dt.has(x)))allMax++;
 let v=Array.from({length:d},(_,i)=>2*i%h).filter(x=>B.filter(y=>s.has((y+x)%h)).length>=2).length;cover=Math.max(cover,v);
 },cap);
 return {h,d,...info,solutions,maxSize,good,cover,forcedBad:solutions?Math.max(0,d-1-good):null,allGood:allMax,best};}

function per(h){let p=1,s=[],seen=new Map();while(!seen.has(p)){seen.set(p,s.length);s.push(p);p=2*p%h;}return {all:s,rec:s.slice(seen.get(p))};}
function station(h,i,cap=100000){
const {all,rec}=per(h);const F=new Set(rec.flatMap(p=>[p,mod(p+2*i,h),mod(p-2*i,h)]));const Q=2**(Math.log2(h&-h)-1);
const small=[];for(let p=1;p<Q;p*=2)if(!F.has(2*p%h))small.push(p);
const V=Array.from({length:h},(_,x)=>x).filter(x=>!F.has(2*x%h)),bits=Array.from({length:h},(_,i)=>1n<<BigInt(i));
const allV=V.reduce((s,x)=>s|bits[x],0n),N=Array(h).fill(0n);for(const x of V)for(const y of V)if(x!==y&&!F.has((x+y)%h))N[x]|=bits[y];
const powers=new Set(all.filter(x=>x!==2)); // need actual powers >=4 residues might include 2 via recurrence! fix below
powers.clear();powers.add(1);for(const p of rec)powers.add(p);for(let p=4;p<h;p*=2)powers.add(p%h);
let count=0,found=null,aborted=false;
for(let e=0;e<2&&!found&&!aborted;e++){
 const clauses=Array.from({length:h/2},(_,j)=>2*j+e).map(t=>[...powers].reduce((s,p)=>s|bits[(t+p)%h],0n)&allV);
 const list=m=>V.filter(x=>m&bits[x]);
 const seen=new Set();
 function dfs(S,R){if(found||aborted)return;if(++count>cap){aborted=true;return;}const key=S.toString()+"/"+R.toString();if(seen.has(key))return;seen.add(key);
 let chosen=null,sz=Infinity;for(const clause of clauses){if(clause&S)continue;const opts=clause&R;if(!opts)return;let c=0,m=opts;while(m){m&=m-1n;c++;}if(c<sz){sz=c;chosen=opts;if(c===1)break;}}
 if(chosen===null){found={e,S:list(S)};return;}
 for(const x of list(chosen))dfs(S|bits[x],R&N[x]);
 }
 dfs(0n,allV);
}
return {h,i,small,large:Boolean(found),found,count,complete:!aborted};
}
function dy(p){return p>=4&&(p&(p-1))===0;}
function powgap(p){return p>=1&&(p&(p-1))===0;}
function window(h,rows,start,limit=2e6){
 const d=h/2,forced=[];for(let j=0;j<d-1;j++){const r=rows[(start+j)%d];if(!r.large&&r.complete)forced.push({at:j,mod:(start+j)%d,V:r.small});}
 // any unclassified station is allowed unlimited, no false exclusion.
 let tested=0,found=null,abort=false,assign=[],degree=Array(forced.length).fill(0),edges=[];
 function dfs(i){if(found||abort)return;if(++tested>limit){abort=true;return;}if(i===forced.length){found={assign:assign.slice(),edges:edges.slice()};return;}
  for(const x of forced[i].V){let N=[];let ok=true;for(let j=0;j<i;j++){let gap=forced[i].at-forced[j].at;if(!dy(gap+x+assign[j]))continue;
   if(powgap(gap)||x===1||assign[j]===1||degree[j]){ok=false;break;}N.push(j);
  }if(!ok||N.length>1)continue;
  // conflicts from nested-spoke proof must be noncrossing, disjoint or nested.
  if(N.length&&edges.some(([u,v])=>u<N[0]&&N[0]<v&&v<i))continue;
  assign.push(x);for(const j of N){degree[j]++;degree[i]++;edges.push([j,i]);}dfs(i+1);for(const j of N){degree[j]--;degree[i]--;edges.pop();}assign.pop();
 }}
 dfs(0);return {start,forced:forced.length,tested,found,complete:!abort};
}

function scanCoupled(h,cap=200000){
 const d=h/2,rows=Array.from({length:d},(_,i)=>station(h,i));
 const {rec}=per(h),P=new Set([1,...rec]);for(let p=4;p<h;p*=2)P.add(p%h);
 const bit=x=>1n<<BigInt(x), mask=(1n<<BigInt(h))-1n;
 const clauses=[0,1].map(e=>Array.from({length:d},(_,j)=>[...P].reduce((s,p)=>s|bit((2*j+e+p)%h),0n)));
 const powerHit=m=>clauses.some(c=>c.every(a=>m&a));
 function rot(x,i){const n=BigInt(i%h);return ((x<<n)|(x>>(BigInt(h)-n)))&mask;}
 let total=0,surv=0,fail=0,patterns=new Map(),examples=[];
 const info=maximal(h,B=>{
  const D=new Set(B.flatMap(x=>B.map(y=>mod(x-y,h))));
  if(!Array.from({length:d},(_,i)=>2*i).filter(x=>h%4!==0||x!==h/2).every(x=>D.has(x)))return;
  total++;const maskB=B.reduce((s,x)=>s|bit(x),0n),rr=rows.map((r,i)=>({...r,large:r.large&&powerHit(maskB&rot(maskB,2*i))}));
  const key=rr.map(x=>x.large?"1":"0").join("");let res=patterns.get(key);
  if(!patterns.has(key)){res=Array.from({length:d},(_,i)=>window(h,rr,i,200000)).find(x=>x.found||!x.complete)||false;patterns.set(key,res);}
  if(res){surv++;if(examples.length<3)examples.push({B,key,start:res.start,found:res.found});}else fail++;
 },cap);return {h,...info,total,surv,fail,patterns:patterns.size,patternKeys:[...patterns.keys()],examples};
}

const r=scanCoupled(48); if(!r.complete||r.surv||r.total!==75392||r.patterns!==15)throw Error("Unexpected result: "+JSON.stringify(r));console.log(JSON.stringify(r));

function coarse80(){
 const h=80,d=h/2,q=5,rows=Array.from({length:d},(_,i)=>station(h,i));
 let patterns=0,found=0,hit=null,cache=new Map();
 for(let code=0;code<3**7;code++){let state=code,f=Array(16).fill(0);f[0]=1;f[8]=1;
  for(let i=1;i<8;i++){const c=state%3;state=Math.floor(state/3);if(c===0)f[i]=q;else if(c===1)f[16-i]=q;else{f[i]=1;f[16-i]=1;}}
  const allow=Array.from({length:8},(_,i)=>{
   const s=Array.from({length:16},(_,j)=>Math.min(f[j],f[(j+2*i)%16]));
   return [0,1].some(e=>Array.from({length:8},(_,j)=>2*j+e).every(t=>s[t]>0||[1,4,8].reduce((a,p)=>a+s[(t+p)%16],0)>=q));
  });
  const rr=rows.map((r,i)=>({...r,large:r.large&&allow[i%8]}));const key=rr.map(r=>r.large?"1":"0").join("");let res=cache.get(key);
  if(!cache.has(key)){res=Array.from({length:d},(_,i)=>window(h,rr,i,100000)).find(x=>x.found||!x.complete)||false;cache.set(key,res);}
  patterns++;if(res){found++;if(!hit)hit={f,allow,res};}
 }
 return {h,patterns,cache:cache.size,found,hit,localComplete:rows.every(r=>r.complete),localStates:rows.reduce((s,r)=>s+r.count,0),patternKeys:[...cache.keys()]};
}
const s=coarse80(); if(s.found||!s.localComplete)throw Error(JSON.stringify(s));console.log(JSON.stringify(s));
