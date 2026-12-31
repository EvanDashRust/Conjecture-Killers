console.log(JSON.stringify((()=>{
// Pass 663: exact rational local margin audit for rho=7/16 and general threshold 3/7.
const p=7,q=16;function cost(E,w,r,a){return q*E-2*p*w-p*r+(p+q)*a;}function chk(x,m){if(!x)throw Error(m)}
let stats={strings:0,cycles:0,parents:0,fourNetworks:0,parentBad:0,string5:[],string3:[],possibleE:[]};
for(let N=1;N<=1000;N++){let lim=Math.min(N-1,Math.floor((N+2)/2)),aa=Math.floor(Math.ceil(N/4)/2),possible=[];for(let r=0;r<=lim;r++)for(let a=0;a<=Math.min(aa,Math.floor(r/2));a++){stats.strings++;if(cost(2,N-r,r,a)>=0)possible.push([r,a]);}if(N===4||N>=6)chk(!possible.length,"string "+N);if(N===5){stats.string5=possible;chk(possible.length===1&&possible[0][0]===3&&possible[0][1]===1,"N5");}if(N===3){stats.string3=possible;chk(possible.length===1&&possible[0][0]===2,"N3");}}
for(let m=6;m<=1000;m++){let N=m-2,lim=m===6?2:Math.min(N,Math.floor(m/2)),aa=Math.floor(m/8);for(let r=0;r<=lim;r++)for(let a=0;a<=Math.min(aa,Math.floor(r/2));a++){stats.cycles++;chk(cost(2,N-r,r,a)<0,"cycle "+m);}}
for(let w=1;w<=30;w++)for(let r=0;r<=60;r++){stats.parents++;if(cost(1,w,r,0)>=0)chk(w===1&&r===0,"parent a0");if(cost(1,w,r,1)>=0)chk(2*w+r<=5,"parent a1");}
for(let m=4;m<1000;m++)for(let a=0;a<=Math.floor(m/2);a++){let lo=3*m-6;stats.parents++;chk(p*lo>q+(q-p)*m/2,"parent private "+m);}
for(let e=1;e<=1000;e++){stats.fourNetworks++;let num=4*p*e-(p+q)*Math.floor(e/2);chk(num>q*e,"tree "+e);if(num<=q*(e+1))stats.possibleE.push(e);chk(e<=32||num>q*(e+1),"size "+e);}
chk(3*p>q,"terminal");chk(-3*p+(q-p)/2+(q-p)/4<0,"cap all middle");
return stats;
})(),null,2));
