// Pass 223: exhaustive shadow clique cover test with row size at most 3.
function run(n){
 const ps=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)ps.push([a,b]);
 const all=(1<<ps.length)-1,rows=[];
 for(let S=1;S<1<<n;S++){let vs=[...Array(n).keys()].filter(i=>S>>i&1);if(vs.length<2||vs.length>3)continue;let mask=0;for(let i=0;i<ps.length;i++)if((S>>ps[i][0]&1)&&(S>>ps[i][1]&1))mask|=1<<i;rows.push({vs,mask});}
 let covers=0,no8=0,examples=[],literal=0;
 function check(R){
  const rowOf=new Map();for(let i=0;i<R.length;i++)for(let j=0;j<ps.length;j++)if(R[i].mask>>j&1)rowOf.set(ps[j].join(","),i);
  const row=(a,b)=>rowOf.get([Math.min(a,b),Math.max(a,b)].join(","));
  let eight=false;for(let a=0;a<n;a++)for(let b=0;b<n;b++)if(b!==a)for(let c=0;c<n;c++)if(c!==a&&c!==b)for(let d=0;d<n;d++)if(d!==a&&d!==b&&d!==c){
   literal++;if(new Set([row(a,b),row(b,c),row(c,d),row(d,a)]).size===4)eight=true;
  }
  covers++;if(!eight){no8++;examples.push(R.map(r=>r.vs));}
 }
 function go(mask,R){if(mask===all){check(R);return;}const left=all&~mask;const bit=left&-left;for(const r of rows)if((r.mask&bit)&&!(r.mask&mask))go(mask|r.mask,[...R,r]);}
 go(0,[]);return {n,covers,no8,literal,examples};
}
function audit(){
 const a=run(4),b=run(5);
 if(a.no8===0||b.no8!==0)throw Error("shadow claim");
 // Deficit arithmetic in the two-deletion/further low-degree-deletion applications.
 let checked=0;for(let size=20;size<=100;size++)for(let a=1;a<size;a++){let b=size-a;for(let dA=0;dA<=8;dA++)for(let dB=0;dB<=8-dA;dB++){
  if(dB<2*(b-a)+2||dA<2*(a-b)+2)continue;
  if(Math.min(a,b)<6)throw Error("too few columns");
  if(dA+dB<8&&(dB>=2*(b-a)+4&&dA>=2*(a-b)+4))throw Error("bad deficit");
  checked++;
 }}
 return {shadow4:a,shadow5:b,deficitCases:checked};
}
if(typeof module!=="undefined"&&module.exports)console.log(JSON.stringify(audit(),null,2));