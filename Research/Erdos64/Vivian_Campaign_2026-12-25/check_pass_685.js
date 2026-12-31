// Pass 685: physical degree bookkeeping for truncated decorated chains;
// fixtures can contain dyadic cycles, so this is not a search for counterexamples.
let checks=0,duplicate=0,merged=0,chains=0,twoBlocks=0,bothLeaf=0,longTail=0,shortCases=0,through=0,neutral=0,productive=0,shortSolved=0;
function assert(a,m){if(!a)throw Error(m)}
function make(){let N=0,E=[];const v=()=>N++;const edge=(a,b)=>E.push([a,b]);const chain=(a,b,L)=>{let q=[a];for(let i=1;i<L;i++)q.push(v());q.push(b);for(let i=1;i<q.length;i++)edge(q[i-1],q[i]);return q};
 return {v,edge,chain,E}}
function deg(E,u){return E.reduce((s,[a,b])=>s+(a===u||b===u?1:0),0)}
function restore(G,base,y,type){if(type===0){G.edge(base,y);return}let q=Array.from({length:4},()=>G.v());for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)G.edge(q[a],q[b]);G.edge(base,q[0]);G.edge(y,q[1]);if(type===2)G.edge(base,q[2]);if(type===3)G.edge(y,q[3])}
function piece(G,E,x,u,type,removeLeaf=true){let y=G.v(),W=new Set(E.flat()),A=E.slice(),start=G.E.length;for(const v of W)if(v!==x&&v!==u&&deg(E,v)===2)restore(G,v,y,type);A.push(...G.E.slice(start));if(removeLeaf&&deg(A,u)===1)A=A.filter(([a,b])=>a!==u&&b!==u);
 check(A,x,y)
}
function check(A,x,y){checks++;if(A.some(([a,b])=>(a===x&&b===y)||(b===x&&a===y))){duplicate++;return}let S=new Set(),V=new Set();for(let [a,b] of A){a=a===x?y:a;b=b===x?y:b;let k=a<b?a+","+b:b+","+a;if(S.has(k)){duplicate++;return}S.add(k);V.add(a);V.add(b)}
 let E=[...S].map(s=>s.split(",").map(Number)),d=[...V].map(v=>deg(E,v));assert(d.every(z=>z>=2)&&d.filter(z=>z===2).length<=1,"invalid one defect comparison "+JSON.stringify({A,x,y,d}));merged++;
}
for(let l=0;l<=5;l++)for(let r=0;r<=5;r++)for(let blocks=1;blocks<=3;blocks++)for(let gap=0;gap<=1;gap++)for(let type=0;type<=3;type++){
 let G=make(),x=G.v(),z=G.v(),a=x;let tails=[],bs=[],between=[];
 if(l){let u=G.v(),i=G.E.length;G.chain(x,u,l);tails[0]=G.E.slice(i);a=u}else tails[0]=[];
 for(let j=0;j<blocks;j++){let b=(j===blocks-1&&!r)?z:G.v(),i=G.E.length;G.chain(a,b,3);G.chain(a,b,3);bs.push({a,b,E:G.E.slice(i)});a=b;if(j+1<blocks&&gap){let c=G.v(),q=G.E.length;G.chain(a,c,1);between.push(G.E.slice(q));a=c}else if(j+1<blocks)between.push([])}
 if(r){let i=G.E.length;G.chain(a,z,r);tails[1]=G.E.slice(i)}else tails[1]=[];
 let core=G.E.slice();chains++;
 if(blocks>=2){let u=bs[0].b;piece(G,[...tails[0],...bs[0].E],x,u,type);piece(G,[...bs.at(-1).E,...tails[1]],z,bs.at(-1).a,type);twoBlocks++}
 else if(l&&r){piece(G,core,x,z,type);piece(G,core,z,x,type);bothLeaf++}
 else if(l>=3){piece(G,tails[0],x,bs[0].a,type);piece(G,core,z,x,type);longTail++}
 else if(r>=3){piece(G,tails[1],z,bs[0].b,type);piece(G,core,x,z,type);longTail++}
}
for(let l=1;l<=2;l++)for(let s=1;s<=5;s++)for(let type=0;type<=3;type++){
 let G=make(),x=G.v(),u=G.v(),z=G.v(),i=G.E.length;G.chain(x,u,l);let tail=G.E.slice(i);i=G.E.length;G.chain(u,z,s);let A=G.E.slice(i);i=G.E.length;G.chain(u,z,5);let B=G.E.slice(i);shortCases++;
 piece(G,B,z,u,type);
 if(s>=3){piece(G,A,z,u,type);productive++}
 else if([2,4].includes(l+s)){through++}
 else if(l===2){if(type===1)neutral++;else{piece(G,tail,x,u,type);shortSolved++}}
 else if(s===2){if(type===1)neutral++;else{piece(G,A,z,u,type);shortSolved++}}
 else throw Error("unclassified");
}
let priceBounds=0;for(let p=2001;p<=1000000;p+=71){let lower=.001875*p*p-p/48;assert(lower+1e-8>=p*p/540,"quadratic constant");assert(p*p/540-3>=p*p/600,"body constant");priceBounds++}
console.log(JSON.stringify({checks,duplicate,merged,chains,twoBlocks,bothLeaf,longTail,shortCases,through,productive,shortSolved,neutral,priceBounds},null,2));
