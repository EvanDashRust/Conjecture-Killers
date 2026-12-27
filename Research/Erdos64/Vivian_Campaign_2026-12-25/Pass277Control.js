// Finite structural controls; no graph here is claimed to disprove #64.
function rank(t){const a=t.c.map(rank).sort((x,y)=>y-x);return !a.length?0:a[0]+(a.length>1&&a[0]===a[1]?1:0)}
function counts(t,k){const x=Array(k).fill(0);for(const v of t.labels)x[v]++;for(const u of t.c)counts(u,k).forEach((v,i)=>x[i]+=v);return x}
function audit(t,k,lim){const a=counts(t,k),rare=a.map((v,i)=>v>0&&v<=lim[i]?i:-1).filter(x=>x>=0);if(!rare.length)throw Error('missing rare');for(const u of t.c)audit(u,k,lim);const weight=a.reduce((s,v,i)=>s+(v?Math.ceil(Math.log2(lim[i]+1)):0),0);if(rank(t)>=weight)throw Error('rank bound');return rank(t)}
function clone(t){return JSON.parse(JSON.stringify(t))}
function leaf(t){while(t.c.length)t=t.c[0];return t}
function extremal(k){if(k===1)return {labels:[],c:[{labels:[0],c:[]},{labels:[0],c:[]}]};const q=Array.from({length:4},()=>extremal(k-1));leaf(q[0]).labels.push(k-1);leaf(q[2]).labels.push(k-1);return {labels:[],c:[{labels:[],c:[q[0],q[1]]},{labels:[],c:[q[2],q[3]]}]}}
let lines=[];for(let k=1;k<=7;k++){const t=extremal(k);lines.push('k '+k+' exact rank '+audit(t,k,Array(k).fill(2))+' leaves '+(2**(2*k-1)))}
let state=27764;function rand(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n}
let good=0,rejected=0,max=0;for(let z=0;z<12000;z++){const k=1+rand(6),n=1+rand(22),lim=Array.from({length:k},()=>1+rand(2)),a=Array.from({length:n},()=>({labels:[],c:[]}));for(let j=1;j<n;j++)a[rand(j)].c.push(a[j]);for(const t of a){let l=rand(4);while(l--)t.labels.push(rand(k))}try{const w=audit(a[0],k,lim);max=Math.max(max,w);good++}catch(e){if(e.message==='rank bound')throw e;rejected++}}
lines.push('random eligible '+good+' rejected '+rejected+' maximum eligible rank '+max);
// Finite arithmetic of Liu–Montgomery projection: power floor D of jL,
// an even r in [D/(j+1),D/j], for L >= 8(j+1).
let trials=0;for(let j=1;j<=512;j++)for(let v=0;v<250;v++){const L=8*(j+1)+rand(100000),D=2**Math.floor(Math.log2(j*L)),r=2*Math.ceil(D/(2*(j+1)));if(!(r>=L/4&&r<=L&&j*r<=D&&D<=(j+1)*r))throw Error(JSON.stringify({j,L,D,r}));trials++}lines.push('integer cycle alignment trials '+trials);console.log(lines.join('\n'));