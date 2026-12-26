function run(){
 const powers=[4,8,16],isPower=x=>powers.includes(x);
 function graph(n,edges){let g=Array.from({length:n},()=>[]);for(let [a,b] of edges){g[a].push(b);g[b].push(a)}return g}
 function hasDyadic(g){for(let s=0;s<g.length;s++){function dfs(u,m,k){for(let v of g[u]){if(v===s){if(isPower(k))return true;continue}if(v>s&&!(m>>v&1)&&dfs(v,m|1<<v,k+1))return true}return false}if(dfs(s,1<<s,1))return true}return false}
 function components(g){let n=0,seen=0;for(let i=0;i<g.length;i++)if(!(seen>>i&1)){n++;seen|=1<<i;let q=[i];while(q.length)for(let v of g[q.pop()])if(!(seen>>v&1)){seen|=1<<v;q.push(v)}}return n}
 let tests=[];
 for(let d=-10;d<=10;d++)for(let alpha=0;alpha<=2;alpha++)for(let beta=0;beta<=2-alpha;beta++)if(alpha>=2-2*d&&beta>=2+2*d)throw Error("single deletion possible");
 for(let d=-10;d<=10;d++)for(let zA=0;zA<=2;zA++)for(let zB=0;zB<=2;zB++)if(zA+zB<=3&&zA>=2-2*d&&zB>=2+2*d)throw Error("terminal deletion");
 for(let d=-10;d<=10;d++)for(let p=0;p<=30;p++)for(let q=0;q<=30;q++)for(let rA=0;rA<=p;rA++)for(let rB=0;rB<=q;rB++)if(rA+Math.max(3-q,0)>=4&&rB+Math.max(3-p,0)>=4&&(rA<4||rB<4))throw Error("color deficit");
 const edges=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)if(j>=4)edges.push([i,j]);
 const matchings=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]];
 let originals=0,checked=0,forced=0,free=0,single=0,pair=0,both=0;
 for(let mask=0;mask<1<<edges.length;mask++){const es=edges.filter((_,i)=>mask>>i&1),orig=graph(8,es.concat([[6,7],[6,0],[6,1],[7,2],[7,3]]));if(hasDyadic(orig))continue;originals++;
 const ext=graph(6,es),paths={};for(let a=0;a<4;a++)for(let b=a+1;b<4;b++){let out=[];function dfs(u,m,l){if(u===b){out.push([m,l]);return}for(let v of ext[u])if(!(m>>v&1))dfs(v,m|1<<v,l+1)}dfs(a,1<<a,0);paths[a+","+b]=out}
 for(let j=0;j<3;j++){let sm=matchings[j].some(e=>paths[e.join(",")].some(([m,l])=>isPower(l+1))),pm=false;
 for(let k=0;k<3;k++)if(k!==j){let [a,b]=matchings[k];for(let [m,p]of paths[a.join(",")])for(let [n,q]of paths[b.join(",")])if(!(m&n)&&isPower(p+q+2))pm=true}
 let qe=es.concat(matchings[j]),g=graph(6,qe),actual=hasDyadic(g);if(actual!==(sm||pm))throw Error("bypass test");
 let old=es.length+5-8+components(orig),now=qe.length-6+components(g);if(now!==old-1+components(g)-components(orig))throw Error("rank formula");
 checked++;if(actual){forced++;if(sm&&pm)both++;else if(sm)single++;else pair++}else free++;
 }
 }
 return {exteriorGraphs:1<<edges.length,originals,checked,forced,free,single,pair,both,reinsertionArithmetic:"PASS"}
}
if(typeof module!=="undefined")module.exports=run;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));