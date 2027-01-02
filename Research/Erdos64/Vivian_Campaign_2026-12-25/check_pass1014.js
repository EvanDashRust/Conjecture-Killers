// Pass 1014 exact eight-label switch certificate.
"use strict";
function* matchings(A){if(!A.length){yield [];return;}for(let i=1;i<A.length;i++)for(const m of matchings(A.filter((_,j)=>j!==0&&j!==i)))yield [[A[0],A[i]],...m];}
function cycle(E){if(!E.length)return false;let d=new Map();for(const [a,b] of E){if(!d.has(a))d.set(a,[]);if(!d.has(b))d.set(b,[]);d.get(a).push(b);d.get(b).push(a);}if([...d.values()].some(a=>a.length!==2))return false;const q=[E[0][0]],seen=new Set();while(q.length){const a=q.pop();if(seen.has(a))continue;seen.add(a);q.push(...d.get(a));}return seen.size===d.size;}
function circle(N){return Array.from({length:N},(_,i)=>[i,(i+1)%N]);}
function arc(N,x,y){let a=[];for(let z=x;z!==y;z=(z+1)%N)a.push(z);return a;}
function routes(N,sub){const R=Array.from({length:N},(_,i)=>i).filter(i=>Math.floor(i/sub)%2===0);return [R,Array.from({length:N},(_,i)=>i).filter(i=>Math.floor(i/sub)%2===1)];}
function toggle(C,R,I,M,E){const t=new Set(R);for(const e of I)t.has(e)?t.delete(e):t.add(e);return cycle([...t].map(i=>C[i]).concat(M,E));}
function orbitKey(M){const keys=[];for(let i=0;i<8;i++)for(const s of [-1,1])keys.push(M.map(e=>e.map(v=>(s*v+i+8)%8).sort((a,b)=>a-b).join("")).sort().join(" "));return keys.sort()[0];}
function assert(b,s){if(!b)throw Error(s);}
function switchPair(C,R,M,E,F){
 const N=C.length,[x,y,z,w]=[...E,...F].sort((a,b)=>a-b);
 if(new Set([...E,...F]).size!==4||!(E.includes(x)&&E.includes(z)||F.includes(x)&&F.includes(z)))return null;
 const A=[arc(N,x,y).concat(arc(N,z,w)),arc(N,y,z).concat(arc(N,w,x))];
 return R.some(P=>A.some(I=>toggle(C,P,I,M,[E,F])));
}
function run(){
 const groups={},rows=[],C=circle(16),R=routes(16,2),counts={allMatchings:0,valid:0,singleCases:0,singleToggles:0,hubCross:0,interiorCross:0,interiorCrossFailures:0,sameColorNested:0};
 for(const M of matchings([0,1,2,3,4,5,6,7])){counts.allMatchings++;const N=M.map(e=>e.map(v=>v*2));if(!R.every(x=>cycle(x.map(i=>C[i]).concat(N))))continue;counts.valid++;const key=orbitKey(M);groups[key]=(groups[key]??0)+1;}
 assert(JSON.stringify(Object.entries(groups).sort())===JSON.stringify([["02 14 36 57",8],["02 15 36 47",8],["02 15 37 46",4]]),"orbit list");
 const expected=[
   {key:"02 14 36 57",ii:[],ia:[[0,4],[1,4],[2,6],[3,1],[3,6],[4,1],[5,3],[6,3]]},
   {key:"02 15 36 47",ii:[[2,5],[3,6],[4,7]],ia:[[0,5],[1,5],[2,5],[2,6],[3,6],[3,7],[4,0],[4,2],[4,7],[5,0],[5,2],[5,3],[6,3],[6,4],[7,4],[7,5]]},
   {key:"02 15 37 46",ii:[[0,4],[0,5],[1,4],[1,5]],ia:[[0,4],[0,5],[0,6],[1,4],[1,5],[1,6],[2,5],[3,1],[4,0],[4,1],[4,2],[5,0],[5,1],[5,2],[6,1],[7,5]]}
 ];
 const order=x=>JSON.stringify(x.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]));
 for(let c=0;c<expected.length;c++){
   const ex=expected[c],M0=ex.key.split(" ").map(a=>a.split("").map(Number)),M=M0.map(e=>e.map(x=>2*x)),ii=[],ia=[];
   for(let x=0;x<16;x++)for(let y=x+1;y<16;y++){
     if(!(x%2||y%2))continue;counts.singleCases++;
     let good=false;for(const P of R)for(const I of [arc(16,x,y),arc(16,y,x)]){counts.singleToggles++;if(toggle(C,P,I,M,[[x,y]]))good=true;}
     if(!good){if(x%2&&y%2)ii.push([(x-1)/2,(y-1)/2]);else{const [a,b]=x%2?[x,y]:[y,x];ia.push([(a-1)/2,b/2]);}}
   }
   assert(order(ii)===order(ex.ii)&&order(ia)===order(ex.ia),"single table");
   if(c===0){
     const E=ia.map(([a,b])=>[2*a+1,2*b]),bad=[],mat=E.map(()=>E.map(()=>false));
     for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++)if(switchPair(C,R,M,E[i],E[j])){mat[i][j]=mat[j][i]=true;counts.hubCross++;bad.push([ia[i],ia[j]]);}
     let max=0,winners=[];for(let mask=0;mask<1<<E.length;mask++){const I=E.map((_,i)=>i).filter(i=>mask>>i&1);if(new Set(I.map(i=>ia[i][0])).size!==I.length||I.some((a,i)=>I.slice(i+1).some(b=>mat[a][b])))continue;if(I.length>max){max=I.length;winners=[];}if(I.length===max)winners.push(I.map(i=>ia[i]));}
     assert(max===4&&winners.length===7,"hub macro packing");rows.push({key:ex.key,ii,ia,acceptedHubCross:bad,maxMacroRuns:max,winners});
   } else {
     const C2=circle(24),R2=routes(24,3),M2=M0.map(e=>e.map(x=>3*x)),summary={};
     for(let i=0;i<ii.length;i++)for(let j=i;j<ii.length;j++)for(let mask=0;mask<16;mask++){
       const E=ii[i].map((x,z)=>3*x+1+(mask>>z&1)),F=ii[j].map((x,z)=>3*x+1+(mask>>(z+2)&1));const res=switchPair(C2,R2,M2,E,F);
       if(res===null)continue;
       counts.interiorCross++;
       if(!res)counts.interiorCrossFailures++;
       const k=String(i)+","+String(j),a=summary[k]??=[0,0];a[res?0:1]++;
       if(c===1||ii[i][0]%2!==ii[i][1]%2||ii[j][0]%2!==ii[j][1]%2)assert(res,"reference-pair universal crossing");
     }
     if(c===2)for(const [a,b] of ii.filter(e=>e[0]%2===e[1]%2)){
       const x=3*a+1,y=3*a+2,z=3*b+1,w=3*b+2;
       assert(toggle(C2,R2[a%2],[x,z],M2,[[x,w],[y,z]]),"nested same-color savings switch");
       counts.sameColorNested++;
     }
     rows.push({key:ex.key,ii,ia,crossTable:summary});
   }
 }
 assert(counts.allMatchings===105&&counts.valid===20&&counts.singleCases===276&&counts.singleToggles===1104&&counts.hubCross===7&&counts.sameColorNested===2,"counts");
 return {groups,counts,rows};
}
if(typeof console!=="undefined")console.log(JSON.stringify(run(),null,2));
