// Independent finite checks for Pass 187; no graph minimality assumed.
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){let t=a%b;a=b;b=t}return a}
function mod(a,m){return ((a%m)+m)%m}
let seed=187;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function shuffle(a){for(let i=a.length-1;i>0;i--){let j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
const stats={cases:0,pairs:0,triples:0,poor:0,phaseChecks:0,moduli:0,constructedPoor:0,nonneutral:0,good:0,maxExceptional:0};
function check(E,B,P){E.sort((a,b)=>a.x-b.x);let G=0;const n=E.length;let D=Array.from({length:n},()=>Array(n).fill(0));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){const a=E[i],b=E[j],d=a.p+b.p+Math.abs(a.y-b.y)-(b.x-a.x);D[i][j]=d;G=gcd(G,d);if(B-1+d<0||B-1+d>2*(B-1)+2*P)throw Error("width");stats.pairs++}
let mon=0;
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){let a=E[i],b=E[j],c=E[k],z=Math.max(Math.min(a.y,c.y)-b.y,b.y-Math.max(a.y,c.y),0);if(D[i][j]+D[j][k]-D[i][k]!==2*(b.p+z))throw Error("triple");if(!z){mon++;if(G&&2*b.p%G)throw Error("div");}stats.triples++}
if(n>=5&&(!mon||!G||G>2*P))throw Error("ES/gcd");
if(G===1||G===2)stats.good++;if(G)stats.nonneutral++;
if(n>=5&&G>2){stats.poor++;const Gd=E.filter(e=>2*e.p%G===0),bad=n-Gd.length;stats.maxExceptional=Math.max(stats.maxExceptional,bad);if(bad>4)throw Error("exceptions");let ymin=Math.min(...E.map(e=>e.y)),ymax=Math.max(...E.map(e=>e.y));for(let i=1;i<n-1;i++)if(E[i].y!==ymin&&E[i].y!==ymax&&2*E[i].p%G)throw Error("nonextreme exception");let signs=[-1,1].filter(s=>Gd.every(e=>mod(e.x-e.p-s*e.y,G)===mod(Gd[0].x-Gd[0].p-s*Gd[0].y,G)));if(!signs.length)throw Error("phase");for(let s of signs)for(let i=0;i<Gd.length;i++)for(let j=i+1;j<Gd.length;j++){const a=Gd[i],b=Gd[j];if(Math.sign(b.y-a.y)!==s && mod(2*(b.y-a.y),G)!==0)throw Error("orientation");stats.phaseChecks++}
for(let h=3;h<=G;h++)if(G%h===0){stats.moduli++;let bad=E.filter(e=>2*e.p%h!==0);if(bad.length>4)throw Error("modular exceptions");}
}
stats.cases++;return G}
for(let t=0;t<5000;t++){let B=8+rnd(40),n=5+rnd(Math.min(12,B)-4),P=1+rnd(20),a=shuffle(Array.from({length:B},(_,i)=>i)).slice(0,n),b=shuffle(Array.from({length:B},(_,i)=>i)).slice(0,n);check(a.map((x,i)=>({x,y:b[i],p:1+rnd(P)})),B,P)}
// Force congruent pairs (including even moduli, p=h/2) by monotone coordinates.
// x_i-p_i=y_i mod h; all gaps positive. Then every detour delta is 0 mod h.
for(let t=0;t<2000;t++){let h=3+rnd(25),n=5+rnd(12),E=[],y=0,x=0;for(let i=0;i<n;i++){y+=h+1+rnd(2*h);let p=h%2===0&&rnd(2)?h/2:h; p+=h*rnd(3);x=y+p+4*h*i;E.push({x,y,p});}let B=1+Math.max(...E.map(e=>Math.max(e.x,e.y))),P=Math.max(...E.map(e=>e.p));let G=check(E,B,P);if(G%h)throw Error("constructed");stats.constructedPoor++}
// Exhaust every permutation of five equally spaced ears, and prices in [1,3].
function perm(a,j,fn){if(j===a.length){fn(a);return}for(let k=j;k<a.length;k++){[a[j],a[k]]=[a[k],a[j]];perm(a,j+1,fn);[a[j],a[k]]=[a[k],a[j]]}}
perm([0,1,2,3,4],0,y=>{for(let bits=0;bits<243;bits++){let z=bits,E=y.map((v,i)=>{let p=1+z%3;z=Math.floor(z/3);return{x:i,y:v,p}});check(E,5,3)}});

// Enumerate the full weighted two-rail simple path spectrum after discarding
// at most the four extreme ears. Rail subdivisions have private interiors,
// so compressing the segment between successive retained ends is exact.
function allPrices(E,A0,A1){const n=E.length,a=Array.from({length:2*n+2},()=>[]),s=2*n,t=s+1;function add(i,j,w){a[i].push([j,w]);a[j].push([i,w])}
E=E.slice().sort((a,b)=>a.x-b.x);if(!n){return[A1-A0]}
add(s,0,E[0].x-A0);for(let i=1;i<n;i++)add(i-1,i,E[i].x-E[i-1].x);add(n-1,t,A1-E.at(-1).x);
let ys=E.map((_,i)=>i).sort((i,j)=>E[i].y-E[j].y);
for(let j=1;j<n;j++)add(ys[j-1]+n,ys[j]+n,E[ys[j]].y-E[ys[j-1]].y);
for(let i=0;i<n;i++)add(i,i+n,E[i].p);
let prices=[];function visit(v,used,price){if(v===t){prices.push(price);return}for(let [w,l] of a[v])if(!(used&(1<<w)))visit(w,used|(1<<w),price+l)}
visit(s,1<<s,0);return prices}
stats.spectrumCases=0;stats.spectrumPaths=0;stats.spectrumAllGood=0;stats.permutedCongruent=0;stats.removedExtremeCases=0;
function spectrum(E,g){if(g<2)return;const A0=-1,A1=Math.max(...E.map(e=>e.x))+1,good=E.filter(e=>2*e.p%g===0),ps=allPrices(good,A0,A1);
for(let w of ps)if((w-(A1-A0))%g)throw Error("full spectrum congruence");stats.spectrumCases++;stats.spectrumPaths+=ps.length;
if(good.length===E.length){let h=0;for(let w of ps)h=gcd(h,w-(A1-A0));if(h!==g)throw Error("full gcd");stats.spectrumAllGood++}else stats.removedExtremeCases++}
for(let z=0;z<1000;z++){let n=5+rnd(4),h=3+rnd(9),E=[],pos=0;let Y=[];for(let i=0;i<n;){let k=Math.min(1+rnd(3),n-i),res=rnd(h);let group=Array.from({length:k},(_,j)=>pos+res+j*h);Y.push(...shuffle(group));pos+=h*(k+2);i+=k;}
for(let i=0;i<n;i++){let p=h*(1+rnd(3)),y=Y[i],x=(Math.floor(y/h)+5*n*i)*h+mod(y+p,h);E.push({x,y,p})}
let B=1+Math.max(...E.map(e=>Math.max(e.x,e.y))),P=Math.max(...E.map(e=>e.p));let G=check(E,B,P);if(G%h)throw Error("permuted");spectrum(E,G);stats.permutedCongruent++}
for(let z=0;z<1500;z++){let n=5+rnd(4),B=14,P=8,X=shuffle(Array.from({length:B},(_,i)=>i)).slice(0,n),Y=shuffle(Array.from({length:B},(_,i)=>i)).slice(0,n);let E=X.map((x,i)=>({x,y:Y[i],p:1+rnd(P)})),g=check(E,B,P);spectrum(E,g)}

// Stress actual removed extremes with two non-good prices on order-monotone rails.
stats.twoExtremeForced=0;stats.fullCounterexamples=0;let witness=null;
for(let z=0;z<1000;z++){let h=5+2*rnd(9),n=5+rnd(4),E=[];let p0=1+rnd(h-1),pN=1+rnd(h-1),y=0;
for(let i=0;i<n;i++){let p=i===0?p0:i===n-1?pN:h*(1+rnd(3));y+=5*h+rnd(h);let x=y+(i===0?0:p0+p);E.push({x,y,p})}
let B=1+Math.max(...E.map(e=>Math.max(e.x,e.y))),P=Math.max(...E.map(e=>e.p));let G=check(E,B,P);if(G%h||E.filter(e=>2*e.p%G!==0).length<2)throw Error("forced extremes");spectrum(E,G);stats.twoExtremeForced++}
for(let z=0;z<20000;z++){let n=5+rnd(4),h=3+rnd(7),B=20,P=12,X=shuffle(Array.from({length:B},(_,i)=>i)).slice(0,n),Y=shuffle(Array.from({length:B},(_,i)=>i)).slice(0,n);let E=X.map((x,i)=>({x,y:Y[i],p:1+rnd(P)}));E.sort((a,b)=>a.x-b.x);let G=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)G=gcd(G,E[i].p+E[j].p+Math.abs(E[i].y-E[j].y)-(E[j].x-E[i].x));if(G<2)continue;let A0=-1,A1=Math.max(...E.map(e=>e.x))+1;for(let w of allPrices(E,A0,A1))if((w-A1+A0)%G){stats.fullCounterexamples++;if(!witness)witness={E,G,A0,A1,w};break}}

// Generate all-pair-congruent systems using the first ear as a modular anchor.
stats.modularGenerated=0;stats.modularWithBad=0;stats.modularFullPathTests=0;stats.modularFullBreaks=0;let generatedWitness=null;
for(let t=0;t<50000;t++){let n=5+rnd(4),h=3+rnd(9),Y=shuffle(Array.from({length:n},(_,i)=>i*h+rnd(h))),p=[1+rnd(h)],valid=true;for(let j=1;j<n-1;j++){let poss=[];for(let q=1;q<=h;q++){let good=true;for(let k=j+1;k<n;k++)if(mod(2*q-Math.abs(Y[k]-Y[0])+Math.abs(Y[j]-Y[0])+Math.abs(Y[k]-Y[j]),h)!==0){good=false;break}if(good)poss.push(q)}if(!poss.length){valid=false;break}p.push(poss[rnd(poss.length)])}if(!valid)continue;p.push(1+rnd(h));let E=Y.map((y,i)=>({y,x:i===0?0:i*2*h+mod(p[0]+p[i]+Math.abs(y-Y[0]),h),p:p[i]}));for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(mod(p[i]+p[j]+Math.abs(Y[j]-Y[i])-(E[j].x-E[i].x),h))throw Error("modular generator");
stats.modularGenerated++;if(E.some(e=>2*e.p%h))stats.modularWithBad++;
let A0=-1,A1=E.at(-1).x+1;let paths=allPrices(E,A0,A1);stats.modularFullPathTests+=paths.length;
for(let w of paths)if(mod(w-A1+A0,h)){stats.modularFullBreaks++;generatedWitness??={E,h,A0,A1,w};break}
}
stats.matchingParityCases=0;stats.matchingsEnumerated=0;
function parities(X,h){let out=Array(h).fill(0);function visit(S,w){if(!S.length){out[mod(w,h)]^=1;stats.matchingsEnumerated++;return}for(let j=1;j<S.length;j++)visit(S.filter((_,i)=>i!==0&&i!==j),w+Math.abs(X[S[j]]-X[S[0]]))}visit(X.map((_,i)=>i),0);return out}
for(let z=0;z<500;z++){let n=2+2*rnd(5),h=2+rnd(16),X=shuffle(Array.from({length:n},(_,i)=>i*15+rnd(15)));let Y=X.slice().sort((a,b)=>a-b),w=0;for(let i=0;i<n;i+=2)w+=Y[i+1]-Y[i];let out=parities(X,h);if(out.reduce((a,b)=>a+b,0)!==1||out[mod(w,h)]!==1)throw Error("matching parity");stats.matchingParityCases++}
stats.fullWitness=witness;stats.generatedWitness=generatedWitness;console.log(JSON.stringify(stats,null,2));