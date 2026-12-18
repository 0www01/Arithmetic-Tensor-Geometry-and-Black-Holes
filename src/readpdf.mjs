import * as pdf from 'pdfjs-dist/legacy/build/pdf.mjs'
import fs from 'node:fs'
import {fileURLToPath} from 'node:url'
for(const name of ['docs/report-zh.pdf','paper/main.pdf']){
 const d=await pdf.getDocument(new Uint8Array(fs.readFileSync(fileURLToPath(new URL('../'+name,import.meta.url))))).promise
 console.log(name,d.numPages)
 if(name.startsWith('docs') && d.numPages!==5)throw Error('Chinese pagination')
 let full=''
 for(let i=1;i<=d.numPages;i++){
  const pg=await d.getPage(i),items=(await pg.getTextContent()).items.filter(x=>x.str.trim())
  const s=items.map(x=>x.str).join('').replace(/\s/g,'')
  full+=s
  console.log(i,s.length,s.slice(0,19),s.slice(-19),Math.round(Math.min(...items.filter(x=>!name.startsWith('docs')||x.transform[5]>50).map(x=>x.transform[5]))))
  if(s.length<40)throw Error('insufficient page text')
 }
 if(full.includes('??'))throw Error('missing reference')
}
