// Pass 626 arithmetic and packing localization controls. Node.js.
const ok=(b,m)=>{if(!b)throw Error(m)};
const pc=n=>{let c=0;for(;n;n&=n-1)c++;return c};
let seed=192835;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
let stats={capLedgers:0,cubicCharge:0,balancedFixtures:0,graphs:0,nonemptyLocal:0,rawShells:0,positiveRestrictionLoss:0,protectedCases:0};
// Verify Cauchy and X^3 >= (h/16) * 4 h d^2 when Q>=h/16.
for(let k=0;k<30000;k++){let h=16+Math.floor(rnd()*100000),n=1+Math.floor(rnd()*20),Q=0,d=0,P=0;
 for(let i=0;i<n;i++){let q=Math.ceil(h/16)+Math.floor(rnd()*100000),e=1+Math.floor(rnd()*Math.min(10000,q));Q+=q;d+=e;P+=e*e*h/q}
 ok(P+1e-6>=h*d*d/Q,"Cauchy raw ledger");let X=Q+P,R=d*h;ok(X+1e-6>=h/16,"height");ok(X+1e-6>=2*d*Math.sqrt(h),"AMGM");
 ok(X*X*X+1e-3>=R*R/4,"cubic charge");stats.capLedgers++;stats.cubicCharge++}
// Exact scaling model: the numeric inequalities alone allow p~R^(2/3) per cap.
for(let m=4;m<=128;m++){let R=BigInt(m)**6n,h=BigInt(m)**4n,d=BigInt(m)**2n,q=h,e=d;
 let X=q+(e*e*h/q);ok(d*h==R&&X==2n*h,"balanced exponent");stats.balancedFixtures++}
function graph(n,es){let A=Array.from({length:n},()=>[]);for(let [s,t] of es){A[s].push(t);A[t].push(s)}return A}
function cycleMasks(A,L){let S=new Set;for(let s=0;s<A.length;s++){function dfs(v,M,p){for(let w of A[v]){if(w==s&&p>=L){S.add(M);continue}if(w>s&&!(M>>w&1))dfs(w,M|1<<w,p+1)}}dfs(s,1<<s,1)}return [...S]}
function packer(cycles){let memo=new Map([[0,[]]]);return function solve(M){if(memo.has(M))return memo.get(M);let b=M&-M,best=solve(M^b);for(let C of cycles)if((C&b)&&(C&M)==C){let rest=solve(M^C);if(rest.length+1>best.length)best=[C,...rest]}memo.set(M,best);return best}}
// Construct many private two-contact graph parts; root optimum arbitrary tie order.
for(let k=0;k<1500;k++){let groups=2,sizes=Array.from({length:groups},()=>6+Math.floor(rnd()*3)),n=sizes.reduce((a,b)=>a+b,0),all=(1<<n)-1,es=[],parts=[],base=0;
 for(let s of sizes){let V=0;for(let i=0;i<s;i++){V|=1<<(base+i);es.push([base+i,base+(i+1)%s])}es.push([base+2,base+s-1]);for(let i=0;i<s;i++)for(let j=i+2;j<s;j++)if(!(i==0&&j==s-1)&&!(i==2&&j==s-1)&&rnd()<0.12)es.push([base+i,base+j]);parts.push({V,poles:(1<<base)|(1<<(base+1))});base+=s}
 // only poles leave a part, can connect arbitrary other part poles
 for(let i=0;i<groups;i++)for(let j=i+1;j<groups;j++)for(let s=0;s<n;s++)if(parts[i].poles>>s&1)for(let t=0;t<n;t++)if((parts[j].poles>>t&1)&&rnd()<0.48)es.push([s,t]);
 let A=graph(n,es),cy=cycleMasks(A,4),solve=packer(cy),Z=Math.floor(rnd()*(1<<n))&Math.floor(rnd()*(1<<n))&Math.floor(rnd()*(1<<n)),P=solve(all&~Z),shortCut=5,used=new Set;stats.graphs++;
 for(let {V,poles} of parts){let open=V&~poles&~Z,Q=P.filter(C=>(C&open)==C),local=solve(open);
 ok(local.length<=Q.length+2,"two-contact replacement");if(local.length)stats.nonemptyLocal++;if(local.length>Q.length)stats.positiveRestrictionLoss++;
 // Here we also compare a local band packing, not merely a local max.
 let band=packer(cy.filter(C=>pc(C)<=shortCut))(open);ok(band.length<=Q.length+2,"band replacement");
 // Any selected old short cycles hit by a reserved bank count at most its vertices.
 let reserve=Math.floor(rnd()*(1<<n))&open,Qshort=Q.filter(C=>pc(C)<=shortCut),survive=Qshort.filter(C=>!(C&reserve));ok(Qshort.length-survive.length<=pc(reserve),"reserve loss");
 for(let C of Qshort){ok(!used.has(C),"no global member reuse");used.add(C)}
 stats.rawShells++;stats.protectedCases++}
 ok(used.size<=P.filter(C=>pc(C)<=shortCut).length,"global short accounting")}
// An explicit maximum tie with one parent member crossing a two-pole shell.
let A=graph(8,[[2,3],[3,4],[4,5],[5,2],[0,2],[1,4],[0,6],[6,7],[7,1]]),cy=cycleMasks(A,4),solve=packer(cy),all=255,open=(1<<2)|(1<<3)|(1<<4)|(1<<5),C=(1<<0)|(1<<1)|(1<<2)|(1<<3)|(1<<4)|(1<<6)|(1<<7);
ok(cy.includes(C)&&solve(all).length==1&&solve(open).length==1&&(C&open)!=C,"positive deficit tie");stats.positiveRestrictionLoss++;
ok(stats.nonemptyLocal>100,"nonvacuous protected local controls");
console.log(JSON.stringify(stats));
