// Pass 980: two exterior translations, component dominance and exact independent interval tests.
const ck=(b,m)=>{if(!b)throw Error(m)};
let banks=0,unions=0,blocks=0,cases=0,admissible=0;
for(let a=4;a<=20;a++)for(let x=1;x<a;x++)for(let y=1;y<a;y++)for(let z=y+1;z<a;z++){
 if(x===y||x===z)continue;
 const tau=(i,j)=>a-Math.abs(i-j);
 let P0=2*a+7,f_y=(x+y)%P0,f_z=P0-f_y;
 let s1=tau(x,y)+f_y,s2=tau(x,z)+f_z;
 ck(s1+s2<=tau(y,z)+P0+a,"joint triangle shift");
 let l=2*a,u=l+1+(x+z)%15,W=u-l,M=Math.min(s1,s2),V=Math.max(s1,s2);
 let bank=new Set(Array.from({length:W+1},(_,i)=>l+i));
 let S=new Set([...bank].map(v=>v+s1).concat([...bank].map(v=>v+s2)));
 if(V-M<=W+1){for(let q=l+M;q<=u+V;q++)ck(S.has(q),"overlapping shift union");unions++}
 banks++;
 for(let h=1;h<=6;h++){let B=[l+M+h,u+M+h],E=(u-2*l)-M-h;ck(B[1]-B[0]===W&&B[1]-2*B[0]===E,"block flank debt");blocks++}
}
let seed=42;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
for(let t=0;t<1800;t++){
 let g=2+rnd()%12,menus=[],d=0,P=0,H=0,W=0,K=0,actual=new Set([0]);
 for(let i=0;i<g;i++){let w=1+rnd()%24,b=1+rnd()%12;let S=[0,1,...Array.from({length:Math.max(0,w-1)},(_,j)=>j+2).filter(j=>j===w||rnd()%2===0)];S=[...new Set(S)];menus.push(S);
  actual=new Set([...actual].flatMap(s=>S.map(z=>s+z)));W+=w;K+=S.length-1;H=Math.max(H,w);d+=b;
 }
 let j=rnd()%g;P=d+j+W;d+=j;const loss=Math.ceil(12*H*W/K);
 if(loss<=W-loss)for(let v=loss;v<=W-loss;v++)ck(actual.has(v),"uniform interval interpolation");
 let h=1+rnd()%15,avoid=[...actual].every(v=>{let k=d+v+h;return k<4||(k&(k-1))!==0});
 if(avoid){ck(P<2*d+h+3*loss+1,"dominant width necessary");admissible++}
 cases++;
}
console.log(JSON.stringify({banks,unions,blocks,cases,admissible}));
