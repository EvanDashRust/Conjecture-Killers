// Pass 909: all exact integer tripod inequalities and finite rounding controls.
// No actual dyadic-free minimum or graph census is claimed.
const ok=(x,m)=>{if(!x)throw Error(m)};
function solve(l,u){
 l=l.map(a=>Math.max(2,a));if(l.some((a,i)=>a>u[i]))return null;
 const x=l.slice(),k=x.indexOf(Math.max(...x)),i=(k+1)%3,j=(k+2)%3;
 const delta=x[k]+2-x[i]-x[j];
 if(delta>0){
  const p=Math.min(delta,u[i]-x[i]);x[i]+=p;x[j]+=delta-p;
  if(x[j]>u[j])return null;
 }else if(x.reduce((p,q)=>p+q,0)%2){
  const a=x.findIndex((v,k)=>v<u[k]);if(a<0)return null;x[a]++;
 }
 const t=[(x[0]+x[1]-x[2])/2,(x[0]+x[2]-x[1])/2,(x[1]+x[2]-x[0])/2];
 ok(t.every(v=>v>=1&&Number.isInteger(v)),'invalid arm');ok(x.every((a,i)=>a>=l[i]&&a<=u[i]),'invalid turn');
 return t;
}
const intervals=[];for(let l=1;l<=9;l++)for(let u=l;u<=9;u++)intervals.push([l,u]);
let cnt=0,yes=0;
for(const a of intervals)for(const b of intervals)for(const c of intervals){let ls=[a[0],b[0],c[0]],us=[a[1],b[1],c[1]],best=Infinity;
 for(let x=1;x<9;x++)for(let y=1;y<9;y++)for(let z=1;z<9;z++){const s=[x+y,x+z,y+z];if(s.every((p,i)=>ls[i]<=p&&p<=us[i]))best=Math.min(best,x+y+z)}
 const t=solve(ls,us);ok((t?t.reduce((p,q)=>p+q,0):Infinity)===best,'optimizer');cnt++;if(t)yes++;
}
let rounded=0,rich=0;
const pairs=[[0,1],[0,2],[1,2]],K=12,C=K*K;
for(const B of [[2100,3200,4400],[2100,2400,3300],[2100,2400,4400]])for(let x=0;x<=29;x++)for(let y=0;y<=29;y++)for(let z=0;z<=29;z++){if((x+y)%2||(x+z)%2||(y+z)%2)continue;
 const e=[x/2,y/2,z/2],A=[700,800,1100],a=3,b=9,w=10;
 const t=e.map((v,i)=>Math.ceil((A[i]+v+C/2)/a));
 for(const [i,j] of pairs){const d=e[i]+e[j],s=t[i]+t[j],sig=B[i]-3*A[i]+B[j]-3*A[j],pstar=Math.max(d,3*d-sig+4*C+2*b);
 ok(a*s>=A[i]+A[j]+d+C,'round lower');
 ok(b*s<=B[i]+B[j]+pstar-C,'round upper');
 if(pstar===d)rich++;
 rounded++}
 ok(1+w*t.reduce((v,s)=>v+s,0)<=1+w*((A.reduce((v,s)=>v+s,0)+1.5*Math.max(x+y,x+z,y+z)/2+1.5*C)/a+3),'order rounding');
}
console.log('integer interval triples',cnt,'feasible',yes,'exact minimum order matched');
console.log('metric donor pair bounds',rounded,'no connector upper reserve needed',rich);
console.log('PASS: interval/rounding optimizer only; no minimum graph existence claim.');