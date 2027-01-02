const assert=x=>{if(!x)throw Error("failed")};let endpoint=0,trees=0,bills=0;
// Distinct intervals of visited labels with possible endpoint reuse at consecutive sections.
for(let n=2;n<=100;n++)for(let seed=0;seed<200;seed++){
 let a=[];for(let i=0;i<n-1;i++)if(((i*17+seed*23)%(7+seed%11))<4)a.push([i,i+1]);let deg=Array(n).fill(0);for(let [u,v] of a){deg[u]++;deg[v]++}assert(deg.every(x=>x<=2));assert(a.length<=n&&2*a.length===deg.reduce((x,y)=>x+y,0));endpoint++;
}
// Each original token enters at most one deeper region, or is paid once at termination.
for(let seed=0;seed<4000;seed++){let original=5+seed%194,Q=[Array.from({length:original},(_,i)=>i)],paid=[];for(let depth=0;depth<8&&Q.length;depth++){let next=[];for(let a of Q){let sep=a.filter((x,i)=>(x+depth+seed)%3!==0),kids=a.filter((x,i)=>(x+depth+seed)%3===0);paid.push(...sep);if(kids.length){if(depth===7)paid.push(...kids);else next.push(kids);}}Q=next;}assert(paid.length===original&&new Set(paid).size===original);trees++;}
for(let R=1;R<=10;R++)for(let C=1;C<=30;C++)for(let F=1;F<=40;F++){let large=R*C*F,small=R*25*(F+1),fixed=F+1,upper=(R*C+R*25+1)*(F+1);assert(large+small+fixed<=upper);bills++;}
console.log(JSON.stringify({endpoint,trees,bills}));