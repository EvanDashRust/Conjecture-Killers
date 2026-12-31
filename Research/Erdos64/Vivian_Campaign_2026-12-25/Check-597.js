// Pass 597 independent arithmetic and physical-path controls. Node 22+.
"use strict";
const assert = (ok, s) => { if (!ok) throw Error(s); };
const pow = x => x > 0 && Number.isInteger(Math.log2(x));
const logceil = x => { let k=0n,v=1n; while(v<x){v<<=1n;k++;} return k; };
function threshold(H,L) {
  assert(H>=2&&pow(L)&&L>=2,"cap");
  let h=BigInt(H),l=BigInt(L),s=BigInt(Math.log2(L));
  let R=(1n<<(1n+s*(s+3n)/2n))-1n;
  let E=(4n*l-2n)*(R+1n)-1n;
  let A=4n*h*h*(s+1n)*(E+1n), W=A*(h+1n);
  let b=logceil(1024n*W), B=(b+4n)*(1n+2097152n*b);
  let e=(b>s+2n?b:s+2n)+h*(B+1n);
  return {R,E,A,W,b,B,e,logBound:e+logceil(2n*A)};
}
let exact=[];
for(let L of [1,2,4,8,16]) {
  let choices=Array.from({length:Math.log2(L)+1},(_,i)=>2**i);
  let arr=[], count=0, best=0, cut=false;
  function visit(){
    count++; best=Math.max(best,arr.length);
    if(arr.length===40||count>=1000000){cut=true;return;}
    for(let a of choices) {
      if(arr.every((v,i)=>!pow(2*(arr.length-i)+a+v))){
        arr.push(a);visit();arr.pop(); if(count>=1000000)return;
      }
    }
  }
  visit();
  let s=BigInt(Math.log2(L)),R=(1n<<(1n+s*(s+3n)/2n))-1n;
  assert(BigInt(best)<=R,"spacing bound");
  exact.push({L,states:count,maxFound:best,complete:!cut,R:String(R)});
}
let periodChecks=0;
for(let h=1;h<=256;h++){
  let q=h&(-h),u=h/q;
  let p=1, v=2%u;
  if(u!==1)while(v!==1){v=2*v%u;p++;assert(p<=u,"period");}
  for(let c=1;c<=256;c*=2)if((2*c)%q===0){
    let e0=Math.log2(2*c), rem=BigInt(2*c)%BigInt(h);
    for(let k=0;k<4;k++){
      let val=(1n<<BigInt(e0+k*p))%BigInt(h);
      assert(val===rem,"eligible power residue");
      periodChecks++;
    }
  }
}
let rnd=123456789;function rand(n){rnd=(Math.imul(rnd,1664525)+1013904223)>>>0;return rnd%n;}
let physical=0,residuePairs=0;
for(let trial=0;trial<1000;trial++){
  const S=8+rand(25), h=1+rand(8), q=h&(-h), c=Math.max(1,q/2)*2**rand(3);
  const adj=new Map(), poles=Array.from({length:S+1},(_,i)=>i), z=S+1;
  let nv=z+1; function edge(a,b){if(!adj.has(a))adj.set(a,new Set());if(!adj.has(b))adj.set(b,new Set());adj.get(a).add(b);adj.get(b).add(a);}
  function path(a,b,len){let p=[a];for(let k=1;k<len;k++)p.push(nv++);p.push(b);for(let k=1;k<p.length;k++)edge(p[k-1],p[k]);return p;}
  let slots=[], marks=[], F=0;
  for(let i=0;i<S;i++){
    let n=2+rand(7), lo=path(poles[i],poles[i+1],n), hi=path(poles[i],poles[i+1],n+h);
    slots.push({lo,hi});
    if(i%2===0){let off=rand(lo.length), arm=path(lo[off],z,c); marks.push({i,off,arm,F:F+off});}
    F+=n;
  }
  let group=new Map();for(let x of marks){let r=x.F%h;if(!group.has(r))group.set(r,[]);group.get(r).push(x);}
  for(let list of group.values())for(let i=0;i<list.length;i++)for(let j=i+1;j<list.length;j++){
    let a=list[i],b=list[j];residuePairs++;
    let available=[];for(let k=a.i+1;k<b.i;k++)if(k%2===1)available.push(k);
    assert(available.length>=j-i,"independent switches");
    for(let u of [0,rand(j-i+1),j-i]){
      let chosen=new Set(available.slice(0,u));
      let p=slots[a.i].lo.slice(a.off);
      for(let k=a.i+1;k<b.i;k++)p.push(...(chosen.has(k)?slots[k].hi:slots[k].lo).slice(1));
      p.push(...slots[b.i].lo.slice(1,b.off+1));
      let cyc=[...a.arm.slice().reverse(),...p.slice(1),...b.arm.slice(1,-1)];
      assert(new Set(cyc).size===cyc.length,"simple cycle");
      assert(cyc.length===b.F-a.F+2*c+h*u,"actual price");
      assert(cyc.every((v,k)=>adj.get(v).has(cyc[(k+1)%cyc.length])),"actual edges");
      physical++;
    }
  }
}
let cases=[];
for(let K of [2,4,8,16,32,64,128,256,1024]){
 let r=threshold(K,K);
 cases.push({K,...Object.fromEntries(Object.entries(r).map(([k,v])=>[k,String(v)]))});
}
console.log(JSON.stringify({exact,periodChecks,physical,residuePairs,cases},null,2));
