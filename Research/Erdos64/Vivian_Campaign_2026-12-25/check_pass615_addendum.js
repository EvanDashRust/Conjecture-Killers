// Pass 615 addendum: independent arithmetic geometry for widening the large-pair threshold.
let cases=[0,0,0];for(const T of [10000,16384,32769,65536,100003])for(const den of [100,128,200,512]){
 const sigma=4/den;if(sigma>=1/20)continue;
 for(let s=0;s<=Math.floor(T+3*sigma*T/4);s++){
  let P=4;while(P<s+sigma*T)P*=2;let l,h,q,i;
  if(P-s<=T){i=0;q=P;l=1;h=Math.floor(sigma*T/2)}
  else if(P/2-s>=sigma*T/2){i=1;q=P/2;l=1;h=Math.floor(sigma*T/4)}
  else{i=2;q=P;l=Math.ceil(2*sigma*T);h=Math.floor(6*sigma*T)}
  if(l<=h&&(q-s-h<0||q-s-l>T))throw Error(JSON.stringify({T,den,s,q,l,h,i}));
  cases[i]++;
 }}
console.log(JSON.stringify({threeCases:cases,total:cases.reduce((a,b)=>a+b,0)}));
