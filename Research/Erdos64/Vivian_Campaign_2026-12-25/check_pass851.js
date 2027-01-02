const assert=x=>{if(!x)throw Error("failed")};let shells=0,rank=0,exit=0;
for(let A=1;A<=20;A++)for(let q=1;q<=20;q++){let sigma=1/q,L=Math.ceil(4*A/sigma)+1,d=100*q;assert(L*(sigma*d-1)>A*d);shells++;}
for(let k=2;k<=200;k++){let vertices=2*k,edges=2*k,components=1,lambda=0;assert(edges-vertices+components===1&&lambda===0);rank++;}
for(let A0=1;A0<=10;A0++)for(let xi=1;xi<=10;xi++)for(let q=1;q<=10;q++){let sigma=1/q,T=Math.floor(8*A0/(sigma*xi))+1,R=100000,d=xi*R,rho=2*A0/xi+2;assert(A0*(R+1)/(T+1)<=sigma*d/4);assert(A0*(R+1)+sigma*d/4+2<=rho*d&&sigma*d/2+1<=sigma*d);exit++;}
console.log(JSON.stringify({shells,rank,exit}));