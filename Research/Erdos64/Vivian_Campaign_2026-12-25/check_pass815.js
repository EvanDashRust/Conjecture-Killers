// Pass 815 exact arithmetic control of three-coordinate fractional subset rounding.
// Abstract pole prices and orders only: they are not asserted realizable dyadic-free blocks.
let seed=815;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function ok(x,s){if(!x)throw Error(s)}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a||1n}
function q(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),lt=(a,b)=>a[0]*b[1]<b[0]*a[1],eq=(a,b)=>a[0]*b[1]===b[0]*a[1];
const Z=q(0),O=q(1);
function direction(cols){
 let A=Array.from({length:3},(_,j)=>cols.map(c=>q(c[j]))),piv=[],row=0;
 for(let j=0;j<4&&row<3;j++){let i=A.findIndex((r,i)=>i>=row&&r[j][0]!==0n);if(i<0)continue;[A[i],A[row]]=[A[row],A[i]];let e=A[row][j];A[row]=A[row].map(x=>div(x,e));for(let k=0;k<3;k++)if(k!==row){let m=A[k][j];A[k]=A[k].map((x,c)=>sub(x,mul(m,A[row][c])))}piv.push(j);row++;}
 let free=[0,1,2,3].find(j=>!piv.includes(j)),h=Array(4).fill(Z);h[free]=O;
 for(let i=0;i<piv.length;i++)h[piv[i]]=neg(A[i][free]);
 for(let j=0;j<3;j++)ok(eq(cols.reduce((s,c,i)=>add(s,mul(q(c[j]),h[i])),Z),Z),"nonzero kernel coordinate");
 return h;
}
let totals={tests:0,blocks:0,roundingMoves:0,roundedFractionals:0,strictReplacementTests:0,abstractInteriorIntervalTests:0};
for(let trial=0;trial<80;trial++){
 let k=800+rng(700),cols=[],sum=[0,0,0],maxD=0;
 for(let i=0;i<k;i++){let d=1+rng(7),p=2*d+3+rng(7),w=p+1+rng(9);let c=[d+1,p+1,w];cols.push(c);for(let j=0;j<3;j++)sum[j]+=c[j];maxD=Math.max(maxD,d+1);}
 let f=Math.floor(k*(35+rng(45))/100),d=sum[0]-f-1,p=sum[1]-f-1,w=sum[2]-f;
 let extra=Math.floor(Math.min(f/4,f*(p-d)/(8*(p+f+1)),f*(w-d-1)/(8*(w+f))));
 ok(extra>0&&extra<f,"target slack");let t=q(d+extra+1,d+f+1),x=Array(k).fill(t),fractional=Array.from({length:k},(_,i)=>i);
 while(fractional.length>3){
  let inds=fractional.splice(0,4),h=direction(inds.map(i=>cols[i])),step=null;
  for(let j=0;j<4;j++)if(h[j][0]!==0n){let z=lt(Z,h[j])?div(sub(O,x[inds[j]]),h[j]):div(neg(x[inds[j]]),h[j]);ok(lt(Z,z),"positive step");if(step===null||lt(z,step))step=z}
  for(let j=0;j<4;j++){let i=inds[j];x[i]=add(x[i],mul(step,h[j]));ok(!lt(x[i],Z)&&!lt(O,x[i]),"outside unit box");if(!eq(x[i],Z)&&!eq(x[i],O))fractional.push(i);}
  totals.roundingMoves++;
 }
 let sums=[Z,Z,Z],ints=[0,0,0],count=0;
 for(let i=0;i<k;i++){for(let j=0;j<3;j++)sums[j]=add(sums[j],mul(x[i],q(cols[i][j])));if(eq(x[i],O)){count++;for(let j=0;j<3;j++)ints[j]+=cols[i][j];}}
 for(let j=0;j<3;j++){ok(eq(sums[j],mul(t,q(sum[j]))),"fractional exact total");ok(!lt(sums[j],q(ints[j])),"rounding exceeds target");}
 ok(count>1,"real replacement chain size");ok(ints[0]-1>=d+extra-3*maxD,"first-coordinate rounding loss");
 ok(ints[1]-1<p&&ints[2]<w,"strict max and order target slack");
 if(ints[0]-1>=d){totals.strictReplacementTests++;if(ints[0]-1>=d+1&&ints[1]-1<=p-1)totals.abstractInteriorIntervalTests++;}
 totals.tests++;totals.blocks+=k;totals.roundedFractionals+=fractional.length;
}
console.log(JSON.stringify(totals));