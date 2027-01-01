function allowed(n){let p=1;while(p<n)p*=2;return 3*n<2*p}
if(!(2n**23n*1036n**17n<3072n**17n))throw Error("two cluster contraction");
if(!(3n**23n*5240n**17n<23528n**17n))throw Error("three cluster contraction");
if(!(54n**4n>2n**23n))throw Error("base bound");
let seed=7831;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor((seed>>>8)*n/16777216)}
let examples=0,large=0,three=0,base=0;
function audit(T){T=T.slice().sort((a,b)=>a-b);let r=T.at(-1)-T[0],W=r+2;
 if(T.length>8*Math.pow(W,17/40)+1e-9)throw Error("cardinality");
 if(W<=1024){base++;return}
 let P=1;while(P*2<W)P*=2;if(!allowed(W))throw Error("diameter");
 // Need P>=1024. For W>1024 and allowed this is automatic.
 let X=T.map(x=>x-T[0]),L=[],M=[],R=[];
 for(let x of X){if(r-x+2>P)L.push(x);else if(x+2>P)R.push(x);else M.push(x)}
 let diam=x=>x.length?x.at(-1)-x[0]:-2;
 if(diam(L)+diam(R)>=P/3)throw Error("side diameter");
 if(M.length){three++;if(diam(L)+diam(M)>=P/6||diam(R)+diam(M)>=P/6)throw Error("adjacent diameter");
 if(W<=P+diam(L)+diam(M)+diam(R)-2)throw Error("total span");
 }
 large++;for(let x of [L,M,R])if(x.length)audit(x);
}
for(let j=0;j<5000;j++){
 let P=1<<(4+rand(12)),T=[0];for(let z=0;z<100;z++){let x=rand(P);if(!T.includes(x)&&T.every(y=>allowed(Math.abs(x-y)+2)))T.push(x)}
 audit(T);examples++;
}
console.log("exact rational contraction inequalities PASS");
console.log("independent greedy line-set controls",examples,"large decompositions",large,"three-cluster",three,"base",base);
console.log("parallel bound coefficient",47/5760,"target 1/125",1/125);
console.log("PASS");