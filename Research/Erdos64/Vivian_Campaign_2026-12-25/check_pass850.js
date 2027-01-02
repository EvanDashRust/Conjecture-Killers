const assert=x=>{if(!x)throw Error("failed")};let weighted=0,hull=0,hub=0;
for(let M=1;M<=100;M++)for(let K=2;K<=80;K++){
 let H=0;for(let r=M;r<=K*M;r++)H+=1/(r+1);assert(H>=Math.log(K/2)-1e-8);weighted++;
}
for(let M=1;M<=10;M++)for(let K=2;K<=15;K++)for(let t=1;t<=20;t++){
 let V=1000+t*100,B=t,r=K*M,bound=300*(r+1)*(B+1),H=0;for(let i=M;i<=K*M;i++)H+=1/(i+1);let sph=V/((r+1)*H);assert(300*(r+1)*(B+sph+1)<=bound+300*V/H+1e-7);hull++;
}
for(let C=1;C<=10;C++)for(let A=1;A<=20;A++){let gamma=1/(8*A),m=1e9,Avol=A*m,c=1,remaining=c*m-2*gamma*Avol;assert(remaining>0.5*m&&C>0);hub++;}
console.log(JSON.stringify({weighted,hull,hub}));