const fs=require('fs');const s=fs.readFileSync(process.argv[2],'utf8');
function grab(name){const i=s.indexOf('const '+name+' = ');let j=s.indexOf('{',i),d=0,k=j,q=null;
 for(;k<s.length;k++){const c=s[k];if(q){if(c==='\\'){k++;continue}if(c===q)q=null;continue}
  if(c==='"'||c==="'"||c==='`'){q=c;continue}if(c==='{')d++;if(c==='}'){d--;if(!d)break}}
 return Function('return '+s.slice(j,k+1))();}
fs.writeFileSync(process.argv[3],JSON.stringify({services:grab('SERVICES'),industries:grab('INDUSTRIES')},null,1));
