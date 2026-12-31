// Pass 620 controls: literal dyadic-layer triple bins, reflection
// overlap/counting and primary/odd image placement.
let seed=0x620c013;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function pop(x){let t=0;while(x){x&=x-1;t++}return t}
function pow(x){return x>=4&&(x&(x-1))===0}
function layer(v,A,B){if(v<=A||v>=B)return null;let side=(v-A<=B-v)?0:1,d=side?B-v:v-A;return [side,Math.floor(Math.log2(d))].join(",")}
let bins=0,triples=0,cover=0;
for(let it=0;it<8000;it++){
 let A=rand(100)-50,B=A+3+rand(500),G=new Map,E=1+rand(30);
 for(let v=A+1;v<B;v++)if(rand(5)===0){let k=layer(v,A,B);if(!G.has(k))G.set(k,[]);G.get(k).push(v);cover++}
 let small=0,large=0;
 for(let [k,x] of G){bins++;let width=x[x.length-1]-x[0];if(x[0]-width<A||x[x.length-1]+width>B)throw Error("layer margin");let scale=2**Number(k.split(",")[1]);if(scale<=E)small+=x.length;else large++;
  for(let t=0;t<Math.min(30,x.length*2);t++){let [r,s,u]=Array.from({length:3},()=>x[rand(x.length)]);for(let z of [r+s-u,s+u-r,u+r-s])if(z<A||z>B)throw Error("reflection spill");triples++}
 }if(small>4*E||large>2*(2+Math.ceil(Math.log2(2+(B-A)/E))))throw Error("layer count")
}
console.log({bins,triples,cover});
// For all small window parameters satisfying the two class rules,
// inspect actual overlap endpoints and each range of reflection points.
let overlaps=0,points=0;
for(let k=4;k<=8;k++){let p=2**k;for(let a=1;a<=p/4;a+=1){let eta=a/p;for(let c=0;c<2;c++){
 let P=c?2*p:p,h=c?a+1:1,W=Math.floor(c?p/4:a/4);if(W<1)continue;
 for(let it=0;it<400;it++){
 let x=rand(9),y=x+1+rand(W),lo=c?2*p-a+1:p,hi=c?2*p-1:2*p-a;
 if(lo>hi)continue;let r=lo+rand(hi-lo+1),s=lo+rand(hi-lo+1);
 let A=[1-x,r-x],B=[2*P-s-y,2*P-1-y],l=Math.max(A[0],B[0]),u=Math.min(A[1],B[1]);
 if(l<=u){if(l!==B[0]||u!==A[1])throw Error("not suffix overlap");overlaps++}
 for(let z=x+h;z<=y-h;z++){let v=P-z;if(v<l||v>u)throw Error("overlap point");points++}
 }
}}}
console.log({overlaps,points});
// Synthetic parity-frame rows, only retain rows with literal pair
// avoidance for all prices and reductions at forced odd moves.
let rows=0,primary=0,extra=0,maxMult=0;
const menus=[[1],...[4,8,16,32,64].flatMap(p=>[2,4,8,16,32].map(q=>[p,q+1]))];
function compatible(x,y,a,b,odd){for(let c of a)for(let d of b){let v=y-x+c+d;if(pow(v)||(odd&&pow(v-2)))return false}return true}
for(let it=0;it<12000;it++){
 let X=[],M=[],block=[],n=3+rand(13),x=0,bl=0;
 for(let i=0;i<n;i++){if(i){let k=rand(6);x+=k===0?3:k===1?4:2;if(k===0)bl++}X.push(x);block.push(bl);
  let ok=menus.filter(a=>M.every((b,j)=>!b.length||compatible(X[j],x,b,a,block[j]!==bl)));M.push(ok.length&&rand(7)?ok[rand(ok.length)]:[]);
 }
 let H=64,maxSpan=0;for(let i=0;i<n;i++)for(let j=i;j<n&&block[j]===block[i];j++)maxSpan=Math.max(maxSpan,X[j]-X[i]+1);
 let S=1;while(S<10*(H+maxSpan+1))S*=2;let P=new Set,E=new Map;
 for(let i=0;i<n;i++){let p=M[i][0];if(!p)continue;let ar=p===1?[X[i]-1,X[i]+1]:[X[i]+p,X[i]-p+S];for(let t of ar){if(P.has(t))throw Error("primary collision");P.add(t);primary++}}
 for(let i=0;i<n;i++){let p=M[i][0];if(!p)continue;let a=p===1?1:M[i][1],t=X[i]-a+S;if(P.has(t))throw Error("extra collision");extra++;let set=E.get(t)||new Set;if(set.has(a))throw Error("same price collision");set.add(a);E.set(t,set);maxMult=Math.max(maxMult,set.size)}
 rows++;
}
console.log({rows,primary,extra,maxMult});
// Geometric aggregation of the log-enhanced square-root envelope.
// Fixed scale ratios and sufficiently many dyadic bins.
let rate=0;for(let i=0;i<10000;i++){let H=2**(5+rand(40)),D=H/2**rand(31),u=H/D,baseline=Math.sqrt(D/H)*Math.log2(2+u),sum=0;for(let j=0;j<100;j++)sum+=Math.sqrt(D/(H*2**j))*Math.log2(2+u*2**j);if(sum>10*baseline)throw Error("geometric bound");rate++}
console.log({rate});