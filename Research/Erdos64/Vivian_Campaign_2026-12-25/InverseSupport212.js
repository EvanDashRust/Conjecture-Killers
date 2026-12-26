function invertibleSupportAudit(){
 let seed=6414601;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
 const pop=x=>{let n=0;while(x){x&=x-1n;n++}return n};
 const bit=i=>1n<<BigInt(i);
 const dot=(a,b)=>pop(a&b)&1;
 function inverse(A){let n=A.length,M=A.map((r,i)=>[r,bit(i)]);for(let i=0;i<n;i++){let k=M.findIndex((r,j)=>j>=i&&Boolean(r[0]&bit(i)));if(k<0)return null;[M[i],M[k]]=[M[k],M[i]];for(let j=0;j<n;j++)if(j!==i&&(M[j][0]&bit(i))){M[j][0]^=M[i][0];M[j][1]^=M[i][1]}}return M.map(r=>r[1])}
 function times(A,B){return A.map(a=>{let s=0n;for(let i=0;i<B.length;i++)if(a&bit(i))s^=B[i];return s})}
 function transpose(A){return A.map((_,i)=>A.reduce((r,a,j)=>r|(a&bit(i)?bit(j):0n),0n))}
 let controls=0,coPairs=0,grams=0,fail=[];
 for(let n of [17,19,23,31,37,41,73,79]){
  for(let tries=0;tries<500&&controls<(n===17?10:n===19?20:n===23?30:n===31?40:n===37?50:n===41?60:n===73?70:80);tries++){
    let p=rng()%n,q=rng()%n;
    if(p===0||q===0||p===q)continue;
    let diff=[p,q,(n-p)%n,(n-q)%n,(p-q+n)%n,(q-p+n)%n];if(new Set(diff).size!==6)continue;
    let A=Array.from({length:n},(_,i)=>bit(i)|bit((i+p)%n)|bit((i+q)%n)),X=inverse(A);if(!X)continue;
    let r=X.map(pop),w=transpose(X).map(pop),W=r.reduce((s,x)=>s+x,0),delta=W-41*n,t=r.reduce((s,x,i)=>s|(((x-41)/2)&1?bit(i):0n),0n);
    let H=X.map((x,i)=>X.reduce((s,y,j)=>s|(((18-pop(x^y)/2)&1)?bit(j):0n),0n)),co=new Set,a=0,coTot=0,coOdd=0,support=0;
    for(let k=0;k<n;k++){let cols=[];for(let j=0;j<n;j++)if(A[k]&bit(j))cols.push(j);let sk=cols.reduce((s,j)=>s+Number(Boolean(X[j]&bit(k))),0);if(sk===1)a++;if(sk!==1&&sk!==3)fail.push("parity");
      for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let x=cols[i],y=cols[j],l=cols[3-i-j],d=pop(X[x]^X[y]),v=Number(Boolean(X[l]&bit(k)));if(d!==r[l]+1-2*v)fail.push("triangle identity");if(co.has(x*n+y))fail.push("pair repeated");co.add(x*n+y);coTot+=d;coOdd+=Number(Boolean(H[x]&bit(y)));coPairs++;if(Number(Boolean(H[x]&bit(y)))!==((1+v+(r[l]-41)/2)&1))fail.push("co parity")}
    }
    const z=times(A,[...Array(n)].map((_,i)=>t&bit(i)?1n:0n)).reduce((s,x,i)=>s|(x?bit(i):0n),0n);
    let target=A.map((_,i)=>A.reduce((s,_,j)=>s|((i!==j&&Boolean(z&bit(i))===Boolean(z&bit(j)))?bit(j):0n),0n));
    let K=times(times(A,H),transpose(A));if(K.some((x,i)=>x!==target[i]))fail.push("parity support identity");
    if(coTot!==3*W-3*n+4*a)fail.push("co sum");
    if(coOdd>2*a+3*pop(t))fail.push("co support");
    grams+=n*n;controls++;
  }
 }
 let deltaRows=[];for(let delta=0;delta<=20;delta+=2){let gap=292-14*delta;let m=73,zmax=3*delta/2,lower=m*(m-1)-2*zmax*(m-zmax),upper=2628-99*delta;deltaRows.push({delta,maxA:Math.floor(gap/4),lower,upper,margin:lower-upper,looseMargin:5256-219*delta-upper});if(lower<=upper)fail.push("arithmetic")}
 return {controls,coPairs,grams,fail,deltaRows};
}
function independentSignAudit(){
 let tests=0,profiles=0,fail=[],survive=[];
 for(let s of [1,3])for(let b=0;b<=3;b++)for(let x of [0,1]){
  let T=s===1?11:12,calc=Math.ceil((4*T+(4-2*s)*(1-2*x)+6+8*b)/8),expected=s===3?7+b:7+b-x;
  tests++;if(calc!==expected)fail.push({s,b,x,calc,expected})
 }
 for(let d=0;d<=20;d+=2)for(let a=0;14*d+4*a<=292;a++){
  profiles++;let good=Math.max(0,73-a-3*d/2);if(10*good<=9*d)survive.push([d,a])
 }
 return {tests,profiles,survive,finalRequired:70*7+12-40,finalCapacity:11*41,fail}
}
console.log(JSON.stringify({support:invertibleSupportAudit(),sign:independentSignAudit()},null,2));
