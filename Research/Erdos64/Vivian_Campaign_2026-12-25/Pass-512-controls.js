// Pass 512: multiscale dirty-ball price charge and top-scale bound.
const assert=(x,m)=>{if(!x)throw Error(m)};
let s=0x34f6411b,rand=n=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s%n};let cases=0;
for(let trial=0;trial<3000;trial++){
 const C=2+rand(25),a=(1+rand(10))/10,B=1+rand(20),L=1+rand(40),Eta=a/(8*L),D=1+rand(100);
 const cutoff=Math.ceil(Math.max(8*(B+D+1)/a,64*C/a,8/a));
 const lam=2*C/(2*C-1),kap=a*Math.log(lam)/32,A=lam/kap;
 let T=cutoff+rand(1000),q=2+rand(30),sum=0,dirtyCharge=0,n=0,cleanSum=0,dirtySum=0;
 for(let i=0;i<q;i++){
  let w=T+rand(10000),E=a*w-B,r=Math.floor(a*w/4),p=L*w,Ej=-Eta*p-D;
  assert(E+Ej+3>r,"near comparable price must stay outside ball");
  assert(r>=8*C && r>=a*w/8,"radius thresholds");
  let b=rand(Math.floor(1.5*r/(4*C))+1),v=Math.pow(lam,Math.max(0,r-2*C*(b+1)));n+=v;sum+=w;
  if(b+1<=r/(4*C)){cleanSum+=w;assert(w<=A*Math.exp(-kap*T)*v*(1+1e-10),"clean weighted bound")}
  else{dirtyCharge+=b;dirtySum+=w;assert(w<=64*C*b/a+1e-5,"dirty weighted bound")}
 }
 assert(sum<=A*n*Math.exp(-kap*T)+64*C*dirtyCharge/a+1e-6*Math.max(1,sum),"mixed weighted high tail");cases++;
}
console.log("Multiscale clean/dirty disjoint-price charge fixtures "+cases+".");
for(let C of [2,3,10,100]){
 const lam=2*C/(2*C-1);
 // In the clean top scale take Pmax large and fixed eta, with b bad sites.
 for(let n of [100,10000,1000000])for(let b of [2,10,40])for(let eta of [.001,.01,.1]){
  let p=10000,Ce=20,beta=Math.ceil(eta*p+Ce),limit=beta+2*C*(b+1)+Math.log(n)/Math.log(lam);
  let E=Math.floor(limit)+1,r=E-beta;if(r>2*C*(b+1))assert(Math.pow(lam,r-2*C*(b+1))>n,"top-scale surplus cap");
 }
}
console.log("Top-scale signed-excess fixtures 108.");
