// Independent finite controls for the two-rail scale and fixed-menu arithmetic.
function ok(x,m){if(!x)throw Error(m)}
let scaleCases=0;for(let s=10;s<=100;s++){ok(9*s>2*4*s,"external list scale");ok(20*s>2*9*s,"ordered windows scale");ok(50*s>2*20*s,"flexible pivot scale");ok(2000*s>34*50*s,"total-gap scale");ok(3000*s>2000*s,"span versus parent size");scaleCases++;}
function gcd(a,b){return b===0?a:gcd(b,a%b)}
let count=0,odd=0,maxCopies=0;
for(let K=1;K<=8;K++)for(let mask=1;mask<(1<<K);mask++){
 let T=[0];for(let j=1;j<=K;j++)if(mask&(1<<(j-1)))T.push(j);
 let g=T.reduce(gcd,0);if(g!==1&&g!==2)continue;
 let vals=new Set([0]),n=0,got=false;
 while(n<=K*K+2){n++;let v=new Set();for(let s of vals)for(let t of T)v.add(s+t);vals=v;if([...vals].some(s=>s%2===0&&vals.has(s+2))){got=true;break}}
 ok(got,"no even step-two pair");maxCopies=Math.max(maxCopies,n);count++;
 for(let u=1;u<=19;u+=2){let rset=new Set([0]);for(let j=0;j<u-1;j++){let v=new Set();for(let a of rset)for(let t of T)v.add((a+t)%u);rset=v}ok(rset.size===u,"odd residue not generated");odd++;}
}
console.log(JSON.stringify({hierarchy_cases:scaleCases,fixed_menus:count,finite_odd_residue_tests:odd,max_copies_for_even_step_two:maxCopies,scope:"finite independent scale/sumset checks only, not structural proof"},null,2));