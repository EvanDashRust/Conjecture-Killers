let checks=0;for(let L=5;L<=300;L++)for(let d=1;d<=Math.floor(L/2);d++){
 let a=Math.floor(L/2),count=0;for(let s=0;s<L;s++){let x=(L-s)%L,y=(d+L-s)%L;if((x<a)!==(y<a))count++}
 if(count!==2*d)throw Error("random half split");checks++;
}
if(2n**128n*25n**25n<=864n**25n)throw Error("Hamiltonian threshold");
const mix=(98/9)*(42/25)*172/2**18;if(mix>=1/64)throw Error("mixed threshold");
console.log("exact random half-split controls",checks);
console.log("Hamiltonian scale inequality 2^(128/25) > 864/25 PASS");
console.log("mixed-band port charge upper",mix,"<1/64");
console.log("PASS");