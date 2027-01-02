// Pass 908 exact packet transfer controls, not physical graph census.
const ok=(x,m)=>{if(!x)throw Error(m)};
const sum=(A,B)=>new Set([...A].flatMap(a=>[...B].map(b=>a+b)));
const rep=(A,n)=>{let r=new Set([0]);for(let i=0;i<n;i++)r=sum(r,A);return r};
const sub=(A,B)=>[...A].every(x=>B.has(x));
const eq=(A,B)=>A.size===B.size&&sub(A,B);
const mm=A=>[Math.min(...A),Math.max(...A)];
const X=[3,4,9],Y=[3,4,12],Z=[4,5,13];
let packets=0,comparisons=0,fringe=0;
for(let t=1;t<=35;t++)for(let s=1;s<=35;s++){
 const U=rep(X,t),V=rep(Y,s);if(!sub(U,V))continue;packets++;
 const I=rep(X,40),J=rep(Y,40),L=rep(Z,5);
 ok(eq(sum(sum(I,U),L),sum(I,sum(L,U))),'preserved pair');
 ok(sub(sum(J,sum(L,U)),sum(sum(J,V),L)),'safe other pair');
 const old=sum(sum(I,U),sum(J,V)),reduced=sum(I,J);const [a,b]=mm(old),[c,d]=mm(reduced);
 for(let v=c;v<=d;v++){if(v>=a+144&&v<=b-144){ok(old.has(v),'central bank window');fringe++}}
 comparisons++;
}
let equal=0;for(let t=1;t<=30;t++){const U=rep(X,t),I=rep(X,3),J=rep(X,4),L=rep(Z,2);ok(eq(sum(sum(I,U),L),sum(I,sum(L,U))),'exact pair1');ok(eq(sum(sum(J,U),L),sum(J,sum(L,U))),'exact pair2');equal++}
const types=[[3,7,8,15],[3,9,10,15],[3,11,12,15]];
let controls=0;
for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){const k=3-i-j;for(const t of [1,2,4,12]){const S=rep(types[j],15),L=rep(types[k],15),old=sum(sum(S,rep(types[j],t)),L),changed=sum(S,sum(L,rep(types[i],t)));ok(!sub(changed,old),'equal ratio countercontrol');controls++}}
console.log('strict unequal-ratio contained packets',packets,'pair comparisons',comparisons,'central-fringe checks',fringe);
console.log('identical packet transfers',equal,'incomparable equal-ratio countercontrols',controls);
console.log('PASS: exact sumset controls, not physical realizability.');