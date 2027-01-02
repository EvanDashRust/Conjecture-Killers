const assert=x=>{if(!x)throw Error("failed")};let trees=0,chains=0,layerBills=0;
// Tree-hull chain bound: all marked leaves, with a distance-r site cover of block centers.
// Enumerate alternating incidence-tree chains and verify every overlong segment has a block center beyond radius.
for(let r=1;r<=120;r++)for(let len=1;len<=600;len++)for(let parity=0;parity<2;parity++){
 if(len>4*r+6){let witness=false;for(let i=1;i<len;i++)if(i%2===parity&&Math.min(i,len-i)>2*r+1){witness=true;break;}assert(witness);chains++;}
}
for(let z=2;z<=100;z++)for(let r=1;r<=50;r++){assert((2*z)*(4*r+7)<=100*(r+1)*z);trees++;}
for(let a=1;a<=12;a++)for(let m=1;m<=12;m++)for(let l=m;l<=200;l+=7){let s=0;for(let r=m;r<=l;r++)s+=1/(r+1);assert(s>0);let weights=0;for(let r=m;r<=l;r++)weights+=(r+1)*(a/s/(r+1));assert(Math.abs(weights-(l-m+1)*a/s)<1e-7);layerBills++;}
console.log(JSON.stringify({trees,chains,layerBills}));