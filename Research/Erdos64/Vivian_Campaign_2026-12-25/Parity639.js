// Pass 639: shortest parity path and smallest opposite-price reserve controls.
let seed=639;const rand=n=>{seed=(seed*1664525+1013904223)>>>0;return seed%n};
const assert=(x,m)=>{if(!x)throw Error(m)};
let paths=0,menus=0,prefixes=0,aggregates=0;
for(let z=0;z<1800;z++){
  const n=5+rand(5),adj=Array.from({length:n},()=>[]);
  function edge(a,b){if(!adj[a].includes(b)){adj[a].push(b);adj[b].push(a);}}
  for(let i=0;i<n-1;i++)edge(i,i+1);
  for(let i=0;i<n;i++)for(let j=i+2;j<n;j++)if(rand(5)===0)edge(i,j);
  let best=[null,null],p=[];
  function dfs(v,seen){p.push(v);if(v===n-1){let a=(p.length-1)%2;if(!best[a]||p.length<best[a].length)best[a]=p.slice();}
    else for(let w of adj[v])if(!(seen&(1<<w)))dfs(w,seen|(1<<w));p.pop();}
  dfs(0,1);if(!best[0]||!best[1])continue;
  let P=best[0].length<best[1].length?best[0]:best[1],Q=P===best[0]?best[1]:best[0];
  let ranks=new Map(P.map((v,i)=>[v,i])),last=0,candidates=[];
  for(let i=1;i<Q.length;i++)if(ranks.has(Q[i])){
    let a=ranks.get(Q[last]),b=ranks.get(Q[i]),span=Math.abs(b-a),r=i-last;
    assert(r>=span,"ordinary minimum is isometric");
    if((r-span)%2){
      let ear=Q.slice(last,i+1);if(a>b){[a,b]=[b,a];ear.reverse();}
      let route=P.slice(0,a).concat(ear,P.slice(b+1));
      assert(new Set(route).size===route.length,"proper ear produces actual simple route");
      candidates.push(route.length);
    }
    last=i;
  }
  assert(candidates.length&&Math.min(...candidates)===Q.length,"one-ear shortest opposite parity path");paths++;
}
function sumsets(list){let s=new Set([0]);for(let a of list){let t=new Set();for(let x of s)for(let y of a)t.add(x+y);s=t;}return s;}
for(let z=0;z<5000;z++){
  const n=2+rand(6),list=Array.from({length:n},()=>[...new Set(Array.from({length:2+rand(6)},()=>1+rand(35)))].sort((a,b)=>a-b));
  const target=rand(2),all=sumsets(list),valid=[...all].filter(x=>x%2===target);if(!valid.length)continue;
  const D=Math.min(...valid),mins=list.map(a=>a[0]),base=mins.reduce((a,b)=>a+b,0),selected=mins.slice();
  if(base!==D){let j=list.findIndex((a,i)=>a.includes(a[0]+D-base));assert(j>=0,"one parity-adjusted independent menu suffices");selected[j]=mins[j]+D-base;}
  assert(selected.filter((v,i)=>v>mins[i]).length<=1,"at most one nonminimum");
  const opp=list.map((a,i)=>a.find(x=>(x-selected[i])%2!==0)??Infinity);
  const m=Math.min(...opp),reserve=Number.isFinite(m)?opp.indexOf(m):-1;
  for(let Y of [Math.ceil(D/2),D,D+rand(30),D+35]){
    for(let i=0;i<n;i++)if(i!==reserve){
      const mapped=new Map();
      for(const v of list[i].filter(x=>x<=Y)){
        let t=D-selected[i]+v;
        if(t%2!==target){assert(reserve>=0&&opp[reserve]<=v,"least opposite price fits");
          t+=opp[reserve]-selected[reserve];}
        assert(all.has(t)&&t%2===target&&t<=D+2*Y,"valid parity-corrected prefix price");
        mapped.set(t,(mapped.get(t)||0)+1);
      }
      assert([...mapped.values()].every(c=>c<=2),"two-to-one prefix");prefixes++;
    }
  }
  const submenus=list.map((a,i)=>a.filter(v=>v===selected[i]||rand(2)===0));
  const indices=list.map((_,i)=>i).filter(i=>i!==reserve);
  let s=sumsets(indices.map(i=>submenus[i].map(v=>v-selected[i])));
  const mapped=new Map(),W=indices.reduce((a,i)=>a+Math.max(...submenus[i])-selected[i],0);
  for(const v of s){
    let t=D+v;if(t%2!==target){assert(reserve>=0,"reserve available for odd increment");t+=opp[reserve]-selected[reserve];}
    assert(all.has(t)&&t%2===target&&t<=2*(D+W),"affordable aggregate correction");
    mapped.set(t,(mapped.get(t)||0)+1);
  }
  assert([...mapped.values()].every(c=>c<=2),"aggregate multiplicity");aggregates++;menus++;
}
const result={paths,menus,prefixes,aggregates};if(typeof text==="function")text(result);else console.log(JSON.stringify(result));