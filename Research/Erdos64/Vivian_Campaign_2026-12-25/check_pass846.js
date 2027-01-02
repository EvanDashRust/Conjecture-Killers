const assert=x=>{if(!x)throw Error("failed")};const pow=x=>x>=4&&(x&(x-1))===0;
let sequences=0, endpointTests=0, multiplicityTests=0, bills=0;
// Monotone two-rail records, including equal x and/or y but distinct physical price records.
for(let a=1;a<=4;a++)for(let b=1;b<=4;b++){
 const V=[];for(let x=0;x<a;x++)for(let y=0;y<b;y++)for(let p of [1,2,4])V.push({x,y,p});
 function walk(R,start){if(R.length){sequences++;let L=new Set(),Z=new Set(),D=16,M=4;for(let {x,y,p} of R){L.add(x+y-p);Z.add(x+y+p-D);}assert(L.size===R.length&&Z.size===R.length);assert([...L].every(t=>!Z.has(t)));assert(2*R.length<=a+b+4*M);endpointTests++;}
 if(R.length>=5)return;for(let i=start;i<V.length;i++){let t=V[i];if(R.some(r=>t.x<r.x||t.y<r.y||pow(t.x-r.x+t.y-r.y+t.p+r.p)))continue;walk([...R,t],i+1);}}
 walk([],0);
}
// Every multigraph on 2+3 sites, multiplicities 0..2, greedy deletion to a matching.
for(let z=0;z<729;z++){let q=z,E=[];for(let i=0;i<6;i++){let t=q%3;q=Math.floor(q/3);while(t--)E.push([Math.floor(i/3),2+i%3]);}
 const degrees=e=>{let d=Array(5).fill(0);for(let [u,v] of e){d[u]++;d[v]++}return d;};
 let d=degrees(E),m=E.length,h=d.filter(x=>!x).length,ex=2*m-(5-h),del=0;
 while(d.some(x=>x>=2)){let j=E.findIndex(([u,v])=>d[u]>=2||d[v]>=2);E.splice(j,1);del++;d=degrees(E);}
 assert(del<=ex);assert(5-2*E.length<=h+ex);multiplicityTests++;
}
for(let A=1;A<=10;A++)for(let C=1;C<=100;C++){let M=Math.ceil(1000*A*(C+1)),K=1000*(C+1)*(M+1);for(let h=0;h<=3;h++)for(let J=0;J<=10;J++){let W=2,L=1+h+(J+1)*(1+W),m=K*L,z=h+(4*M+2)*J+2*A*m/M;assert(m-z>m/2&&C*(L+z)<m-z);bills++;}}
console.log(JSON.stringify({sequences,endpointTests,multiplicityTests,bills}));