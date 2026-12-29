// Pass439VariableRailControl.js
// Finite arithmetic controls only. No proposed graph proof or census.
const assert=(x,m)=>{if(!x)throw Error(m)};
let state=0x439c0de;function rnd(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n}
const power=x=>x>=4&&(x&(x-1))===0;
let result={regularScales:0,targetCellTests:0,congruenceTests:0,intervalSelections:0,imageWords:0,imageCollisions:0,imagePaddingTests:0,binTests:0};
for(let e=16;e<=24;e++)for(let k=0;k<=6;k++){
 let D=2**e,rho=2**(-k),b=Math.ceil(Math.log2(1024/rho));if(e<b)continue;
 let S=D/2**b,W=Math.floor(rho*D/16384)-1;if(W<1)continue;
 let Q=D-W,Nc=16*D/S,offset=Math.floor(Q/S)-1,p=Math.ceil(rho*D),bound=p*(1/64-1/1024);
 assert(S<=rho*D/1024&&2*W+3*S<=5*rho*D/1024,"scale constants");
 assert((offset-1)*S>=D/4,"middle children too small");
 assert(bound>2*W+3*S,"insufficient change width");
 for(let j=0;j<100;j++){
  let u=rnd(14*D/S),v=u+offset;
  assert(v>u&&v<Nc,"translated target outside parent");
  let Fi=u*S+rnd(S),Fj=v*S+rnd(S),d=Fj-Fi;
  assert(Q-3*S<d&&d<=Q,"wrong pair displacement");
  result.targetCellTests++;
  let a=1+rnd(17),base=d-W+rnd(2*W+1); // move c within [-W,W] to correct congruence if possible
  let fixed=base+((D-base)%a+a)%a;
  if(fixed<=d+W){
   assert(fixed<=D&&fixed>=D-2*W-3*S,"correction outside target window");
   let t=(D-fixed)/a;
   assert(Number.isInteger(t)&&t>=0&&t<=bound,"congruence or switch budget");result.congruenceTests++;
  }
 }
 result.regularScales++;
}
for(let trial=0;trial<3000;trial++){
 let D=4+rnd(80),L=5+rnd(200),m=1+rnd(L),A=[];for(let j=0;j<m;j++)A.push([j,j+1+rnd(2*D)]);
 let kept=[],end=-1;
 for(let x of A)if(x[0]>end){kept.push(x);end=x[1]}
 assert(kept.length*(2*D+1)>=m,"disjoint selection loses too many left starts");
 result.intervalSelections++;
}
for(let K of [1,2,4,8,16])for(let r=2;r<=7;r++){
 let vals=[];for(let p=1;p<=K;p*=2)vals.push(p);vals.push(0);
 function run(A){
  if(A.length<r){for(let p of vals)run(A.concat(p));return}
  let images=new Map(),spans=[],s=0;
  for(let i=0;i<r;i++)if(A[i]){
   s++;for(let sign of [1,-1]){
    let x=sign===1?i+A[i]:i-A[i]+4*K;
    for(let [j,k] of images.get(x)||[]){
     assert(j!==i,"self image collision");
     let Dp=Math.abs(i-j)+A[i]+A[j];
     assert(power(Dp)&&Dp<=4*K&&Math.abs(i-j)<=4*K,"wrong physical collision");
     spans.push([Math.min(i,j),Math.max(i,j)]);result.imageCollisions++;
    }if(!images.has(x))images.set(x,[]);images.get(x).push([i,sign]);
   }
  }
  spans.sort((a,b)=>a[1]-b[1]);let C=[],end=-1;for(let v of spans)if(v[0]>end){C.push(v);end=v[1]}
  let survived=[];for(let i=0;i<r;i++)if(A[i]&&!C.some(([a,b])=>a-4*K<=i&&i<=b+4*K))survived.push(i);
  let I=survived.flatMap(i=>[i+A[i],i-A[i]+4*K]);assert(new Set(I).size===I.length,"padding missed a collision");
  assert(s<=(r/2)+2*K+(12*K+1)*C.length,"image density bound");result.imagePaddingTests++;result.imageWords++;
 }run([])
}
for(let trial=0;trial<3000;trial++){
 let span=5+rnd(50),cnt=rnd(span+1),A=Array.from({length:cnt},(_,i)=>i);
 let pairs=Math.floor(A.length/2);assert(2*pairs>=cnt-1,"bin pairing");
 // Independent menus of enough excess: sum signed cost plus short rail.
 let T=8+rnd(200),d=1+rnd(Math.max(1,Math.floor(T/4))),lo=2+rnd(50),lo2=2+rnd(50),hi=2*lo+Math.ceil(T/2),hi2=2*lo2+Math.ceil(T/2);
 let L=lo+lo2+d,U=hi+hi2+d,dp=1;while(dp<L)dp*=2;assert(dp>=4&&dp<=U,"negative signed price does not hit");result.binTests++;
}
result.variableStepTests=0;
for(let trial=0;trial<4000;trial++){
 let B=1+rnd(8),n=8+rnd(100),H=Array(B+1).fill(0),seq=Array.from({length:n},()=>1+rnd(B));for(let a of seq)H[a]++;
 let a=H.indexOf(Math.max(...H)),width=a*H[a];assert(a>=1&&width>=n/B,"variable change width");
 let Q=1;for(let i=2;i<=B;i++){let g=Q,b=i;while(b){let t=g%b;g=b;b=t}Q=Q*i/g}
 assert(Q%a===0,"step fails common modulus");
 let base=1+rnd(100),goal=base+Math.floor(width/Q)*Q;
 assert((goal-base)%a===0&&(goal-base)/a<=H[a],"variable step residue");
 result.variableStepTests++;
}
result.status="passed";result.scope="Variable correction regular-child inequalities and residues; disjoint interval count; exhaustive small two-image words; signed bin arithmetic. Not physical-global verification.";
if(typeof console!=="undefined")console.log(JSON.stringify(result,null,2));result;
