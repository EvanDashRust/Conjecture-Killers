// Pass 224: literal checks of affine constant-weight spaces and four-block kernels.
function pop(x){return x.toString(2).replace(/0/g,"").length;}
function spaces(d){
 const n=1<<d,all=new Set(["0"]),todo=[[0]];
 for(let i=0;i<todo.length;i++){let s=todo[i],set=new Set(s);for(let v=1;v<n;v++)if(!set.has(v)){
 let t=[...s,...s.map(x=>x^v)].sort((a,b)=>a-b),k=t.join(",");if(!all.has(k)){all.add(k);todo.push(t);}
 }}return todo;
}
function rank(A){let b=[];for(let x of A){for(let y of b)x=Math.min(x,x^y);if(x){b.push(x);b.sort((a,b)=>b-a);}}return b.length;}
function audit(){
 const d=5,n=1<<d,all=spaces(d),out={subspaces:all.length,cosets:0,allEdgeMaxRank:0,edgePlanes:0,halfDenseRank4:0,badFalseHull:0,uniquePlanes:0,kernelCounts:[],anticodes:[]};
 const edge=x=>{let w=pop(x);return w+(w&1)===2;};
 for(const K of all){
  let unseen=new Set(Array.from({length:n},(_,i)=>i)),planes=0,r=Math.log2(K.length);
  while(unseen.size){let v=unseen.values().next().value,A=K.map(x=>x^v);for(let x of A)unseen.delete(x);out.cosets++;
   let yes=A.filter(edge),no=A.filter(x=>!edge(x));
   if(yes.length===A.length){out.allEdgeMaxRank=Math.max(out.allEdgeMaxRank,r);if(r===2){out.edgePlanes++;planes++;}}
   if(r===4&&yes.length>=8){out.halfDenseRank4++;if(rank(no.map(x=>x^no[0]))!==4)out.badFalseHull++;}
  }
  if(r===2&&planes){if(planes!==1)throw Error("nonunique rectangle");out.uniquePlanes++;}
 }
 if(out.allEdgeMaxRank!==2||out.badFalseHull)throw Error("affine claims");
 for(let d=3;d<=10;d++){
  let count=0,compatible=0;
  for(let a=0;a<=2;a++)for(let b=a;b<=2;b++)for(let c=b;c<=2;c++)for(let e=c;e<=2;e++){
   count++;if([a,b,c,e].reduce((s,r)=>s+(2**(d-r)-1),0)===2*(2**d-1))compatible++;
  }out.kernelCounts.push({d,count,compatibleBeforeIntersectionTest:compatible});
 }
 for(let d=6;d<=8;d++){let candidates=0,after=0;function visit(a,l){if(a.length===5){const z=a.reduce((s,r)=>s+2**(-r),0),e=a.reduce((s,r)=>s+Math.min(1-2**(-r),r*(r+1)/2/2**r),0);if(z<2+3*2**(-d)||e<2*(1-2**(-d))||a.slice(0,4).reduce((s,r)=>s+r,0)<d)return;candidates++;const zeros=a.filter(r=>r===0).length;if(zeros>=3)return;if(zeros===2&&a.slice(2).some(r=>r<d-2))return;if(zeros===1&&a[1]+a[2]<d-2)return;after++;return;}for(let r=l;r<=d;r++)visit([...a,r],r);}visit([],0);out.anticodes.push({d,candidates,afterKernelIntersection:after});if(after)throw Error('rank profile');}
 return out;
}
if(typeof module!=="undefined"&&module.exports)console.log(JSON.stringify(audit(),null,2));