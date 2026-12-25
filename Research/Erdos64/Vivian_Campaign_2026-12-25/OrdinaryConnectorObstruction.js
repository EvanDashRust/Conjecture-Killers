// Exact arithmetic for N6 residual turns and independent ordinary connector poles.
// The seven connector menu classes are physical length 1 (direct edge) and
// the corrected degree-three internal turn menu +2 (two interface edges).
const fs=require("node:fs"),path=require("node:path");
const raw=JSON.parse(fs.readFileSync(path.join(__dirname,"CorrectedTurnMenus.json"),"utf8"));
const A=[2,3,4,10,11,12],B=[5,6,7,8,9,10,11,12];
const names=["S","T","P7a","P7b","P15a","P15b"];
const C={D:[1],...Object.fromEntries(raw[3].map((m,i)=>[names[i],m.map(x=>x+2)]))};
const M={A,B},sum=(a,b)=>[...new Set(a.flatMap(x=>b.map(y=>x+y)))].sort((a,b)=>a-b),power=x=>x>=4&&!(x&(x-1));
const K=Object.keys(C);let loop=[],two=[],three=[];
for(const c of K)for(const m in M)if(!sum(C[c],M[m]).some(power))loop.push([c,m]);
for(let i=0;i<K.length;i++)for(let j=i;j<K.length;j++)for(let x in M)for(let y in M)if(x<=y){let L=sum(sum(C[K[i]],C[K[j]]),sum(M[x],M[y]));if(!L.some(power))two.push({connectors:[K[i],K[j]],turns:[x,y],lengths:L})}
for(let i=0;i<K.length;i++)for(let j=i;j<K.length;j++)for(let k=j;k<K.length;k++)for(let b=0;b<=3;b++){
 let L=[0];for(let a of [K[i],K[j],K[k]])L=sum(L,C[a]);for(let a=0;a<3;a++)L=sum(L,a<b?B:A);
 if(!L.some(power))three.push({connectors:[K[i],K[j],K[k]],Bturns:b,lengths:L});
}
if(loop.length||two.length!==1||three.length!==1||two[0].connectors.join()!= "S,T"||two[0].turns.join()!=="A,A"||three[0].connectors.join()!=="D,D,D"||three[0].Bturns!==0)throw Error("unexpected exact pattern");
for(let c in C){let a=C[c];if(a.at(-1)-2*a[0]<-2||a.some((x,i)=>i&&x!==a[i-1]+1))throw Error("connector interval hypothesis")}
console.log(JSON.stringify({C,counts:{loop:14,two:84,three:336},loop,two,three},null,2));
