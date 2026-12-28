/* Run: node Pass359Control.js */
function control359(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const has=(a,b)=>{let p=4;while(p<a)p*=2;return p<=b};
 const previous=x=>{let p=1;while(p*2<x)p*=2;return p};
 const types=[];
 for(let g=1;g<=16;g++)for(let a=1;a<=Math.min(3,g);a++)for(let r=Math.ceil((g+a+1)/2);r<=g-1;r++)for(let P=4;P<=256;P*=2){let l=P-r;if(l>=g){assert(!has(l+g,2*l+a+g),"single band");types.push({g,a,r,P,l})}}
 let checks=0,valid=0,equal=0,unequal=0,short=0,shortMinY=Infinity,firstUnequal=Infinity,firstNested=Infinity;
 for(let i=0;i<types.length;i++)for(let j=i;j<types.length;j++){
   let A=types[i],B=types[j],hi=A.P>=B.P?A:B,lo=A.P>=B.P?B:A;
   for(let o=1;o<=Math.min(A.g,B.g);o++){
      const y=A.g+B.g-2*o,l=A.l+B.l,a=A.a+B.a;let passes=!has(l+y,2*l+a+y);
      let predicted=A.P===B.P?y>=A.r+B.r+1&&2*(A.r+B.r)>=y+a+1:y>=hi.r-lo.l+1&&2*(hi.r-lo.l)>=y+a+1;
      assert(passes===predicted,"two-link exact test");checks++;
      if(!passes)continue;valid++;
      let D=previous(l+y);assert(D===(A.P===B.P?2*A.P:hi.P),"preceding power");
      if(A.P===B.P){equal++;assert(4*o<=A.g+B.g-a-4,"equal overlap");}
      else{unequal++;assert(hi.g>=2*lo.l+lo.g-2*o+a+3,"unequal span");firstUnequal=Math.min(firstUnequal,Math.max(A.g,B.g))}
      if(o===Math.min(A.g,B.g))firstNested=Math.min(firstNested,Math.max(A.g,B.g));
      if(A.g<=10&&B.g<=10){short++;assert(A.P===B.P&&o<Math.min(A.g,B.g)&&y>=8,"short chord rule");shortMinY=Math.min(shortMinY,y)}
   }
 }
 let seed=679123;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
 let bank={sets:0,intervals:0,coverage:0,selected:0,minimumRatio:Infinity};
 for(let trial=0;trial<5000;trial++){
    let d=20+rnd(181),B=4+rnd(Math.min(40,d)-3),ivs=[],C=new Set(),count=1+rnd(100);
    for(let k=0;k<count;k++){
       let g=4+rnd(B-3),i=rnd(d-g+1),j=i+g,l=g+rnd(10000),a=1+rnd(3);
       ivs.push({i,j,g,l,a});C.add(i);C.add(j)
    }
    let chosen=[];for(const e of ivs)if(chosen.every(f=>e.j<f.i||f.j<e.i))chosen.push(e);
    assert(C.size<=(3*B+1)*chosen.length,"maximal disjoint packing");
    let g=chosen.reduce((s,e)=>s+e.g,0),l=chosen.reduce((s,e)=>s+e.l,0),a=chosen.reduce((s,e)=>s+e.a,0);
    let lower=d-g+l,w=l+a;
    assert(w*d>=g*lower,"proportional width");
    assert(w*d*(3*B+1)>=4*C.size*lower,"coverage width");
    bank.sets++;bank.intervals+=ivs.length;bank.coverage+=C.size;bank.selected+=chosen.length;bank.minimumRatio=Math.min(bank.minimumRatio,w/lower);
 }
 return {types:types.length,checks,valid,equal,unequal,short,shortMinY,firstUnequal,firstNested,bank}
}
console.log(JSON.stringify(control359(),null,2));
