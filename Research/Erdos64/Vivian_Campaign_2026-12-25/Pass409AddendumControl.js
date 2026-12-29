"use strict";
let s=0xa409b0;function r(n){s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;}
function ok(x,m){if(!x)throw Error(m);}
let out={arcRows:0,treeFixtures:0,contactSets:0,disjointBalls:0};
for(let i=0;i<12000;i++){let L=3+r(1000),a=1+r(L-1),b=L-a,ell=Math.max(a,b);ok(ell>=Math.ceil(L/2)&&Math.min(a,b)+ell===L,"arc length");out.arcRows++;}
function ball(G,u,R){let q=[u],d=new Map([[u,0]]);for(let i=0;i<q.length;i++)if(d.get(q[i])<R)for(let v of G[q[i]])if(!d.has(v)){d.set(v,d.get(q[i])+1);q.push(v);}return d;}
for(let z=0;z<2000;z++){
 let n=2+r(120),G=Array.from({length:n},()=>new Set());
 for(let i=1;i<n;i++){let u=r(i);G[u].add(i);G[i].add(u);}
 let L=3+r(25),R=Math.floor((L-3)/2),s=[],f=n;
 for(let t=0;t<3*n;t++){let a=r(n),d=ball(G,a,L-3);if(s.every(v=>!d.has(v)))s.push(a);}
 if(s.length>=2){let used=new Set();for(let v of s){let b=ball(G,v,R);ok(b.size>=R+1,"enough tree ball");for(let x of b.keys()){ok(!used.has(x),"disjoint tree balls");used.add(x);}out.disjointBalls++;}ok(s.length*(R+1)<=f,"per-component accounting");}
 out.treeFixtures++;out.contactSets+=s.length;
}
console.log(JSON.stringify(out,null,2));
