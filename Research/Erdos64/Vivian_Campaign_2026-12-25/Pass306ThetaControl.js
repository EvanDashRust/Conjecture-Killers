// Odd-core theta bound, conditional circumference checks, and necessity control.
function run(){
 const odd=x=>{while(x%2===0)x/=2;return x};
 const K=B=>4*B*(B+1);
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let count={thetaTriples:0,boundedCores:0,largeEqualCases:0,oneEdgeLarge:0,fanAlgebraCases:0,largeFanCases:0,equalArmControls:0};
 function theta(a,b,c){
  let x=a+b,y=a+c,z=b+c,B=Math.max(odd(x),odd(y),odd(z)),M=Math.max(x,y,z);
  count.thetaTriples++;if(B<=15)count.boundedCores++;
  if(M>a*K(B)){assert(a===b||a===c,"theta inequality");count.largeEqualCases++;
    if(a===1&&b!==1&&c!==1)count.oneEdgeLarge++}
 }
 for(let a=1;a<=14;a++)for(let b=1;b<=140;b++)for(let c=1;c<=140;c++)theta(a,b,c);
 // Sample three cycle prices directly from bounded odd-core rays and solve
 // for theta arms, allowing enormous ratios between long and short arms.
 let s=0x30664;const rnd=n=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s%n};
 for(let t=0;t<200000;t++){
  let B=1+2*rnd(20),r=()=> (1+2*rnd((B+1)/2))*2**rnd(35);
  let p=r(),q=r(),r0=r(),a=(p+q-r0)/2,b=(p+r0-q)/2,c=(q+r0-p)/2;
  if(a>0&&b>0&&c>0&&Number.isInteger(a)&&Number.isInteger(b)&&Number.isInteger(c))theta(a,b,c);
 }
 for(let a=2;a<=15;a++)for(let j=4;j<=35;j++){let b=2**j-a;theta(a,a,b);assert(odd(a+b)===1,"equal arm control");count.equalArmControls++}
 // Algebra on a C-tripod. C=alpha+beta+gamma, fan legs 1,p,q.
 // If all six relevant theta cycles have odd cores bounded by B,
 // either C satisfies the claimed bound or the detour yields C+2.
 function fan(alpha,beta,gamma,p,q){
  let C=alpha+beta+gamma;
  let lengths=[1+p+alpha,1+q+beta,p+q+alpha+beta,1+p+beta+gamma,1+q+alpha+gamma,p+q+gamma,C];
  let B=Math.max(...lengths.map(odd));
  count.fanAlgebraCases++;
  let d1=1+p-alpha,d2=1+q-beta,d3=p+q-alpha-beta;assert(d3===d1+d2-2,"detour relation");assert(d1||d2||d3,"nonzero detour");assert(lengths.slice(0,3).every(x=>x<=K(B)),"one-edge theta cap");assert(Math.max(Math.abs(d1),Math.abs(d2),Math.abs(d3))<=K(B),"detour cap");if(C>(B+1)*K(B))count.largeFanCases++;assert(C<=(B+1)*K(B),"fan global bound");
 }
 for(let t=0;t<150000;t++)fan(1+rnd(100),1+rnd(100),1+rnd(1500000),1+rnd(100),1+rnd(100));
 // Construct near-extreme fans with a long original cycle and a detour
 // C+2; the bounded odd-core cap necessarily fails.
 for(let j=7;j<=30;j++)for(let a=1;a<=4;a++)for(let b=1;b<=4;b++){
  fan(a,b,2**j-a-b,1+a,1+b);
 }
 return count;
}
console.log(JSON.stringify(run()));
