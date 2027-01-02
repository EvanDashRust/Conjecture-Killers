// Pass 907: physical theta/cap ledgers and exact arithmetic controls.
// Fixtures test geometry, NOT dyadic-free minima or Mabel's signed inputs.
const ok=(x,m)=>{if(!x)throw Error(m)};
function graph(){return {n:0,e:[],v(){return this.n++},add(a,b){ok(a!==b,'loop');ok(!this.e.some(([x,y])=>x===a&&y===b||x===b&&y===a),'parallel');this.e.push([a,b])}}}
function adj(g){const a=Array.from({length:g.n},()=>[]);for(const [x,y] of g.e){a[x].push(y);a[y].push(x)}return a}
function paths(g,s,t){const a=adj(g),out=new Set(),seen=new Set([s]);function walk(v,d){if(v===t){out.add(d);return}for(const w of a[v])if(!seen.has(w)){seen.add(w);walk(w,d+1);seen.delete(w)}}walk(s,0);return out}
function cycles(g){const a=adj(g),out=new Set();for(let s=0;s<g.n;s++){const seen=new Set([s]);function walk(v,d){for(const w of a[v]){if(w===s&&d>=2){out.add(d+1);continue}if(w>s&&!seen.has(w)){seen.add(w);walk(w,d+1);seen.delete(w)}}}walk(s,0)}return out}
function same(a,b){return a.size===b.size&&[...a].every(x=>b.has(x))}
function join(a,b,shift=0){const c=new Set();for(const x of a)for(const y of b)c.add(x+y+shift);return c}
const pairs=[[0,1],[0,2],[1,2]];
function makeSide(shape,mod){
 const g=graph(),p=[g.v(),g.v(),g.v()];
 // Different connected cores; all original core ports have degree >=2.
 if(shape===0){g.add(p[0],p[1]);g.add(p[1],p[2]);g.add(p[2],p[0])}
 else {const t=g.v();for(let i=0;i<3;i++)g.add(t,p[i]);g.add(p[0],p[1]);g.add(p[1],p[2]);g.add(p[2],p[0])}
 const tips=[];
 for(let i=0;i<3;i++){const s=g.v(),t=g.v(),u=g.v(),v=g.v();for(const [x,y] of [[s,u],[s,v],[t,u],[t,v],[u,v]])g.add(x,y);
 if((mod>>i)&1){g.add(p[i],t);tips.push(s)}else{g.add(p[i],s);tips.push(t)}}
 return {g,tips};
}
function cap(S,mask){const g=graph(),mp=[],center=g.v();for(let v=0;v<S.g.n;v++){const i=S.tips.indexOf(v);mp[v]=i>=0&&!(mask>>i&1)?center:g.v()}
 for(const [u,v] of S.g.e)g.add(mp[u],mp[v]);for(let i=0;i<3;i++)if(mask>>i&1)g.add(center,mp[S.tips[i]]);
 return g}
let caps=0,old=0,pathsCount=0,overlap=0;
for(let l=0;l<4;l++)for(let r=0;r<4;r++){
 const L=makeSide(l%2,l),R=makeSide(r%2,r),CL=cycles(L.g),CR=cycles(R.g);
 const PL=pairs.map(([i,j])=>paths(L.g,L.tips[i],L.tips[j])),PR=pairs.map(([i,j])=>paths(R.g,R.tips[i],R.tips[j]));
 const host=graph();for(let i=0;i<L.g.n+R.g.n;i++)host.v();for(const e of L.g.e)host.add(...e);for(const [x,y] of R.g.e)host.add(x+L.g.n,y+L.g.n);for(let i=0;i<3;i++)host.add(L.tips[i],R.tips[i]+L.g.n);
 const predicted=new Set([...CL,...CR]);
 for(let k=0;k<3;k++){for(const v of join(PL[k],PR[k],2))predicted.add(v);pathsCount+=PL[k].size+PR[k].size}
 ok(same(cycles(host),predicted),'host cycles');old++;
 for(let m=0;m<8;m++){
  const a=cap(L,m),b=cap(R,m^7),la=new Set(CL),rb=new Set(CR);
  for(let k=0;k<3;k++){const [i,j]=pairs[k],s=(m>>i&1)+(m>>j&1);for(const p of PL[k])la.add(p+s);for(const p of PR[k])rb.add(p+2-s);
   for(const p of PL[k])for(const q of PR[k])if(p+s===q+2-s){ok(predicted.has(2*(p+s)),'equal cap witness');overlap++}}
  ok(same(cycles(a),la)&&same(cycles(b),rb),'cap cycles');ok(adj(a).every(x=>x.length>=3)&&adj(b).every(x=>x.length>=3),'cap degrees');ok(a.n<host.n&&b.n<host.n,'strict order');caps+=2;
 }
}
let metrics=[];for(let a=1;a<=11;a++)for(let b=1;b<=11;b++)for(let c=1;c<=11;c++)if(a+b>=c&&a+c>=b&&b+c>=a)metrics.push([a,b,c]);
let metricChecks=0;for(const a of metrics)for(const b of metrics){const A=Math.max(...a),B=Math.max(...b);ok(a.some((v,i)=>2*v>=A&&2*b[i]>=B),'common diameter pair');metricChecks++}
let controls=0,windows=0,scales=0;
const pow2=k=>1n<<BigInt(k);
for(const h0 of [4,8,50,1000,1000000]){
 const h=BigInt(h0),C=32n*h+8n;let k=0;while(pow2(k)<64n*C)k++;
 const A=[pow2(k),pow2(k+4)],B=[pow2(k+8),pow2(k+12)];
 const menu=D=>[D-C,8n*D/5n];
 for(const x of A)for(const y of B){const [a,b]=menu(x),[c,d]=menu(y),lo=a+c+2n,hi=b+d+12n*h+2n;ok(lo>y&&hi<2n*y,'old safe window');windows++}
 // Each cut leaves at least one ordinary piece per arm on each side; price
 // costs for a two-arm pair are <= 6h+2 on either side. Every shift 0..2
 // is served at its own side power, independently of the cut position.
 for(const D of [...A,...B])for(const cost of [0n,1n,2n,h,3n*h,6n*h+2n])for(let s=0n;s<=2n;s++){const [a,b]=menu(D);ok(a<=D-cost-s&&D-cost-s<=b,'cap witness window');controls++}
 // Central-gap shape on both sides, just an arithmetic screen.
 for(const M of [A,B]){const a=menu(M[0])[1],b=menu(M[1])[0],P=menu(M[1])[1],W=P-b;ok(8n*P<=16n*a+23n*W+40n,'gap shape');scales++}
}
console.log('physical hosts',old,'cap graphs',caps,'pair menu entries',pathsCount,'equal witness lifts',overlap);
console.log('metric triples',metrics.length,'paired checks',metricChecks);
console.log('synthetic cap windows',controls,'old safe windows',windows,'gap shape checks',scales);
console.log('PASS: physical interface and exact numerical controls; no graph existence or signed-input certification.');
