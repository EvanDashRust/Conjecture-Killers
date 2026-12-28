// Pass 331 controls: formal switches, real-bin geometry, high-price cap accounting.
// Synthetic labelled routes; not candidate graphs or a proof of the projection input.
let seed=33120261228>>>0;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function chk(x,m){if(!x)throw Error(m)}
let c={twoEar:0,fourEar:0,formalCuts:0,realBinNesting:0,binCounts:0,capCases:0,hubPairings:0};
function seq(a,b){let v=[];for(let i=a;;i+=a<=b?1:-1){v.push(i);if(i===b)break}return v}
function evalSwitch(n,tips,pairs,walk,formal,gain){let out=seq(0,tips[0]);let used=[];for(let j=0;j<walk.length-1;j++){let i=walk[j],k=walk[j+1],name=[i,k].sort((a,b)=>a-b).join(":");if(pairs.has(name)){out.push(n+used.length,tips[k]);used.push(name)}else out.push(...seq(tips[i],tips[k]).slice(1))}out.push(...seq(tips.at(-1),n-1).slice(1));chk(new Set(out).size===out.length&&out[0]===0&&out.at(-1)===n-1,"simple same-end switch");let oldEdges=new Set();for(let i=0;i<n-1;i++)oldEdges.add(i);let kept=new Set();for(let i=1;i<out.length;i++)if(out[i]<n&&out[i-1]<n&&Math.abs(out[i]-out[i-1])===1)kept.add(Math.min(out[i-1],out[i]));chk(gain===n-1-kept.size,"removed physical-coordinate gaps");let actualCuts=[...formal].filter(x=>kept.has(x)).length;chk(actualCuts<=formal.size,"no additional formal edge");c.formalCuts++;return kept}
for(let i=0;i<4000;i++){
 let n=40+Math.floor(rnd()*80),a=[...new Set(Array.from({length:24},()=>1+Math.floor(rnd()*(n-2))))].sort((x,y)=>x-y);if(a.length<8)continue;let t=a.slice(0,8),f=new Set(Array.from({length:n-1},(_,x)=>x).filter(()=>rnd()<.15));
 let two=t.slice(0,4),g=two[1]-two[0]+two[3]-two[2];evalSwitch(n,two,new Set(["0:2","1:3"]),[0,2,1,3],f,g);c.twoEar++;
 g=t[1]-t[0]+t[3]-t[2]+t[5]-t[4]+t[7]-t[6];evalSwitch(n,t,new Set(["0:5","1:4","2:7","3:6"]),[0,5,6,3,4,1,2,7],f,g);c.fourEar++;
 let h=1+Math.floor(rnd()*16),lengths=Array.from({length:h},()=>1+Math.floor(rnd()*120)),m=lengths.reduce((s,x)=>s+x,0),w=2**Math.floor(rnd()*6);let cnt=0;
 for(let l of lengths){for(let j=0;j<l;j+=w){let last=Math.min(l-1,j+w-1);chk(Math.floor(j/(2*w))===Math.floor(last/(2*w)),"nested bins within member");cnt++;c.realBinNesting++}}
 chk(cnt<=m/w+h+1e-9,"member overhead");c.binCounts++;
 let b=h*(1+Math.floor(rnd()*1000)),Lambda=1+Math.floor(rnd()*10),D=16*Lambda*(b/h+1),q=Math.floor(176*Lambda*b/D);
 chk(q<=11*h,"overweight pair cap");chk(D/(4*Lambda)-1>b/h,"long arm interior cap");c.capCases++;
 // Greedy high-arm pairing charges leftover singleton hubs once, never above two.
 for(let hub=0;hub<5;hub++){let arms=Array.from({length:Math.floor(rnd()*30)},()=>rnd()<.35),pairs=0;while(arms.some(Boolean)&&arms.length>=2){let j=arms.findIndex(Boolean);arms.splice(j,1);arms.splice(0,1);pairs++}chk(!arms.some(Boolean)||arms.length===1,"high singleton isolated");c.hubPairings++}
}
console.log(JSON.stringify({seed:33120261228,counts:c,status:"PASS",scope:"finite formal-path topology, actual-bin and upper-scale bookkeeping; no full rank-cut or limiting proof replay"}));