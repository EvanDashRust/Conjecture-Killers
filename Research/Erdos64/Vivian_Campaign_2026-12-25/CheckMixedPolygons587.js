// Independent arithmetic check for mixed_even_odd_bank.md, no external code.
function check() {
const memo=new Map();
function scheme(r){
 if(memo.has(r))return memo.get(r);
 let i=1,w=1;
 while(w<r+2*i){
  const v=Math.min(w+1,2*r-1), n=2*r;
  // Scan all possible increments in descending order; no monotonicity needed.
  let inc=0;
  for(let u=v;u>=1;--u)if(u*Math.floor(n/(u+v))+Math.min(u,n%(u+v))<r-2*i){inc=u;break;}
  if(!inc){memo.set(r,null);return null;}
  i++;w+=inc;
 }
 const t={a:r-2*i,w};memo.set(r,t);return t;
}
function accepts(m,r){
 const C=Math.floor(3*m/2)+2,l=m-2*r;
 const wide=u=>u>=2*m&&3*u>=(r+9)*C;
 if(3*l<C)return false;
 const s=scheme(r);if(!s)return false;const {a,w}=s;
 let ok=false;
 for(let h=0;2*(h+1)<=a;h++){
 const H=h+1;
 if(m-a+h*(h+1-a)>w+1)continue;
 if(2*m-2*a+1+(h+2)*(h+1)/2-h*(2*a-h-1)/2>w+1)continue;
 if(wide(w+(a-2*H)*l+a*(a-1)/2-H*(H-1))){ok=true;break;}
 }
 if(!ok)return false;
 const A=Math.floor(r/2);
 for(let j=2;j<A/2;j+=2){
 if(m-(j+2)*A+j*j+2*j+2>0)continue;
 if((A-2*(j+1))*l+A*(A-1)-2*(j+1)*j-(m-1)<2*m)continue;
 if(wide(r*(m-r-1)-2*(j+2)*m))return true;
 }
 return false;
}
let pass=0, lowerFailure=null,first,last;
for(let m=2399;m>=100;m--){
 let found=null;
 for(let r=Math.floor(m/5);r<=Math.floor(m/4);r++)if(accepts(m,r)){found=r;break;}
 if(found===null){lowerFailure=m;break;}
 if(m===2399)last={m,r:found};first={m,r:found};pass++;
}
return {pass,first,last,lowerFailure,cached: memo.size};
// Large m analytical proof is separate, not inferred from sampling.
}
console.log(JSON.stringify(check()));
