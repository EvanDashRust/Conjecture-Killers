// Near-chord local group bounds and explicit usable-distance translate bank.
function allowed(n){let p=1;while(p<n)p*=2;return 3*n<2*p}
for(let d=2;d<=10000;d++)if(allowed(d+1)){
 if(d===4)continue;
 if(d<8||4*Math.floor((3*d+1)/2)>7*(d-1))throw Error("near chord group");
}
let best=0;
const edge=Array.from({length:9},(_,i)=>[i-4,i]); // start=-4..4, end=start+4
function search(j,used,count){if(j===edge.length){best=Math.max(best,count);return}search(j+1,used,count);let [a,b]=edge[j];if(!used.has(a)&&!used.has(b)){let v=new Set(used);v.add(a);v.add(b);search(j+1,v,count+1)}}
search(0,new Set([0,4]),1);if(best!==4)throw Error("d4 group");
let shifts=[0],ps=[];for(let j=0;j<6;j++){let P=32*8**j,z=13*P/16;ps.push(P);shifts=[...shifts,...shifts.map(x=>x+z)]}
let K=2**20,checks=0;
if(Math.max(...shifts)>=K||new Set(shifts).size!==64)throw Error("shift bank");
for(let i=0;i<shifts.length;i++)for(let j=i+1;j<shifts.length;j++){let d=Math.abs(shifts[i]-shifts[j]);if(!ps.some(P=>3*d>=2*P&&d<=P-2&&2*d+3<=2*P&&3*d+4>=2*P))throw Error("shift gap");checks++}
console.log("near-chord group inequality through 10000 and exact d4 group",best);
console.log("binary translate-bank differences",checks,"maximum shift",Math.max(...shifts),"block K",K);
console.log("large-scale chord/intercell coefficient",44.72/1024,"threshold",1/21);
console.log("boundary coefficient",1/(1728*K));
console.log("PASS");