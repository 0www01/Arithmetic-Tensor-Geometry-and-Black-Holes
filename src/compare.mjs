import * as pdf from 'pdfjs-dist/legacy/build/pdf.mjs'
import fs from 'node:fs'
import {fileURLToPath} from 'node:url'
import path from 'node:path'
const here=path.dirname(fileURLToPath(import.meta.url))
async function pages(file){
 let d=await pdf.getDocument(new Uint8Array(fs.readFileSync(file))).promise,s=[]
 for(let i=1;i<=d.numPages;i++)s.push((await (await d.getPage(i)).getTextContent()).items.map(x=>x.str).join('').replace(/\s/g,''))
 return s
}
for (let [dir,name] of [['paper','geometric-prices'],['docs','research-report-zh']]){
 let a=await pages(path.join(here,'../phase1',dir,name+'.pdf')), b=await pages(path.join(process.argv[2],name+'.pdf'))
 console.log(name,a.length,b.length,a.map((s,i)=>s==b[i]).filter(Boolean).length,'pages match')
}
