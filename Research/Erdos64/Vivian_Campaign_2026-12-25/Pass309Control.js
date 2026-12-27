// Finite arithmetic controls for exact-run signed image budgets.
function run(){
 let seed=0x64b309;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
 const pow=x=>x>=4&&(x&(x-1))===0,assert=(x,m)=>{if(!x)throw Error(m)};
 const count={localAssignments:0,localValid:0,localCollisions:0,residueLists:0,residueMarks:0,spacingLists:0,spacingLongest:0,typeLists:0,typeScoreChecks:0,mod2Runs:0,structuralFixtures:0};
 // Arbitrary candidate power assignments on the positions of one parallel
 // constituent, with a matching of possible incompatible endpoint arms.
 for(let t=0;t<50000;t++){
  let h=3+rnd(20);if(h===4)h=5;
  let ps=Array.from({length:h+1},()=>2**rnd(10));ps[0]=2**(1+rnd(9));ps[h]=2**(1+rnd(9));
  let mate=new Map(),inds=Array.from({length:h+1},(_,i)=>i);
  for(let j=inds.length-1;j>0;j--){let k=rnd(j+1);[inds[k],inds[j]]=[inds[j],inds[k]]}
  for(let j=1;j<inds.length;j+=2){let i=inds[j-1],k=inds[j];if((h===3||h===5)&&((i-k)%2===0))continue;if(rnd(3)!==0){mate.set(i,k);mate.set(k,i);if(h===3||h===5){if(ps[i]===1)ps[i]=2;if(ps[k]===1)ps[k]=2}}}
  let valid=true,plus=new Map(),minus=new Map(),col=0;
  for(let i=0;i<=h;i++)for(let sign of [1,-1]){let m=sign===1?plus:minus,key=i+sign*ps[i];if(m.has(key)){let j=m.get(key);if(mate.get(i)!==j)valid=false;else col++;}else m.set(key,i)}
  count.localAssignments++;if(!valid)continue;count.localValid++;count.localCollisions+=col;
  assert(plus.size+minus.size>=h+5,"parallel image score");
 }
 // Actual arithmetic lists with nonzero residues and private pair exclusion.
 for(let t=0;t<16000;t++){
   let n=7+rnd(130),H=2**(1+rnd(5)),D=2*H+1;D=2**Math.ceil(Math.log2(D));let marks=[];
   for(let i=0;i<=n;i++)if(i%3&&rnd(4)!==0){
    let a=[];for(let p=1;p<=H;p*=2)if(marks.every(([j,q])=>!pow(i-j+p+q)))a.push(p);
    if(a.length)marks.push([i,a[rnd(a.length)]]);
   }
   let k=marks.length, P=[0,0,0],M=[0,0,0],mod=x=>((x%3)+3)%3;
   for(let [i,p] of marks){P[mod(i+p)]++;M[mod(i-p)]++}
   for(let j=1;j<=2;j++)assert(P[0]+M[j]<=(n+2*D)/3+1&&M[0]+P[j]<=(n+2*D)/3+1,"two shifts");
   assert(k<=4*(n+2*D)/9+4/3+1e-9,"three residue bound");
   count.residueLists++;count.residueMarks+=k;
 }
 // Spacing-two induction at bounded power cap.
 function bound(C){return C===1?1:2*((C+1)+(C+2)*bound(C/2))+1}
 for(let t=0;t<12000;t++){
  let C=2**rnd(7),a=[];
  for(let i=0;i<500;i++){let ps=[];for(let p=1;p<=C;p*=2)if(a.every((q,j)=>!pow(2*(i-j)+p+q)))ps.push(p);if(!ps.length)break;a.push(ps[rnd(ps.length)])}
  assert(a.length<=bound(C),"spacing bound");count.spacingLists++;count.spacingLongest=Math.max(count.spacingLongest,a.length);
 }
 // Type-score accounting only. Exceptional longer good links are charged
 // before running residue or spacing bounds on the remaining pure runs.
 for(let t=0;t<30000;t++){
   let s=2+rnd(7),n=1+rnd(70),links=[],length=0,score=0,b2=0,b3=0,plain3=0,other3=0,other2=0,good=0,bad=0,lastBad=false;
   for(let j=0;j<n;j++){let badType=!lastBad&&s<=4&&rnd(3)===0,len;
     if(badType){len=s===2?(rnd(2)?2:4):s;bad++;if(len===2)b2++;if(len===3)b3++;score+=len-4}
     else {len=s*(1+rnd(5));let pure=rnd(2)===0||len===2;good++;
      if(s===3){if(len===3&&pure)plain3++;else other3++}
      if(s===2&&len>2)other2++;
      let q=pure?len-2:3;score+=q;}
     length+=len;links.push({badType,len});lastBad=badType
   }
   assert(bad<=good+1,"matching");
   if(s===3)assert(score>=2*other3-1,"mod3 accounting");
   if(s===4)assert(score>=2*good,"mod4 accounting");
   if(s>=5)assert(score>=n,"large modulus");
   if(s===2){assert(score>=2*other2-2*b2,"mod2 accounting");count.mod2Runs++}
   count.typeLists++;count.typeScoreChecks++;
 }
 // Exact finite structural fixtures for arithmetic residues: every good
 // length-two link or length-four W-midpoint link marks each odd position.
 for(let t=0;t<1000;t++){
   let p=0,marks=[];for(let j=0;j<1+rnd(60);j++){let l=rnd(2)?2:4;marks.push(p+1);if(l===4)marks.push(p+3);p+=l}
   assert(marks.length===p/2&&marks.every((x,i)=>x===2*i+1),"odd lattice");
   count.structuralFixtures++;
 }
 return count;
}
console.log(JSON.stringify(run()));
