// Exact N6 turn + connector cost arithmetic, from corrected old menus.
const fs=require("node:fs"),path=require("node:path");
const raw=JSON.parse(fs.readFileSync(path.join(__dirname,"CorrectedTurnMenus.json"),"utf8"));
const G=JSON.parse(fs.readFileSync(path.join(__dirname,"Square22PoleWitness.json"),"utf8")).N6;
const mask=a=>a.reduce((m,x)=>m|1n<<BigInt(x),0n),vals=x=>{let r=[];for(;x;x&=x-1n)r.push((x&-x).toString(2).length-1);return r};
const pop=x=>{let n=0;for(;x;x&=x-1n)n++;return n};
const minimal=A=>{let o=[];for(let [,x] of [...new Set(A)].map(x=>[pop(x),x]).sort((a,b)=>a[0]-b[0]))if(!o.some(y=>(x&y)===y))o.push(x);return o};
const sum=(x,y)=>{let z=0n;for(let a of vals(y))z|=x<<BigInt(a);return z};
const A=[2,3,4,10,11,12],B=[5,6,7,8,9,10,11,12],N={A,B},classes={},extremes={},loops=[];
function runs(x){let a=vals(x),r=[];for(let i=0,j=0;i<a.length;i=j+1){j=i;while(j+1<a.length&&a[j+1]===a[j]+1)j++;r.push([a[i],a[j]])}return r}
function st(x){let a=vals(x),R=runs(x);return {margin:a.at(-1)-2*a[0],gap:Math.max(0,...a.slice(1).map((x,i)=>x-a[i])),seed:Math.max(-Infinity,...R.filter(p=>p[1]-p[0]>=6).map(p=>p[1]-2*p[0])),width:Math.max(...R.map(p=>p[1]-p[0]))}}
const dyadic=x=>{for(let p=4;p<x.toString(2).length;p*=2)if(x&(1n<<BigInt(p)))return true;return false};
for(const [d,menus] of Object.entries(raw)){let R=[];for(let [t,L] of Object.entries(N))for(let M of menus){let x=mask(L.flatMap(a=>M.map(b=>a+b+2)));R.push(x);if(!dyadic(x))loops.push({d:Number(d),t,M,lengths:vals(x)})}let S=R.map(st);extremes[d]={margin:Math.min(...S.map(x=>x.margin)),gap:Math.max(...S.map(x=>x.gap))};classes[d]=minimal(R)}
classes.D=[mask(A.map(x=>x+1)),mask(B.map(x=>x+1))];extremes.D={margin:Math.min(...classes.D.map(x=>st(x).margin)),gap:Math.max(...classes.D.map(x=>st(x).gap))};
if(loops.length!==2||loops.some(x=>x.d!==4||x.t!=="A"))throw Error("wrong loops");
const ds=["D","3","5","6","7","8","10"],H=["5","6","7","8","10"],pairSeeds=[];
for(let i=0;i<ds.length;i++)for(let j=i;j<ds.length;j++){
 let a=ds[i],b=ds[j];if(!H.includes(a)&&!H.includes(b))continue;
 let P=minimal(classes[a].flatMap(x=>classes[b].map(y=>sum(x,y)))),S=P.map(st);
 let r={a,b,states:P.length,seed:Math.min(...S.map(x=>x.seed)),width:Math.min(...S.map(x=>x.width))};
 if(r.seed<0||r.width<6)throw Error("high seed");pairSeeds.push(r);
}
if(ds.some(d=>extremes[d].margin<0||extremes[d].gap>7))throw Error("non-four margin or gap");
const pool=minimal([4,5,6,7,8,10].flatMap(d=>classes[d])),pairs=minimal(pool.flatMap(x=>pool.map(y=>sum(x,y))));
let pairRows=pairs.map(x=>({runs:runs(x),a:vals(x)[0],b:vals(x).at(-1)}));let exceptional=pairRows.filter(x=>x.runs.length!==1);
if(pool.length!==13||pairs.length!==23||exceptional.length!==1||JSON.stringify(exceptional[0].runs)!=="[[14,20],[22,28],[30,36]]")throw Error("pair profile");
for(let r of pairRows)if(r.b<36||r.a>42||r.b<3*r.a-32||(r.runs.length===1&&r.b-r.a<16))throw Error("affine or width");
if(pairs.some(x=>!dyadic(x)))throw Error("one-pair case");
// Direct physical disjoint cross-turn check for a module with two double contacts.
function paths(i,j){let P=new Map,a=G.p[i],b=G.p[j];function r(v,m,l){if(v===b){P.set(m,l);return}for(let u of G.adj[v])if(!(m&(1n<<BigInt(u))))r(u,m|1n<<BigInt(u),l+1)}r(a,1n<<BigInt(a),0);return [...P]}
const crossPairs=[];
for(let p of [[[2,4],[3,5]],[[2,5],[3,4]]]){let S=new Set;for(let [a,x] of paths(...p[0]))for(let [b,y] of paths(...p[1]))if(!(a&b))S.add(x+","+y);
 if(!S.has("5,5"))throw Error("double-double turn");crossPairs.push({p,lengths:[...S].sort()})}
const special=loops.map(x=>x.M);let conflict=Object.values(N).flatMap(L=>special.map(M=>mask(L.flatMap(x=>M.map(y=>x+y+2)))));let conflictPairs=[];
for(let i=0;i<conflict.length;i++)for(let j=i;j<conflict.length;j++){let p=sum(conflict[i],conflict[j]),s=st(p);if(s.seed<0||s.width<6)throw Error("special pair seed");conflictPairs.push({i,j,...s})}
console.log(JSON.stringify({extremes,loops,pairSeeds,pool:pool.map(vals),pairRows,crossPairs,conflictPairs},null,2));
