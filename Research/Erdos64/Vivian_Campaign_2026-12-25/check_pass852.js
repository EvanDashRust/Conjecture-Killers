const assert=x=>{if(!x)throw Error("failed")};let bills=0, bridge=0, interval=0;
for(let C=1;C<=30;C++)for(let b=0;b<=30;b++)for(let g=0;g<=(C+2)*(b+1);g++){
 let t=b+1,k=g+t+b+2,c=k+2*C*(b+1),d=C*g+c;
 assert(c<=g+(2*C+2)*(b+1)+1);assert(d<=(C+4)**2*(b+1));bills++;
}
// binary words of bridges 1, blocks 0. Adjacent bridge pair requires charged internal site.
for(let n=1;n<=16;n++)for(let mask=0;mask<(1<<n);mask++){let k=0,h=0,s=0;for(let i=0;i<n;i++){if(mask>>i&1){k++;if(i>0&&(mask>>(i-1)&1))s++;}else h++;}assert(k<=h+1+s);bridge++;}
function sums(A,B){let R=new Set();for(let a of A)for(let b of B)R.add(a+b);return [...R].sort((a,b)=>a-b)}
for(let w=1;w<=8;w++)for(let mask=1;mask<256;mask++){let X=[];for(let i=0;i<8;i++)if(mask>>i&1)X.push(i+1);if(X.some((x,i)=>i>0&&x-X[i-1]>w+1))continue;
 let B=Array.from({length:w+1},(_,i)=>100+i),R=sums(X,B);assert(R.length===R.at(-1)-R[0]+1&&R[0]===100+X[0]&&R.at(-1)===100+w+X.at(-1));interval++;}
console.log(JSON.stringify({bills,bridge,interval}));