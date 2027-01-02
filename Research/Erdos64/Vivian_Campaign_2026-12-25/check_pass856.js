const assert=x=>{if(!x)throw Error("failed")};let triangle=0,tree=0,loss=0;
for(let r=1;r<=20;r++)for(let a=2;a<=50;a++)for(let b=2;b<=50;b++)for(let A=1;A<a;A++){let B=(b+1)>>1;if(B>=b)continue;let c=r*b-B-a+A;if(c<0)continue;assert(A+B+c<=a+r*b);triangle++;}
for(let r=1;r<=20;r++)for(let k=2;k<=20;k++)for(let t=1;t<=40;t++){let chain=Array(k-1).fill(t),D=r*chain.reduce((a,b)=>a+b,0);assert(r*D<=r*r*(k-1)*t);tree++;}
for(let R=1;R<=20;R++)for(let gammaN=1;gammaN<=10;gammaN++)for(let d=1;d<=100;d++){let gamma=gammaN/10,p=R*d,eps=gamma/(2*R);assert(Math.abs(gamma*d-eps*p-gamma*d/2)<1e-8);loss++;}
console.log(JSON.stringify({triangle,tree,loss}));