// Pass 428 explicit independent-strip routing and progression arithmetic.
// node Pass428PaletteControl.js
function ok(x,m){if(!x)throw Error(m)}
let seed=0x428a331;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
let routeCases=0;
for(let p=0;p<2;p++)for(let q=0;q<2;q++)for(let initial=0;initial<2;initial++){
  // Incoming track t (0/1) -> global identity t xor parity.
  // V1 and V3 each swap, and vary one designated incoming track.
  let parity=initial;const global1=p^parity;parity^=1;
  let connector2=(q^parity)^ (global1^1);parity^=connector2;
  const global3=q^parity;ok(global3!==global1,"two variations landed on same global track");
  parity^=1;const connector4=parity^initial;parity^=connector4;
  ok(parity===initial,"final pairing is not straight");routeCases++;
}
// Restricted-role collision: every role has even d, e=2-d for basic-price bare paths.
// Deterministically construct all subset sums until first collision.
function exact(roles){let map=new Map([[0,[]]]);
  for(let i=0;i<roles.length;i++){
    const next=new Map(map);for(let [s,I]of map){
      const x=s+roles[i][1]-roles[i][0];if(map.has(x)){
        const J=map.get(x);let U=new Set(I),V=new Set(J);
        let low=roles[i][2],high=roles[i][3];
        for(let j=0;j<roles.length;j++)if(j!==i){low+=roles[j][U.has(j)?1:0];high+=roles[j][V.has(j)?1:0]}
        ok(high-low===2,"not exactly two");
        ok((low-roles.reduce((a,r)=>a+r[0],0))%2===0,"wrong parity");
        return [low,high];
      }next.set(x,[...I,i]);
    }map=next;
  }throw Error("no collision");
}
let rolesCases=0;
for(let j=0;j<1000;j++){
  let b=5+rnd(150),k=Math.ceil(4*Math.log2(10*b+2)),roles=[];
  for(let i=0;i<k;i++){
    let d=2*(rnd(b)-Math.floor(b/2)),e=2-d,base=b+2+rnd(b);
    roles.push([base,base+d,base,base+e]);
  }exact(roles);rolesCases++;
}
let centers=0,parityCases=0;
for(let j=0;j<250;j++){
  let B=20+rnd(100),K=1+rnd(Math.floor(B/5));let N=Math.ceil(32*B*B/(K*K))+rnd(100);
  let a=[],m=[];for(let i=0;i<N;i++){
    let t=1+rnd(B-2*K),p=rnd(Math.floor((t-1)/2)+1);
    a.push(t);m.push(t-2*p);
  }
  let base=m.reduce((x,y)=>x+y,0),inc=0,selected=0;
  for(let i=0;inc<N*K/4;i++){inc+=a[i]+K-m[i];selected++;ok(i<N,"not enough sites")}
  let center=base+inc,ref=base+N*K/4,rad=selected*K,claimed=N*K*K/(8*B);
  ok(center-ref<=B&&center-ref>=0,"overshoot");ok(rad-(center-ref)>=claimed,"insufficient radius");
  let lo=center-rad,hi=center+rad;
  // The attainable endpoints have parity base and the progression has step two.
  ok((lo-base)%2===0&&(hi-base)%2===0,"parity");
  for(let x of [Math.ceil(ref-claimed),Math.floor(ref+claimed)])if((x-base)%2===0){ok(x>=lo&&x<=hi,"extreme missing");parityCases++}
  centers++;
}
let receipt={routing_tag_cases:routeCases,bare_role_collision_trials:rolesCases,affine_reference_trials:centers,exact_even_extreme_checks:parityCases,seed:"0x428a331",scope:"finite synthetic geometry/price controls; not a Lean proof or a graph census"};
console.log(JSON.stringify(receipt,null,2));
