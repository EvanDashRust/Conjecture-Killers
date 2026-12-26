// Pass 225: arithmetic controls, rank-filter controls and a literal split-cycle replay.
function run() {
  const profiles=[];
  for(let d=0;d<=8;d++)for(let a=0;a<=d;a++)for(let b=0;b<=d-a;b++)for(let D=8;D<=4+a+b;D++){
    const k=Math.max(a,b);
    if(D-k+Math.max(3-k,0)>=8)profiles.push([d,a,b,D]);
  }
  if(JSON.stringify(profiles)!=="[[8,4,4,12]]")throw Error("deficit profile");
  function K(h){let k=1;while(k<h+1)k*=2;return k}
  const twoOther=[];
  for(let h=4;h<=14;h++){
    const k=K(h);
    // 16 K/h >= a+19/4+(K-1-h)+(h-3)/2+1/h
    const maxA=Math.floor((64*k-19*h-4*h*(k-1-h)-2*h*(h-3)-4)/(4*h));
    const minA=Math.max(11,h+7);
    if(minA<=maxA)twoOther.push({h,minA,maxA,minM:2*minA+3,maxM:2*maxA+3,conditionalMinA:Math.max(13,minA)});
  }
  function ranks(v,d,threshold,polyN){
    const survivors=[];let examined=0,zeroPassed=0;
    function visit(a,lo){
      if(a.length===v){
        examined++;
        const zeros=a.reduce((s,r)=>s+2**(d-r),0);
        if(zeros<threshold)return;
        zeroPassed++;
        if(a.slice(0,polyN).reduce((s,r)=>s+Math.min(2,r),0)<d)return;
        survivors.push(a.slice());return;
      }
      for(let r=lo;r<=d;r++){a.push(r);visit(a,r);a.pop()}
    }
    visit([],0);return {v,d,examined,zeroPassed,survivors}
  }
  const five=ranks(5,5,2*32+3,4);
  if(five.survivors.some(a=>a[0]!==0||a[1]!==1||a[2]<2))throw Error("five rank");
  const six=ranks(6,8,2*256+4,5);
  if(six.survivors.some(a=>a[0]!==0||a[1]!==2||a[2]!==2||a[3]!==2||a[4]!==2))throw Error("six rank");
  // Hard full-affine case: five V ranks, plus one injective rank-eight L map.
  const hard=ranks(5,8,2*256-36,5); // separate 5-of-6 polynomial uses rank-8 L if needed
  if(hard.survivors.some(a=>a[0]!==0||a[1]!==2||a[2]!==2||a[3]!==2))throw Error("hard rank");
  // A dyadic surviving a split but absent in the original must use both clones.
  // Exhaust the 3x3 bipartite graph, any nonempty subset of neighbors per clone.
  function cycles(adj) {
    const out=[];
    for(let s=0;s<adj.length;s++){
      function dfs(u,path,mask){
        for(const v of adj[u]){
          if(v===s&&path.length>=3&&path[1]<u){if((path.length&(path.length-1))===0)out.push(path.slice());continue}
          if(v<=s||(mask&(1<<v)))continue;
          dfs(v,path.concat(v),mask|(1<<v));
        }
      }
      dfs(s,[s],1<<s)
    }return out
  }
  function graph(n,edges){const a=Array.from({length:n},()=>[]);for(const [x,y] of edges){a[x].push(y);a[y].push(x)}return a}
  function has(g,x,y){return g[x].includes(y)}
  let tested=0,originalFree=0,splitDyadic=0,cyclesChecked=0,examples={};
  for(let mask=0;mask<512;mask++){
    const base=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(mask&(1<<(3*i+j)))base.push([i,3+j]);
    for(let a=1;a<8;a++)for(let b=1;b<8;b++){
      const left=[],right=[];for(let i=0;i<3;i++){if(a&(1<<i))left.push(i);if(b&(1<<i))right.push(3+i)}
      const orig=graph(7,base.concat(left.concat(right).map(x=>[x,6])));
      tested++;if(cycles(orig).length)continue;originalFree++;
      const split=graph(8,base.concat(left.map(x=>[x,6]),right.map(x=>[x,7])));
      const cs=cycles(split);if(cs.length)splitDyadic++;
      for(const p of cs){
        cyclesChecked++;
        if(!p.includes(6)||!p.includes(7))throw Error("missing clone");
        const i=p.indexOf(6), rot=p.slice(i).concat(p.slice(0,i)),j=rot.indexOf(7);
        const first=rot.slice(0,j),second=[6].concat(rot.slice(j+1));
        if(first.length%2!==1||second.length%2!==1||first.length<3||second.length<3||first.length+second.length!==p.length)throw Error("odd lengths");
        for(const q of [first,second])for(let k=0;k<q.length;k++)if(!has(orig,q[k],q[(k+1)%q.length]))throw Error("lift");
        if(first.slice(1).some(x=>second.slice(1).includes(x)))throw Error("intersect");
        const key=[first.length,second.length].sort().join("+");examples[key]=(examples[key]||0)+1;
      }
    }
  }
  return {profiles,twoOther,five,six,hard,split:{tested,originalFree,splitDyadic,cyclesChecked,examples}};
}
if(typeof module!=="undefined")module.exports=run;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));