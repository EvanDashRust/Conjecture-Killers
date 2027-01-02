const assert=x=>{if(!x)throw Error("failed")};let bounds=0,pure=0,bridges=0,guard=0;
for(let K=2;K<=8;K++){let L=4**(K-1);for(let b=1;b<=100;b++)assert(L*b>=b);bounds++;}
for(let k=2;k<=6;k++){
 let edges=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)edges.push([i,j]);
 for(let mask=0;mask<(1<<edges.length);mask++){
   let seen=new Set([0]);let ch=true;while(ch){ch=false;for(let i=0;i<edges.length;i++)if(mask>>i&1){let [a,b]=edges[i];if(seen.has(a)&&!seen.has(b)){seen.add(b);ch=true;}if(seen.has(b)&&!seen.has(a)){seen.add(a);ch=true;}}}
   let allCuts=true;for(let c=1;c<(1<<(k-1));c++){if(!edges.some(([a,b],i)=>(mask>>i&1)&&((c>>a&1)!==(c>>b&1)))){allCuts=false;break;}}
   assert((seen.size===k)===allCuts);if(allCuts)for(let j=0;j<k;j++)assert(edges.some(([a,b],i)=>(mask>>i&1)&&(a===j||b===j)));pure++;
 }
}
for(let C=1;C<=80;C++)for(let b=0;b<20;b++)for(let t=0;t<=b+1;t++){let A=(2*C+3)*(b+1),g=A/2,fix=g+(2*C+2)*(b+1)+1,d=C*g+fix;assert(d<=(C+4)**2*(b+1));bridges++;}
for(let inv=2;inv<=30;inv++)for(let C=1;C<=100;C++)for(let b=0;b<20;b++){let kap=1/inv,c0=(2*C+3)*(b+1),dgood=c0/kap,g=0,d=dgood+g+c0;assert(d<=(1+inv)*(2*C+3)*(b+1)+1e-8);guard++;}
console.log(JSON.stringify({bounds,pure,bridges,guard}));