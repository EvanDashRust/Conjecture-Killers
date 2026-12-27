// Pass 284: finite arithmetic/physical controls for normalized ring and duplicate-slot fold.
const A=(x,m)=>{if(!x)throw Error(m)};
let rings=0,folds=0;
for(let k=1;k<=12;k++)for(let t=0;t<=8;t++)for(let rr=0;rr<=2*k;rr++){
 let J=t+rr;if(J>k+1||k+t<3)continue;
 // normalized cap order total may be 2k-rr+interior mass. Ring adds J-k sites.
 let I=20*k;
 A(I+2*k-rr+J-k===I+k+t,"ring order");
 // zero joins identify, one joins add edges, two joins add exactly one bivalent.
 let two=Number(J===k+1),one=J-2*two,zero=k-one-two;
 A(zero>=0&&one>=0&&two<=1&&one+2*two===J,"join allocation");
 rings++;
}
// Endpoint contacts for three branch folds; bare slots have exactly one direct edge;
// nonbare slots may or may not contain one direct edge but have >=1 interior contact.
const types=[{bare:true,dir:1,a:0,b:0},{bare:false,dir:0,a:1,b:1},{bare:false,dir:0,a:1,b:2},{bare:false,dir:0,a:2,b:1},{bare:false,dir:0,a:2,b:2},{bare:false,dir:1,a:1,b:1}];
for(const a of types)for(const b of types)for(const c of types){
 const q=[a,b,c];if(q.filter(x=>x.bare).length>=2)continue;
 const dir=Number(q.some(x=>x.dir)),da=dir+q.reduce((s,x)=>s+x.a,0),db=dir+q.reduce((s,x)=>s+x.b,0);
 A(da>=3&&db>=3,"fold degree after duplicate direct-edge simplification");folds++;
}
console.log(JSON.stringify({ringOrderAndSeamChecks:rings,threeBranchContactControls:folds},null,2));