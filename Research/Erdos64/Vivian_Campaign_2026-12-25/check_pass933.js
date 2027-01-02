// Finite conservative C8 gap/turn inventory for signed diagonal-cell comparisons.
const assert=(a,m)=>{if(!a)throw Error(m)};
const X=["B","U","Z"],C={};
for(const type of X){
 const names=["v","p","w","c","b","s","y",...(type==="U"?["u"]:type==="Z"?["z"]:[])],g=names.map(()=>[]);
 const e=(a,b)=>{let i=names.indexOf(a),j=names.indexOf(b);g[i].push(j);g[j].push(i);};
 for(let i=0;i<5;i++)e(names[i],names[(i+1)%5]);e("v","s");e("b","y");if(type==="U"){e("u","p");e("u","w");}if(type==="Z"){e("z","c");e("z","w");}
 const roots=type==="B"?["p","c","w"]:type==="U"?["v","p","c","w","u"]:["p","c","w","b","z"];
 function lens(a,b){let z=names.indexOf(b),P=new Set();function f(q){if(q.at(-1)===z){P.add(q.length-1);return;}for(let x of g[q.at(-1)])if(!q.includes(x)&&(x!==5&&x!==6||x===z))f(q.concat(x));}f([names.indexOf(a)]);return [...P];}
 let pairs=[],leg={};
 for(const a of roots){leg[a]=[[],[]];for(let h=0;h<2;h++){
  if(a==="v"||a==="b"){if(a==="v"&&h===0||a==="b"&&h===1)leg[a][h]=[1];continue;}
  const q=new Set(lens(a,h?"y":"s"));for(const x of lens(a,h?"s":"y"))for(const r of [3,6])q.add(x+r);
  leg[a][h]=Array.from({length:7},(_,i)=>i+2).filter(d=>![...q].some(t=>[4,8,16,32].includes(d+t)));
 }
 for(const b of roots){if(a===b&&(a==="v"||a==="b"))continue;pairs.push({in:a,out:b,menu:a===b?[0]:lens(a,b)});}
 }
 C[type]={pairs,leg};
}
let mode=0;
function gap(A,a,B,b){
 const out=[];
 if(mode!==2&&a===b&&(a==="p"||a==="c"))out.push([3,0]);
 for(let h=0;h<2;h++)for(const x of C[A].leg[a][h])for(const y of C[B].leg[b][h])if(x+y<=8&&(!mode||x!==2&&y!==2))out.push([x+y,1<<h]);
 for(let h=0;h<2;h++)for(const x of C[A].leg[a][h])for(const y of C[B].leg[b][1-h])for(let z=3;z<=8;z++)if(x+y+z<=8&&(!mode||x!==2&&y!==2))out.push([x+y+z,3]);
 return [...new Map(out.map(x=>[x.join(","),x])).values()];
}
let stats={},examples={},all=0,survive=0;
function visit(k){
 const types=[],pairs=[];
 function go(i){
  if(i<k){for(let t of (mode===1?["B"]:mode===2?["U","Z"]:X)){types.push(t);for(let q of C[t].pairs){pairs.push(q);go(i+1);pairs.pop();}types.pop();}return;}
  let G=types.map((t,i)=>gap(t,pairs[i].out,types[(i+1)%k],pairs[(i+1)%k].in));
  if(G.some(a=>!a.length))return;
  const used=[];function f(i,sum,mask){if(i===k){if(sum!==8)return;all++;
   let S=new Set([0]);for(const a of pairs)S=new Set([...S].flatMap(x=>a.menu.map(y=>x+y)));
   if(S.has(8)||S.has(0))return;survive++;
   const n=pairs.filter(x=>x.in!==x.out).length;const key=[k,n,mask,used.map(x=>x[0]).sort((a,b)=>a-b).join("-")].join("/");
   stats[key]=(stats[key]||0)+1;if(!examples[key])examples[key]={types:types.slice(),pairs:pairs.map(x=>x.in+x.out),gaps:used.slice(),sum:[...S].sort((a,b)=>a-b)};
   return;}
   for(const x of G[i])if(sum+x[0]<=8&&!(mask&x[1])){used.push(x);f(i+1,sum+x[0],mask|x[1]);used.pop();}
  }f(0,0,0);
 }
 go(0);
}
visit(2);visit(3);const inventory={all,survive,stats,examples};mode=1;all=0;visit(2);visit(3);assert(all===0,"bare multi-cell C8");mode=2;all=0;visit(2);visit(3);assert(all===0,"collared multi-cell C8");console.log(JSON.stringify({inventory,bareMulti:0,collaredMulti:0}));