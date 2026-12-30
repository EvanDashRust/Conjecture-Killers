{
// Gap compression for finite near-power ticket tests.
let seed=0xa92de99,rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
const pow=(x,t=2)=>x>=(1n<<BigInt(t))&&(x&(x-1n))===0n;
let eq=0,dy=0;
for(let trial=0;trial<6000;trial++){
 let n=2+rand(10),ex=Array.from({length:n},()=>rand(1200));
 if(trial%4===0)ex[1]=ex[0]+1;if(trial%7===0)ex[0]=0;
 let q=40,K=60,H=Math.ceil(Math.log2(q+K+2)),T=2*H+2,E=[...new Set([0,...ex])].sort((a,b)=>a-b),mapped=new Map([[0,0]]);for(let i=1;i<E.length;i++)mapped.set(E[i],mapped.get(E[i-1])+Math.min(T,E[i]-E[i-1]));
 let co=Array.from({length:n},()=>rand(5)-2),c=rand(2*K+1)-K;
 if(trial%5===0){co.fill(0);co[0]=1;c=0}
 if(trial%7===0){co.fill(0);co[0]=1;co[1]=-1;c=0}
 let val=(map)=>co.reduce((s,k,i)=>s+BigInt(k)*(1n<<BigInt(map(ex[i]))),BigInt(c));
 let a=val(x=>x),b=val(x=>mapped.get(x));if((a===0n)!==(b===0n)||(a<0n)!==(b<0n))throw Error("equality/sign compression");
 for(let e of [0,1,2])if(pow(a,e)!==pow(b,e))throw Error("power compression");eq++;if(pow(a))dy++;
}
console.log("Gap compression: "+eq+" mixed signed/equality/power checks; "+dy+" true dyadic expressions.");
for(let P of [8,16,24,40,100]){let old=2n*3n**BigInt(4*P*P+1),now=2n*3n**BigInt(P-1);console.log("Core P="+P+" old digits="+old.toString().length+" new bound="+now);}
for(let C of [6,7,8,10,11,20])console.log("Restored band C="+C+" bound="+4n*3n**BigInt(C+1));

}
{
function decide(n, build, maxStates=1000000){
 let expr=[],keys=new Map();
 function E(indices,c,threshold=2){indices=indices.slice().sort((a,b)=>a-b);let k=JSON.stringify([indices,c,threshold]);if(keys.has(k))return keys.get(k);let id=expr.length;expr.push({indices,c,threshold});keys.set(k,id);return id}
 let pred=build(E),init=[0,...expr.map(x=>3*x.c)],queue=[init],seen=new Map([[init.join(","),0]]),preds=[[-1,0]],sol=null;
 for(let t=0;t<queue.length;t++){
  let s=queue[t],pos=s[0];
  if(s.slice(1).every(x=>x<3)&&pred(i=>s[i+1]===1)){sol=t;break}
  if(queue.length>maxStates)return {status:"incomplete",states:queue.length,expressions:expr.length};
  for(let bits=0;bits<(1<<n);bits++){
   let v=[Math.min(2,pos+1)];
   for(let i=0;i<expr.length;i++){
    let e=expr[i],state=s[i+1]%3,carry=Math.floor(s[i+1]/3),z=carry;for(let j of e.indices)z+=(bits>>j)&1;
    let d=z%2;if(d){state=state===0&&pos>=e.threshold?1:2}v.push(3*Math.floor(z/2)+state)
   }
   let key=v.join(",");if(!seen.has(key)){seen.set(key,queue.length);preds.push([t,bits]);queue.push(v)}
  }
 }
 if(sol===null)return {status:"unsat",states:queue.length,expressions:expr.length};
 let digits=[];for(let i=sol;preds[i][0]>=0;i=preds[i][0])digits.push(preds[i][1]);digits.reverse();let vals=Array(n).fill(0n);
 for(let i=0;i<digits.length;i++)for(let j=0;j<n;j++)if(digits[i]>>j&1)vals[j]|=1n<<BigInt(i);
 function value(id){const e=expr[id];let v=BigInt(e.c);for(let i of e.indices)v+=vals[i];return v>=(1n<<BigInt(e.threshold))&&(v&(v-1n))===0n}
 if(!pred(value))throw Error("witness replay failed");
 return {status:"sat",states:queue.length,expressions:expr.length,values:vals.map(String),digits:digits.length}
}
console.log("Two consecutive dyadic powers: "+JSON.stringify(decide(1,E=>{let a=E([0],0),b=E([0],1);return t=>t(a)&&t(b)})));
console.log("Pair sum positive and middle-shift excluded: "+JSON.stringify(decide(2,E=>{let a=E([0],2,1),b=E([1],2,1),p=E([0,1],4),q=E([0,1],6);return t=>t(a)&&t(b)&&t(p)&&!t(q)})));
for(let n of [1,2,3]){
 let result=decide(n,E=>{
  let choices=Array.from({length:n},(_,i)=>i);
  let shifts=[0,-1,-2,2];
  let required=shifts.map(s=>choices.map(i=>E([i],3+s,s<0?0:2)));
  let hepta=choices.flatMap(i=>[3,4,5,6].map(s=>E([i],3+s)));
  let forbid=choices.map(i=>E([i],4));
  let pair=[0,1,2].map(s=>choices.flatMap(i=>choices.filter(j=>i<=j).map(j=>E([i,j],6+s))));
  return t=>required.every(L=>L.some(t))&&hepta.some(t)&&forbid.every(x=>!t(x))&&pair[0].some(t)&&pair[1].some(t)&&pair[2].every(x=>!t(x));
 },2000000);console.log("Identical critical menu at most "+n+" prices ≥3, ticket tests "+JSON.stringify(result));
}

}
