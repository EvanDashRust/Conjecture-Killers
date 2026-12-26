function auditPowerTwoMenu(){const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);let tests=0,fail=[],rows=[];for(let P of [[1,5],[3,7,11],[2,10,18],[5,9,17],[3,11,15],[1,3,5],[4,12,20,28],[3,7,19]]){let a=P[0],g=P.slice(1).reduce((d,p)=>gcd(d,p-a),0),T=P.map(p=>(p-a)/g),M=T.at(-1),S=new Set([0]),first=-1;
for(let k=1;k<=80;k++){let U=new Set;for(let r of S)for(let t of T)U.add(r+t);S=U;let C=8*M*M;for(let i=C;i<=k*M-C;i++){tests++;if(!S.has(i))fail.push({P,k,i})}if(first<0&&k*M>=2*C)first=k}rows.push({P,g,M,first})}
return{tests,fail,rows};}
console.log(JSON.stringify(auditPowerTwoMenu(),null,2));