// Pass 545 synthetic arithmetic and even-space checks; no structural graph proof by sampling.
'use strict';let seed=5452026;const rng=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n},ok=(x,m)=>{if(!x)throw Error(m)};
const S={evenSpaces:0,evenWords:0,edgeMarginals:0,signedChecks:0,coverageStages:0,crossings:0,oneResource:0};
for(let t=0;t<1200;t++){
 let n=4+rng(7),edges=Array.from({length:n},(_,i)=>[i,(i+1)%n]),s=1+rng(Math.min(4,n-1)),labels=Array.from({length:s},(_,i)=>i);
 for(let i=s;i<n&&edges.length<15;i++)if(rng(3)!==0)edges.push([i,labels[rng(s)]]);
 let hits=Array(edges.length).fill(0),total=0;
 for(let m=0;m<(1<<edges.length);m++){let parity=0;for(let e=0;e<edges.length;e++)if(m>>e&1)parity^=(1<<edges[e][0])^(1<<edges[e][1]);if(parity)continue;total++;for(let e=0;e<edges.length;e++)hits[e]+=m>>e&1;}
 ok(hits.every(x=>2*x===total),"cycle-space marginal");S.evenSpaces++;S.evenWords+=total;S.edgeMarginals+=edges.length;
}
for(let t=0;t<50000;t++){
 let c=.1,eta=rng(20)/1000,C=4+rng(20),n=1+rng(30),P=0,d=0,E=0;
 for(let i=0;i<n;i++){let p=1+rng(5000),a=1+rng(p),e=c*a-eta*p-C+rng(100);P+=p;d+=a;E+=e}ok(E+1e-7>=c*d-eta*P-C*n,"sum signed lower bound");S.signedChecks++;
 let A=1+rng(30),B=1+rng(20),theta=1/(10000*A),eps=1/(10000*A*(B+1)),w=10**7+rng(10**8);
 let D=2**Math.floor(Math.log2(2*w/3)),err=(2*B+4*theta)*eps*w;
 ok(D>w/3&&err<w/(1000*A),"crossing margin");
 let v=w/3-err-4*theta*w,r=v/A-2*theta*w;ok(v>w/4&&r>err,"radius after deactivation");
 ok((1-2*theta)*w>D&&(1/4+eps+4*theta)*w<D,"crossing endpoints");S.coverageStages++;S.crossings++;
 let H=1+rng(100),dy=2**Math.ceil(Math.log2(128*A*(H+1))),gap=dy+rng(2*Math.floor(dy/(8*A))+1)-Math.floor(dy/(8*A));
 let rad=gap/A-2*H,shift=rng(8*H+1)-4*H;ok(Math.abs(gap+shift-dy)<=rad,"single return");S.oneResource++;
}
console.log(JSON.stringify(S,null,2));