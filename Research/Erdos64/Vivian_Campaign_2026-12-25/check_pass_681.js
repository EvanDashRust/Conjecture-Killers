// Pass681: actual short-arm span count and cutoff optimization.
let seed=681;function R(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}function A(b,m){if(!b)throw Error(m)}
let cases=0,arms=0,shortArms=0;
for(let it=0;it<500;it++){let J=1+R(12),Y=1+R(8),Q=1+R(15),sites=new Set(),a=[];
 for(let j=0;j<J;j++)for(let y=0;y<Y;y++){let start=R(300),c=1+R(2*Q+1);for(let k=0;k<c;k++){let x=start+R(2*Q+1),key=j+","+x;if(sites.has(key))continue;sites.add(key);a.push({j,y,x,p:1+R(Q)})}}
 for(let j=0;j<J;j++)for(let y=0;y<Y;y++){let z=a.filter(t=>t.j===j&&t.y===y&&t.p<=Q);if(z.length)A(Math.max(...z.map(t=>t.x))-Math.min(...z.map(t=>t.x))<=2*Q,"span");}
 let short=a.filter(t=>t.p<=Q).length;A(short<=J*Y*(2*Q+1),"arm label/bin count");cases++;arms+=a.length;shortArms+=short;
}
console.log(JSON.stringify({cases,arms,shortArms,scope:"synthetic coordinate charge, not existence of actual paths"}));
