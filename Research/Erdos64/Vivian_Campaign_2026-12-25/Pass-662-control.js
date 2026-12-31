console.log(JSON.stringify((()=>{
// Independent Pass 662 finite arithmetic control, genuine chain menu formula.
let seed=0x66251a;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}function chk(x,m){if(!x)throw Error(m)}function gcd(a,b){while(b){let c=a%b;a=b;b=c}return a}
function add(bits,ds){let out=0n;for(let d of ds)out|=bits<<BigInt(d);return out}
let stats={chains:0,intervalBits:0,joinChecks:0,cycleTests:0};
for(let it=0;it<80;it++){let K=8+Math.floor(rand()*9),C=K*K,Q=4*C+K,menus=[],n=1+Math.floor(rand()*5);for(let j=0;j<n;j++){let a=2+Math.floor(rand()*(Math.floor((K-2)/2)-1));let b=2*a+2+Math.floor(rand()*(K-2*a-1));let S=[...new Set([a,a+1,b])].sort((x,y)=>x-y);chk(S.reduce((g,x)=>gcd(g,x-a),0)===1&&S.at(-1)-2*a>=2,"primitive margin");menus.push(S)}
let counts=menus.map(()=>Math.floor(rand()*45));counts[0]+=Q;let q=counts.reduce((s,x)=>s+x,0),A=menus.reduce((s,m,i)=>s+m[0]*counts[i],0),B=menus.reduce((s,m,i)=>s+m.at(-1)*counts[i],0);let bits=1n;for(let i=0;i<n;i++){let ds=menus[i].map(x=>x-menus[i][0]);for(let j=0;j<counts[i];j++)bits=add(bits,ds)}let len=B-A-2*C+1,mask=(1n<<BigInt(len))-1n;chk(((bits>>BigInt(C))&mask)===mask,"actual middle interval");stats.intervalBits+=len;for(let z of [0,Math.floor(rand()*(q+2)),q+1]){let p=1-z+B,l=1-z+A,low=l+C,high=p-C;chk(p>=q&&p<=1+K*q&&low>0,"chain price bounds");chk(high-2*low>=2*q-1+z-3*C&&high-2*low>=q&&(K+1)*(high-2*low)>=p,"strict signed chain margin");stats.joinChecks++;let fixed=Math.floor(rand()*q/2),otherLow=1+Math.floor(rand()*q/4),otherHigh=2*otherLow+Math.floor(rand()*q/4),L=low+fixed+otherLow,U=high+fixed+otherHigh;let D=4;while(D<L)D*=2;chk(U-2*L>=0&&D<=U,"cycle interval proof");stats.cycleTests++}stats.chains++;}
return stats;
})(),null,2));
