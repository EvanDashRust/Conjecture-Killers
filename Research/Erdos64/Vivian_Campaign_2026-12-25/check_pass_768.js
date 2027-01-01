// Pass768: deterministic transport and weighted segment controls.
let seed=189421;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let ledger=0,transport=0,chains=0,weighted=0;
for(let tr=0;tr<6000;tr++){
 let maxW=1+rand(10),n=60+rand(450),w=[rand(maxW+1)];
 for(let i=1;i<n;i++)w.push(Math.max(0,Math.min(maxW,w[i-1]+rand(3)-1)));
 let val=[];for(let i=0;i<n;i++)if((i===0||w[i-1]>=w[i])&&(i===n-1||w[i+1]>=w[i]))val.push(i);
 let T=new Map(val.map(i=>[i-w[i],i])),S=new Map(val.map(i=>[i+w[i],i]));if(T.size!==val.length||S.size!==val.length)throw Error("injectivity");
 let mS=n+w.at(-1)-w[0]-S.size,mT=n-w.at(-1)+w[0]-T.size,q=w.filter(x=>x>0).length;
 if(mS<0||mT<0||mS+mT!==2*(n-val.length)||mS>q+w.at(-1)-w[0])throw Error("loss ledger");ledger++;
 let b=2*maxW+1+rand(40),F=new Map,prev=new Map;for(let i of val){let j=S.get(i-w[i]+b);if(j===undefined)continue;if(j-i<b-2*maxW||j-i>b||prev.has(j))throw Error("transport");F.set(i,j);prev.set(j,i)}
 let col=new Map;for(let i of val){if(prev.has(i)){let c=col.get(prev.get(i));if(c===undefined)throw Error("order");col.set(i,c)}else col.set(i,rand(3))}
 let L=1+rand(b-2*maxW),m=1+rand(4),a=rand(n);
 if(a+L-1+m*b>=n)continue;
 let goodA=val.filter(i=>a<=i&&i<a+L&&col.get(i)===0),range=[a+m*(b-2*maxW),a+m*b+L-1];
 let leftErrors=L-goodA.length,rightErrors=range[1]-range[0]+1-val.filter(i=>range[0]<=i&&i<=range[1]&&col.get(i)===1).length;
 let dead=new Set,arrival=new Set,visited=new Set;
 for(let i of goodA){let j=i,failed=false;for(let h=0;h<m;h++){
    if(visited.has(j))throw Error("joined independent chains");visited.add(j);let t=j-w[j]+b,next=F.get(j);
    if(next===undefined){if(t<w[0]||t>n-1+w.at(-1)||dead.has(t)||S.has(t))throw Error("bad charge");dead.add(t);failed=true;break}j=next;
   }
   if(!failed){if(j<range[0]||j>range[1]||col.get(j)!==0||arrival.has(j))throw Error("drift");arrival.add(j)}
 }
 if(dead.size>mS||arrival.size>rightErrors||leftErrors+rightErrors+mS<L)throw Error("transport toll");
 transport++;chains+=goodA.length;
}
for(let t=0;t<10000;t++){
 let s=2<<rand(4),a=rand(s-1),b=a+1+rand(s-a-1),N=4+rand(80),w=rand(8),EA=new Set,EB=new Set;
 for(let i=0;i<N;i++){if(rand(8)===0)EA.add(i);if(rand(8)===0)EB.add(i)}
 let E=EA.size+EB.size;
 for(let sign of [0,1]){
  let alpha=sign?s-(b-a):b-a,low=Math.max(0,Math.floor((2*w-alpha)/s)+1),K=N-1-E-sign;
  for(let j=low;j<=K;j++){let ok=false;for(let i=0;i+j+sign<N;i++){
    if(!sign&&!EA.has(i)&&!EB.has(i+j))ok=true;
    if(sign&&!EB.has(i)&&!EA.has(i+j+1))ok=true;
    if(ok)break}if(!ok||alpha+s*j<=2*w)throw Error("compensated gap");weighted++}
 }
}
console.log("exact coordinate loss ledgers",ledger);
console.log("transport window controls",transport,"distinct started chains",chains);
console.log("weighted dense gap checks",weighted);
console.log("PASS");