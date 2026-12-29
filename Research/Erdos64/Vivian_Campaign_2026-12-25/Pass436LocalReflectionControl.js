// Local reflection geometry and suffix-coverage control, not a proof of the asymptotic reflection theorem.
const assert=(b,m)=>{if(!b)throw Error(m)};
let seed=43677;function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
let geometry=0,central=0,scales=0;
for(const p of [8,16,32,64,128,256,512])for(let R=1;R<=p;R++){let E=1+rnd(R+1),T=Math.ceil(Math.sqrt(R*E));
if(R>E){let B=R*Math.sqrt(E/T)+Math.sqrt(T*E)+T+Math.sqrt(R*(T+E));assert(B<=10*Math.pow(R,.75)*Math.pow(E,.25),'balance');scales++}
for(let it=0;it<6;it++){let high=rnd(2),P=high?2*p:p,h=high?T+1:1,span=high?R-1:Math.min(R-1,Math.max(0,Math.floor(T/4)-1));
if(!span)continue;let x=rnd(100),y=x+1+rnd(span),r,s;
if(high){let lo=Math.max(p,2*p-T+1);if(lo>=2*p)continue;r=lo+rnd(2*p-lo);s=lo+rnd(2*p-lo)}else{let hi=Math.min(2*p-1,2*p-T);if(hi<p)continue;r=p+rnd(hi-p+1);s=p+rnd(hi-p+1)}
let lo=Math.max(1-x,2*P-s-y),hi=Math.min(r-x,2*P-1-y);
if(lo<=hi)assert(lo===2*P-s-y&&hi===r-x,'overlap endpoints');for(let w=x+h;w<=y-h;w++){assert(lo<=P-w&&P-w<=hi,'central reflection range');central++}geometry++}}
let result={geometry,central,scales,scope:"finite overlap/threshold geometry and balancing only"};
if(typeof text==="function")text(result);else console.log(JSON.stringify(result));