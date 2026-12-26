function run(){
const choose=(n,k)=>{let v=1;for(let j=1;j<=k;j++)v=v*(n+1-j)/j;return v};
let params=[],checks=0;
for(let k=1;k<=2;k++)for(let t=k+1;t<=16;t++){
 let l=t-k-1,m=Math.max(2,2*(l-k)+2),q=1+(m-1)*choose(t,k+1),Q=2**t,old=(2*t+2)*2**t;
 if(l>k&&2*(l-k)>=m-1)throw Error("degree");
 params.push({k,t,l,m,q,Q,old});
 if(m<=12){let pop=x=>{let n=0;while(x){x&=x-1;n++}return n};for(let s=0;s<=Math.min(m-2,2*Math.max(0,l-k));s++){let mask=(1<<s)-1,n=0;for(let x=0;x<1<<m;x++)if(pop(x)%2===0&&(x&mask)===mask)n++;if(n%2!==0)throw Error("even sum");checks++}}
}
return {params,checks}
}
if(typeof module!=="undefined")module.exports=run;
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));