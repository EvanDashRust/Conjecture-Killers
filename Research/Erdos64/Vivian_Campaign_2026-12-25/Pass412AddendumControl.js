"use strict";
let s=0x412123ad;function r(n){s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%n;}
function ok(x,m){if(!x)throw Error(m);}
function mod(x,d){return (x%d+d)%d;}
function phase(x){let d=2n;while(2n*d<=x)d*=2n;return d;}
function dist(x,d){let y=mod(x,d);return y<d-y?y:d-y;}
let out={oppositeFixtures:0,oppositeAvoidingShells:0,thetaFixtures:0,latticeChecks:0};
for(let t=0;t<18000;t++){
 let X=2+r(30),P=1+r(20),K=4+r(15),k=3+r(K-2),Z=BigInt(3*X+1+P),J=(BigInt(k)*Z-1n)/2n,D0=1n;while(D0<=16n*BigInt(K)*Z)D0*=2n;
 let D=[],A=0n,Jsum=0n,a=0n,W=0n,bad=0,typ=r(3);
 if(typ===0){k=4;J=(BigInt(k)*Z-1n)/2n;}
 for(let i=0;i<k;i++){let d=typ===0?D0:D0*(1n<<BigInt(r(5))),j=BigInt(1+r(X)),aa=d+j,x=typ===0?aa/2n-BigInt(r(3)):typ===1&&i===0?1n+BigInt(r(5)):aa/2n-BigInt(r(Number(J/2n)+1));
 D.push(d);A+=aa;Jsum+=j;a+=x;if(aa-2n*x>J)bad++;}
 W=typ===0?BigInt(k+r(2*k)):r(2)?BigInt(k+r(100)):D0*(1n<<BigInt(r(60)))+BigInt(r(30));
 if(bad>1)continue;
 let lp=W+A-a,lm=W+a,ep=phase(lp),em=phase(lm),u=lp-ep,v=lm-em;
 out.oppositeFixtures++;
 if(u<1n||v<1n||u>J||v>J)continue;
 ok(ep%(D0/2n)===0n&&em%(D0/2n)===0n,"power divisibility");
 ok(mod(4n*W+2n*Jsum,D0)===2n*(u+v),"exact modular identity");out.oppositeAvoidingShells++;
}
for(let t=0;t<24000;t++){
 let X=1+r(100),P=1+r(100),K=4+r(100),Z=BigInt(3*X+1+P),D=1n;while(D<=16n*BigInt(K)*Z)D*=2n;
 let B=2n*BigInt(K)*Z,a=BigInt(4+r(Number(B)-3)),b=BigInt(4+r(Number(B)-3)),c=BigInt(4+r(Number(B)-3));
 let x=a+b-c;ok(dist(x,D)<=4n*BigInt(K)*Z,"theta residues");out.thetaFixtures++;
 // Use scaled-compatible endpoints to test the lattice distance.
 let u=BigInt(1+r(X)),v=BigInt(1+r(X)),w=(D/8n)*BigInt(r(10000))+BigInt(r(Number(BigInt(K)*Z/2n)+1)),z=8n*w+2n*(u+v);
 if(dist(z,D)<=4n*BigInt(K)*Z){ok(8n*dist(w,D/8n)<=4n*BigInt(K)*Z+6n*BigInt(X),"connector lattice");out.latticeChecks++;}
}
console.log(JSON.stringify(out,null,2));
