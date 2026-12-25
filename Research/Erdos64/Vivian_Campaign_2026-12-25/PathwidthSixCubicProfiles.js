undefined
const report=x=>console.error(JSON.stringify(x));
const n=Number(process.argv[2]||7),limit=Number(process.argv[3]||16),tf=!process.argv.includes("--triangles"),defects=Number(process.env.MAX_DEFECTS||0);
console.log(JSON.stringify(verify(n,limit,tf,Number(process.env.STATE_CAP||1000000),Number(process.env.TIME_CAP_MS||3600000),false,defects)));
