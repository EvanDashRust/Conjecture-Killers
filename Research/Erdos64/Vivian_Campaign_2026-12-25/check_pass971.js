// Pass 971: exact connector interval obstruction and packing controls.
const A=(b,m)=>{if(!b)throw Error(m)};
let arithmetic=0,dyadic=0,packing=0,tubes=0;
function atLeastPower(l){let p=1;while(p<l)p*=2;return p}
for(let a=1;a<=32;a++)for(let b=a;b<=64;b++)for(let c=1;c<=32;c++)for(let d=c;d<=64;d++){
 let S=b-2*a+d-2*c;
 for(let q of [1,2,Math.max(1,S),Math.max(1,S+1)]){
  let L=a+c+q,U=b+d+q;
  if(q<=S){let power=atLeastPower(L);A(power<=U,"dyadic interval");let x=Math.max(a,power-q-d),y=power-q-x;A(x<=b&&y>=c&&y<=d,"integer compatible prices");dyadic++}
  arithmetic++;
 }
}
// Rail with attachable leaves at absolute coordinates, each chosen mark has metric pair separation >=L.
// Enumerate all marked subsets on an artificial 12-site path (including unit leaves).
const n=12;
for(let mask=0;mask<1<<n;mask++)for(let L=3;L<=10;L++){
 let chosen=Array.from({length:n},(_,i)=>i).filter(i=>mask>>i&1);
 if(chosen.some((x,i)=>i>0&&x-chosen[i-1]+2<L))continue;
 for(let q=1;q<=Math.floor((L-1)/2);q++){
  // All selected unit leaves lie in this q-tube. Project onto the rail.
  let delta=L-2*q;A(delta>0,"positive separation");
  A(chosen.length<=1+Math.floor((n-1)/delta),"tube packing");tubes++;
 }
 let direct=chosen.filter((x,i)=>i===0||x-chosen[i-1]>=L);
 if(chosen.every((x,i)=>i===0||x-chosen[i-1]>=L)){A(direct.length<=1+Math.floor((n-1)/L),"direct path packing");packing++}
}
console.log(JSON.stringify({arithmetic,dyadic,packing,tubes}));
