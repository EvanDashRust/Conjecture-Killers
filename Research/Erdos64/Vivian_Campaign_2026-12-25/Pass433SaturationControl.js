// Pass 433 raw saturation optimization control. Synthetic finite grammar only.
const assert=(b,m)=>{if(!b)throw Error(m)};
const norm=A=>[...new Set(A)].sort((a,b)=>a-b);
const sum=(A,B,c)=>norm(A.flatMap(x=>B.map(y=>x+y+c)));
const key=A=>A.join(','),cap=18;
const A=[2,3,6],B=sum(A,A,0),C=sum(B,A,0);
const base=[{A,n:9},{A,n:13},{A:[3,4,7],n:10},{A:B,n:44},{A:C,n:60}];
function addAll(M,A,n){if(A.at(-1)>cap)return;let a=key(A);if(!M.has(a))M.set(a,new Set());M.get(a).add(n)}
function addMin(M,A,n){if(A.at(-1)>cap)return;let a=key(A);if(!M.has(a)||M.get(a)>n)M.set(a,n)}
const decode=a=>a.split(',').map(Number);
let full=new Map(),min=new Map(),rounds=0,checks=0,improvements=0,largestRaw=0;
for(;;){
let prev=new Map(min),priorFull=new Map([...full].map(([a,S])=>[a,new Set(S)]));
for(let x of base){addAll(full,x.A,x.n);addMin(min,x.A,x.n)}
for(let [a,S] of priorFull){let X=decode(a),U=norm([1,...X.map(x=>x+2)]);if(U.at(-1)<=cap)for(let n of S)addAll(full,U,n+2);
for(let [b,T] of priorFull){let Y=decode(b);for(let c of [0,1]){if(X.at(-1)+Y.at(-1)+c>cap)continue;let Z=sum(X,Y,c);for(let n of S)for(let m of T)addAll(full,Z,n+m+c+1)}}}
for(let [a,n] of prev){let X=decode(a),U=norm([1,...X.map(x=>x+2)]);addMin(min,U,n+2);for(let [b,m] of prev){let Y=decode(b);for(let c of [0,1])if(X.at(-1)+Y.at(-1)+c<=cap)addMin(min,sum(X,Y,c),n+m+c+1)}}
assert(min.size===full.size,'menu support mismatch');let raw=0;for(let [a,S] of full){assert(min.get(a)===Math.min(...S),'min order mismatch');checks++;raw+=S.size;if(prev.has(a)&&min.get(a)<prev.get(a))improvements++}largestRaw=Math.max(largestRaw,raw);
rounds++;let stable=prev.size===min.size&&[...prev].every(([a,n])=>min.get(a)===n);if(stable)break;assert(rounds<30,'unexpected failure to saturate')}
assert(improvements>0,'no late cheaper representation');
assert(min.get(key(B))<44,'hidden cheaper body');assert(min.get(key(C))<60,'propagated improvement');
const result={rounds,menus:min.size,checks,lateOrderImprovements:improvements,largestRawOrderRecords:largestRaw,baseBOrder:44,bestBOrder:min.get(key(B)),baseCOrder:60,bestCOrder:min.get(key(C)),scope:"synthetic bounded grammar, exact menu/min-order compression only"};if(typeof text==="function")text(result);else console.log(JSON.stringify(result));