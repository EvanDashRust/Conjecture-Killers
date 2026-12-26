function run(){
function profiles(d1,d2,e){
 let p=d1-e,q=d2-e,out=[];
 for(let a=1;a<p;a++)for(let b=1;b<q;b++)for(let delta=-1;delta<=1;delta++)for(let alpha=0;alpha<=2;alpha++){
  let beta=2-alpha;if(alpha<-2*delta||beta<2*delta)continue;
  let ok=true,cuts=[];
  for(let x=0;x<2;x++)for(let y=0;y<2;y++){
    // color 0=A,1=B; a,b are neighbor counts in A.
    let pA=(x===0?a:0)+(y===0?b:0),pB=(x===1?p-a:0)+(y===1?q-b:0);
    let crossU=(x===0?p-a:a)+(e&&x!==y?1:0),crossV=(y===0?q-b:b)+(e&&x!==y?1:0);
    let DA=alpha+pA+(x===0?Math.max(3-crossU,0):0)+(y===0?Math.max(3-crossV,0):0);
    let DB=beta+pB+(x===1?Math.max(3-crossU,0):0)+(y===1?Math.max(3-crossV,0):0);
    let D=delta+(x?1:-1)+(y?1:-1);
    let lowerA=4-2*D,lowerB=4+2*D;
    if(DA<lowerA||DB<lowerB||(DA===lowerA&&((x===1&&crossU<2)||(y===1&&crossV<2)))||(DB===lowerB&&((x===0&&crossU<2)||(y===0&&crossV<2))))ok=false;
    cuts.push({x,y,DA,DB,lowerA,lowerB});
  }
  if(ok)out.push({a,pB:p-a,b,qB:q-b,delta,alpha,beta,cuts})
 }
 return out
}
let cubic=[];for(let e=0;e<=1;e++)for(let d=4;d<=11;d++){let p=profiles(3,d,e);cubic.push({e,d,count:p.length,profiles:d<=10?p:[]})}
let high=[];for(let d=4;d<=10;d++)for(let f=d;f<=10;f++){let p=profiles(d,f,0);high.push({d,f,count:p.length,profiles:d+f<=13?p:[]})}
return {cubic,high};
}
if(typeof module!=="undefined")module.exports=run;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));