// Pass 549. Exact modular menu controls independent of rail coordinates.
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){let t=a%b;a=b;b=t;}return a;}
let seed=549;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
function graph(n,mask){let a=Array.from({length:n},()=>[]),k=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++,k++)if(mask&(1<<k)){a[i].push(j);a[j].push(i)}return a;}
function conn(a,d=-1){let i=d===0?1:0,seen=1<<i,st=[i];while(st.length)for(let u of a[st.pop()])if(u!==d&&!(seen>>u&1)){seen|=1<<u;st.push(u)}return seen===((1<<a.length)-1-(d>=0?(1<<d):0));}
function bicon(a){return a.length>=3&&conn(a)&&a.every((_,i)=>conn(a,i));}
function fullHost(a,ports){if(!conn(a))return false;for(let d=0;d<a.length;d++){let seen=1<<d;for(let i=0;i<a.length;i++)if(!(seen>>i&1)){let st=[i],p=0;seen|=1<<i;while(st.length){let v=st.pop();p|=ports[v];for(let u of a[v])if(!(seen>>u&1)){seen|=1<<u;st.push(u)}}if(!p)return false}}return true}
function pop(x){let s=0;while(x){s++;x&=x-1}return s}
function four(a,ps,t){let n=a.length,adj=Array.from({length:n+t},(_,i)=>i<n?a[i].reduce((m,j)=>m|1<<j,0)|(ps[i]<<n):ps.reduce((m,p,j)=>m|((p>>(i-n)&1)<<j),0));for(let i=0;i<n+t;i++)for(let j=i+1;j<n+t;j++)if(pop(adj[i]&adj[j])>=2)return true;return false}
function menu(a,p,t){let masks=Array.from({length:t},()=>new Int32Array(t)),paths=0;
  function walk(s,v,seen,len){for(let j=s+1;j<t;j++)if(p[v]>>j&1){masks[s][j]|=1<<(len+1);paths++}
  for(let u of a[v])if(!(seen>>u&1))walk(s,u,seen|1<<u,len+1)}
  for(let i=0;i<t;i++)for(let v=0;v<a.length;v++)if(p[v]>>i&1)walk(i,v,1<<v,1);
  let g=0,base=Array.from({length:t},()=>new Int32Array(t));
  for(let i=0;i<t;i++)for(let j=i+1;j<t;j++){
    if(!masks[i][j])continue;let m=masks[i][j],b=31-Math.clz32(m&-m);base[i][j]=b;
    while(m){let l=31-Math.clz32(m&-m);g=gcd(g,l-b);m&=m-1;}
  }
  for(let i=0;i<t;i++)for(let j=i+1;j<t;j++)for(let k=j+1;k<t;k++)if(base[i][j]&&base[j][k]&&base[i][k])g=gcd(g,base[i][j]+base[j][k]-base[i][k]);
  return {g,paths};
}
let tally={full:{cases:0,paths:0,g1:0,g2:0,four:0},oneGate:{cases:0,paths:0,g1:0,g2:0,four:0},lobes:{cases:0,paths:0,g1:0,g2:0,four:0}};
function check(key,a,p,t,allow4){let x=menu(a,p,t),r=tally[key];r.cases++;r.paths+=x.paths;if(x.g===1)r.g1++;else if(x.g===2)r.g2++;else if(allow4&&four(a,p,t))r.four++;else throw Error(JSON.stringify({key,a,p,t,x}));}
function test(a,p,t,bi){let n=a.length,m=p.reduce((s,x)=>s|x,0);if(m!==(1<<t)-1)return;let deficient=a.reduce((s,x,i)=>s+(x.length+pop(p[i])<3),0);
  if(!deficient&&fullHost(a,p))check("full",a,p,t,true);
  if(bi&&deficient<=1&&p.filter(Boolean).length>=2)check("oneGate",a,p,t,false);
}
for(let n=1;n<=4;n++)for(let m=0;m<1<<(n*(n-1)/2);m++){let a=graph(n,m);if(!conn(a))continue;let bi=bicon(a);
  for(let t=2;t<=3;t++)for(let z=0;z<1<<(n*t);z++){let p=a.map((_,i)=>(z>>(t*i))&((1<<t)-1));test(a,p,t,bi);}
}
for(let k=0;k<30000;k++){let n=5+rnd(2),a=graph(n,rnd(1<<(n*(n-1)/2)));if(!conn(a))continue;let bi=bicon(a),t=2+rnd(3),p=a.map(()=>rnd(1<<t));test(a,p,t,bi);}
function makeLobe(t){for(let attempts=0;attempts<200;attempts++){let n=2+rnd(4),a=graph(n,rnd(1<<(n*(n-1)/2)));if(n===2?!conn(a):!bicon(a))continue;
 let p=a.map((_,i)=>i===0?0:rnd(1<<t));if(!p.some(Boolean)||a.some((v,i)=>i!==0&&v.length+pop(p[i])<3))continue;return {a,p};}return null}
for(let k=0;k<20000;k++){let t=2+rnd(3),a=makeLobe(t),b=makeLobe(t);if(!a||!b)continue;let n=a.a.length,p=a.p.concat(b.p),g=a.a.map(v=>v.slice()).concat(b.a.map(v=>v.map(i=>i+n))),prev=0;
 // Connect gates by a positive-length trunk (degree two allowed).
 let l=1+rnd(3);for(let j=1;j<l;j++){let u=g.length;g.push([prev]);g[prev].push(u);p.push(0);prev=u}g[prev].push(n);g[n].push(prev);
 let used=p.reduce((s,x)=>s|x,0);if(pop(used)<2)continue;check("lobes",g,p,t,true);
}
console.log(JSON.stringify(tally,null,2));
