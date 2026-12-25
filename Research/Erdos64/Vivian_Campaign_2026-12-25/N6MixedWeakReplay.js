// Mixed weak families: exact unit and singleton arithmetic.
const fs=require("node:fs"),path=require("node:path"),read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,n),"utf8"));
const raw=read("CorrectedTurnMenus.json"),M=read("N6MergedDoubleContactData.json"),W=read("N6SecondWeakFamilyData.json");
const A=[2,3,4,10,11,12],B=[5,6,7,8,9,10,11,12],Bp=[4,6,7,8,9,10,11,12],N0=[A,B,Bp,...W.residualTurns],N=[...N0,...M.merged.flatMap(x=>[x.N,x.Q,x.C])];
const mask=a=>a.reduce((m,x)=>m|1n<<BigInt(x),0n),vals=x=>{let r=[];for(;x;x&=x-1n)r.push((x&-x).toString(2).length-1);return r},sum=(x,y)=>{let z=0n;for(let a of vals(y))z|=x<<BigInt(a);return z},min=A=>{let r=[];for(let [,x] of [...new Set(A)].map(x=>[vals(x).length,x]).sort((a,b)=>a[0]-b[0]))if(!r.some(y=>(x&y)===y))r.push(x);return r},power=x=>{for(let p=4;p<x.toString(2).length;p*=2)if(x&1n<<BigInt(p))return true;return false};
function seed(x){let a=vals(x),w=-Infinity;for(let i=0,j=0;i<a.length;i=j+1){j=i;while(j+1<a.length&&a[j+1]===a[j]+1)j++;if(a[j]-a[i]>=5)w=Math.max(w,a[j]-2*a[i])}return w}
const S=[...new Set(N0.map(a=>mask(a.map(x=>x+2))))],AA=mask(A.map(x=>x+2)),Sbad=[];
for(let i=0;i<S.length;i++)for(let j=i;j<S.length;j++){let q=sum(S[i],S[j]);if(!power(q))throw Error("singleton pair");if(S[i]===AA&&S[j]===AA)continue;if(seed(q)<-2)Sbad.push(q)}
if(Sbad.length!==1||S.some(x=>seed(sum(Sbad[0],x))<13))throw Error("singleton seed");
for(let x of S){let a=vals(x);if(a.at(-1)<2*a[0]||a.slice(1).some((v,i)=>v-a[i]>6))throw Error("singleton extrema")}
for(let a of N)for(let b of N)for(let c=2;c<=4;c++)if(!power(sum(mask(a),mask(b))<<BigInt(c)))throw Error("parallel");
let real=[];for(let d in raw)for(let a of raw[d])if(!(d==="3"&&a.length===1&&a[0]===0))for(let L of N)real.push(mask(L.flatMap(i=>a.map(j=>i+j+2))));
let direct=min([1,2].flatMap(c=>N.map(x=>mask(x.map(a=>a+c))))),C=min([...real,...direct.flatMap(x=>direct.map(y=>sum(x,y)))]),P=[...new Set(C.flatMap(x=>C.map(y=>sum(x,y))))],Q=[...new Set(P.flatMap(x=>P.map(y=>sum(x,y))))];
if(C.length!==24||P.length!==229||Q.length!==2891||P.some(x=>!power(x)))throw Error("counts or pair");
for(let x of Q){let a=vals(x);if(a.length!==a.at(-1)-a[0]+1||a.at(-1)-a[0]<32)throw Error("four mask")}
for(let x of C){let a=vals(x);if(a.at(-1)<15||a[0]>25||a.at(-1)<a[0]+8||2*a.at(-1)<5*a[0]-16||a.slice(1).some((v,i)=>v-a[i]>5))throw Error("envelope")}
console.log(JSON.stringify({units:C.map(vals),pairMasks:P.length,fourMasks:Q.length,singletonException:vals(Sbad[0])},null,2));
