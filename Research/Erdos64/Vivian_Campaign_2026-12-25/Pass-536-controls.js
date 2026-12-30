const parity=n=>{n^=n>>>16;n^=n>>>8;n^=n>>>4;return (0x6996>>>(n&15))&1};
const wt=n=>{let k=0;while(n){n&=n-1;k++}return k};
const B=(x,y)=>parity(x&(((y&21)<<1)|((y&42)>>>1)));
const q=x=>(((x&1)&& (x&2)?1:0)^((x&1)?1:0)^((x&2)?1:0)^((x&4)&&(x&8)?1:0)^((x&16)&&(x&32)?1:0));
function rowMasks(cols){let r=[];for(let j=0;j<6;j++)r.push(cols.reduce((a,v,i)=>a|(((v>>>j)&1)<<i),0));return r}
function analyze(cols){
 let r=rowMasks(cols),W=[0];for(let a of r)W=W.concat(W.map(b=>b^a));
 if(new Set(W).size!==64||W.some(w=>[4,8,16].includes(wt(w)))||W.some(w=>wt(w)%2))return {invalid:true};
 let piv=[];for(let a of r){for(let [p,b] of piv)if((a>>>p)&1)a^=b;if(!a)throw Error("rank");let p=31-Math.clz32(a);piv.push([p,a]);piv.sort((x,y)=>y[0]-x[0])}
 let non=[];for(let i=0;i<21;i++)if(!piv.some(([p])=>p===i))non.push(i);
 function syn(x){for(let [p,a] of piv)if((x>>>p)&1)x^=a;let y=0;non.forEach((n,i)=>y|=((x>>>n)&1)<<i);return y}
 let units=Array.from({length:21},(_,i)=>syn(1<<i)),covered=new Uint8Array(1<<15),count=0;
 function rec(start,left,s){if(!left){if(!covered[s]){covered[s]=1;count++}return}for(let i=start;i<=21-left;i++)rec(i+1,left-1,s^units[i])}
 let stats=[];for(let d of [1,2]){covered.fill(0);count=0;for(let w of [4-d,8-d,16-d])rec(0,w,0);let missing=0;for(let s=0;s<1<<15;s++)if(parity(s)===(d%2)&&!covered[s])missing++;if(missing!==0||count!==16384)throw Error("ordinary coverage");stats.push({d,count})}return {stats,weights:[...new Set(W.map(wt))].sort((a,b)=>a-b)};
}

let reps=[],neg=[],seen=new Set();
for(let a=1;a<64;a++)for(let b=a+1;b<64;b++){let c=a^b;if(c<=b||!q(a)||!q(b)||!q(c))continue;let M=[a,b,c],cols=[];
 for(let y=1;y<64;y++){let num=q(y)?Number(M.includes(y)):M.filter(x=>B(y,x)).length/2;for(let j=0;j<num;j++)cols.push(((y&21)<<1)|((y&42)>>>1))}
 if(cols.length!==21)throw Error("negative length");if(!reps.length)reps.push(cols);let result=analyze(cols);if(result.invalid)throw Error("negative code");neg.push(result)}
if(neg.length!==120)throw Error("negative models");console.log(JSON.stringify({negativeModels:neg.length,ordinaryCoverage:[...new Set(neg.map(x=>JSON.stringify(x)))].map(JSON.parse)}));
let types=[[0,1,1,1,1,1,1,1],[3,0,0,0,0,0,0,0],[2,1,0,0,0,0,0,0],[1,1,1,0,0,0,0,0]];
for(let t=0;t<types.length;t++){let a=types[t],cols=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){let m=a[i]+a[j]-(t===0?1:0);let col=0;for(let k=0;k<6;k++)col|=(((i===k||j===k)?1:0)^((i===7||j===7)?1:0))<<k;for(let l=0;l<m;l++)cols.push(col)}
 if(cols.length!==21)throw Error("positive length");reps.push(cols);console.log(JSON.stringify({positive:t,...analyze(cols)}))}
function menus(cols){
 let r=rowMasks(cols),W=[0];for(let a of r)W=W.concat(W.map(b=>b^a));let words=W.slice(1).sort((a,b)=>wt(a)-wt(b));
 let piv=[];for(let a of r){for(let [p,b] of piv)if((a>>>p)&1)a^=b;if(!a)throw Error("rank");let p=31-Math.clz32(a);piv.push([p,a]);piv.sort((x,y)=>y[0]-x[0])}
 let non=[];for(let i=0;i<21;i++)if(!piv.some(([p])=>p===i))non.push(i);
 function syn(x){for(let [p,a] of piv)if((x>>>p)&1)x^=a;let y=0;non.forEach((n,i)=>y|=((x>>>n)&1)<<i);return y}
 let units=Array.from({length:21},(_,i)=>syn(1<<i)),masks=new Uint32Array(1<<15);
 for(let x=0,s=0;x<1<<21;x++){if(x)s^=units[31-Math.clz32(x&-x)];let gray=x^(x>>>1);if(!words.some(w=>(w&gray)===w))masks[s]|=1<<wt(gray)}
 let types=new Map();for(let i=1;i<masks.length;i++){let m=masks[i];if(!m)throw Error("empty coset");types.set(m,(types.get(m)||0)+1)}
 let arr=[...types].map(([mask,count])=>({w:Array.from({length:22},(_,i)=>i).filter(i=>mask>>>i&1),count}));
 let singleton=new Set(units);if(singleton.size!==21)throw Error("singleton cosets");
 let ledger=[];
 for(let d=0;d<=4;d++){let missing=[],missingMenus=new Map();for(let s=0;s<1<<15;s++)if(parity(s)===(d%2)&&!(d===0&&s===0)){
  let target=false;for(let w of [4-d,8-d,16-d])if(w>=0&&(masks[s]>>>w&1))target=true;
  if(!target){missing.push(s);let mask=masks[s];missingMenus.set(mask,(missingMenus.get(mask)||0)+1)}}
 if((d===0||d===4)&&missing.length)throw Error("minimal full coverage");
 if(d===1&&(missing.length!==21||missing.some(s=>!singleton.has(s))))throw Error("singleton exception");
 if(d===2&&(missing.length!==1||missing[0]!==0))throw Error("zero exception");
 ledger.push({d,missing:missing.length,menus:[...missingMenus].map(([mask,count])=>({w:Array.from({length:22},(_,i)=>i).filter(i=>mask>>>i&1),count}))})}
 return {typeCount:arr.length,ledger};
}

for(let i=0;i<reps.length;i++)console.log(JSON.stringify({minimalType:i,...menus(reps[i])}));
console.log(JSON.stringify({hammingBall:1+27+27*26/2+27*26*25/6,budget:2048}));