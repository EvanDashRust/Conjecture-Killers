// Pass 551: two-image service controls. Physical unit rail coordinates.
let seed=551;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
let cases=0,groups=0,dups=0,cross=0,same=0,matched=0,selected=0;
for(let k=0;k<10000;k++){
 const n=20+rnd(181),Q=1<<(1+rnd(5));let q=1;while(q<=2*Q)q*=2;
 let st=[];for(let i=0;i<n;i++)if(rnd(10)>0)st.push({i,c:1<<rnd(1+Math.floor(Math.log2(Q))),g:-1});
 let shuffled=st.slice();for(let i=shuffled.length-1;i>0;i--){let j=rnd(i+1);[shuffled[i],shuffled[j]]=[shuffled[j],shuffled[i]]}
 let gid=0;for(let i=0;i<shuffled.length;){let s=1+rnd(2);for(let j=0;j<s&&i+j<shuffled.length;j++)shuffled[i+j].g=gid;gid++;i+=s}
 let by=new Map,gm=Array.from({length:gid},()=>[]);
 for(let a of st){for(let sign of [1,-1]){let x=sign===1?a.i+a.c:a.i-a.c+q;let rec={...a,sign,x};if(!by.has(x))by.set(x,[]);by.get(x).push(rec);gm[a.g].push(rec)}}
 let incidence=0;for(let g of gm){let uniq=new Set(g.map(x=>x.x));if(g.length-uniq.size>1)throw Error("more than one duplicate");dups+=g.length-uniq.size;incidence+=uniq.size}
 if(incidence<1.5*st.length)throw Error("incidence lower bound");
 const pairs=[];for(let [x,rs] of by){let unique=[...new Map(rs.map(r=>[r.g,r])).values()];for(let j=0;j+1<unique.length;j+=2){let a=unique[j],b=unique[j+1],len=a.c+b.c+Math.abs(a.i-b.i);if((len&(len-1))||len<4)throw Error("not dyadic");if(a.sign===b.sign)same++;else cross++;if(Math.abs(a.i-b.i)>q)throw Error("interval bound");pairs.push([a,b])}}
 if(pairs.length+1e-7<(incidence-(n+q))/2)throw Error("collision count");
 let used=new Set,good=[];for(let [a,b] of pairs)if(!used.has(a.g)&&!used.has(b.g)){used.add(a.g);used.add(b.g);good.push([a,b])}
 matched+=good.length;
 let intervals=[];for(let [a,b] of good){let l=Math.min(a.i,b.i),r=Math.max(a.i,b.i);if(intervals.some(([x,y])=>l<=y&&x<=r))continue;intervals.push([l,r])}selected+=intervals.length;
 groups+=gid;cases++;
}
console.log(JSON.stringify({cases,groups,dups,cross,same,matched,selected},null,2));
