// Pass 455 finite bookkeeping controls. Synthetic integer menus and route trees, not proof of source graph theorems.
let seed=4552026;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}function ok(x,m){if(!x)throw Error(m)}
let intervals=0,trimArithmetic=0,cutLedger=0,treeControls=0,frontierControls=0;
function plus(A,B){let S=new Set;for(let a of A)for(let b of B)S.add(a+b);return S}
for(let z=0;z<2500;z++){
 let H=7+rng(10),k=1+rng(3*H),u=rng(k+5),q=1+rng(k),S=new Set;
 for(let i=0;i<q;i++)S.add(rng(k));
 let A=new Set([0]),m=u,D=0,U=0,designL=0,designU=0,n=0;
 for(let i=0;i<k;i++){
  let a=1+rng(Math.floor((H-3)/2)),b=2*a+3+rng(H-2*a-2),t=a+rng(b-a),L=[...new Set([a,b,t,t+1])];
  m+=a;
  if(S.has(i)){A=plus(A,L);D+=a;U+=b;designL+=n<H?t:a;designU+=n<H?t+1:b;n++;}
 }
 if(n>=H){for(let x=designL;x<=designU;x++)ok(A.has(x),"reserved width interval");ok(designL-D<=H*H&&U-designU<=H*H,"endpoint losses");}
 let E=H*H;
 if(D+E<=U-E){
  for(let x=D+E;x<=U-E;x++)ok(A.has(x),"clipped interval");
  let l=m-D+D+E,hi=m-D+U-E; // shift all omitted to minima
  ok(hi-2*l===U-m-D-3*E,"route surplus identity");
  let e0=hi-2*l;ok(U<=m+D+3*E+e0,"signed cap");
 }
 intervals++;
}
for(let z=0;z<8000;z++){
 let m=20+rng(10000),P=20+rng(1000000),log=Math.log2(2*P),H=m/log,hh=2**(1+rng(Math.floor(log)));
 if(hh>H){let bound=(m+hh*Math.log2(2*hh))/hh;ok(bound<=2*log+1e-7,"shell normalization");}
 let F=rng(50),a=Array.from({length:F},()=>1+rng(50)),sum=a.reduce((u,v)=>u+v,0);
 ok(sum+F<=2*sum,"low sites");trimArithmetic++;
}
for(let z=0;z<10000;z++){
 let a=.01+rng(80)/100,R=1+rng(70),eta=a/(4*R),K=1+rng(100),e0=rng(3),d=1+rng(100000),d1=d+rng(100),p1=d1+rng(Math.max(1,Math.floor(R*d-d1+1))),z1=rng(10000);
 if(p1<=R*d&&a*d1-eta*p1-K*(z1+1)<=e0){ok(K*(z1+1)+e0+1e-7>=3*a*d/4,"thin cut bill");}
 cutLedger++;
}
// Expand an artificial minimum-preserving raw occurrence tree and track q-k.
for(let z=0;z<4000;z++){
 let root={d:20+rng(120),level:0};let active=[root],q=0,k=1,w=-1,jSum=0,expanded=[],m=root.d;
 for(let i=0;i<150&&active.length;i++){
  let index=rng(active.length),v=active.splice(index,1)[0];
  let qv=1+rng(v.d),remaining=v.d-qv,children=[];
  while(remaining>0){let x=1+rng(remaining);children.push({d:x,level:v.level+1});remaining-=x;}
  let jv=Math.max(1,qv-children.length)+rng(5);
  ok(qv<=children.length+jv,"unit count");
  q+=qv;k+=children.length-1;w+=qv+1-children.length;jSum+=jv+1;
  active.push(...children);expanded.push(v);
  ok(q+active.reduce((a,b)=>a+b.d,0)===m,"minimum frontier");
  ok(k===active.length&&w===q-k&&w<=-1+jSum,"w telescope");
 }
 let per=new Map;
 for(let v of expanded)per.set(v.level,(per.get(v.level)||0)+v.d);
 ok([...per.values()].every(x=>x<=m),"level minimum mass");treeControls++;
}
for(let z=0;z<8000;z++){
 let gamma=.01+rng(80)/100,d=1+rng(1000000),B=rng(1000000),w=Math.floor(d-2*B)+rng(100000),E=rng(100),e0=rng(3);
 if(d<=w+2*B&&e0>=gamma*B-w-3*E){
  ok(w+1e-7>=(gamma*d-6*E-2*e0)/(2+gamma),"frontier unit lower bound");
 }
 frontierControls++;
}
console.log(JSON.stringify({intervals,trimArithmetic,cutLedger,treeControls,frontierControls,status:"passed"}));