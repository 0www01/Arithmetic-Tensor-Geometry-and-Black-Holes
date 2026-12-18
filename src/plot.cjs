const fs=require('fs'),path=require('path');
process.chdir(path.join(__dirname,'..'));
const {Resvg}=require('@resvg/resvg-js')
const read=name=>fs.readFileSync('data/'+name+'.csv','utf8').trim().split('\n').slice(1).map(l=>l.split(',').map(Number))
const rows=read('summary_node'), raw=read('haar_node');
if(raw.length!==2608||raw.some((a,i)=>a[2]>0&&a[7]*raw[i-1][7]+1e-10<a[8]**2)) throw Error('covariance check');
let s='<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="740"><rect width="100%" height="100%" fill="white"/>';
const colors=['#153853','#078370','#c44c21','#8860ab']
function txt(x,y,t,n=17,c=colors[0],anchor='start'){s+='<text x="'+x+'" y="'+y+'" font-family="Arial, sans-serif" font-size="'+n+'" fill="'+c+'" text-anchor="'+anchor+'">'+t+'</text>'}
function graph(a,b,title,X,Y,curves,xname){
 const x=v=>a+500*(v-X[0])/(X.at(-1)-X[0]),y=v=>b+220*(1-v/Y.at(-1))
 txt(a,b-50,title,22)
 for(let i of Y){s+='<path d="M'+a+' '+y(i)+'h500" stroke="#ccd6df"/>';txt(a-10,y(i)+5,i,16,colors[0],'end')}
 for(let i of X)txt(x(i),b+243,i,16,colors[0],'middle')
 txt(a+250,b+267,xname,16,colors[0],'middle')
 for(let [j,[name,pairs]] of curves.entries()){
  let c=colors[j]; txt(a+j*500/curves.length,b-17,name,16,c)
  s+='<polyline points="'+pairs.map(([u,v])=>x(u)+','+y(v)).join(' ')+'" fill="none" stroke="'+c+'" stroke-width="2.7"'+(name==='Limit'?' stroke-dasharray="7 4"':'')+'/>'
  for(let [u,v,se] of pairs){
   if(se)s+='<path stroke="'+c+'" stroke-width="2" d="M'+x(u)+' '+y(v-2*se)+'V'+y(v+2*se)+'"/>'
   if(pairs.length<30&&name!=='Limit')s+='<circle cx="'+x(u)+'" cy="'+y(v)+'" r="'+(3.8-.55*j)+'" fill="'+c+'"/>'
  }
 }
}
let data=rows.filter(a=>a[0]===14)
let series=(title,i)=>[title,data.map(a=>[a[1],a[i],a[i+7]])]
let xt=[0,2,4,6,8,10,12,14]
graph(70,75,'A   Entropy and price at unit distance',xt,[0,2,4,6,8],[series('Exact',4),series('90% price',5),series('Entropy',2),series('Page mean',3)],'Emitted qubits (N = 14)')
graph(665,75,'B   Fluctuations and spectral response',xt,[0,.3,.6,.9,1.2],[series('Capacity',6),series('Adjacent cov.',7),series('Escort Fisher',8)],'Emitted qubits (N = 14)')
for(let col of [6,7])graph(col==6?70:665,445,col==6?'C   Capacity (bits squared)':'D   Adjacent covariance (bits squared)',[-4,-3,-2,-1,0,1,2,3,4],col==6?[0,.3,.6,.9,1.2]:[0,.1,.2,.3,.4],[8,10,12,14].map(n=>['N = '+n,rows.filter(a=>a[0]==n&&Math.abs(a[1]-n/2-(col==7?.5:0))<=4).map(a=>[a[1]-n/2-(col==7?.5:0),a[col],a[col+7]])]),'Offset from halfway (qubits)')
s+='</svg>'
fs.mkdirSync('figures',{recursive:true})
fs.writeFileSync('figures/emission.svg',s)
fs.writeFileSync('figures/emission.png',new Resvg(s,{fitTo:{mode:'width',value:4200}}).render().asPng())
s=s.slice(0,s.indexOf('<text'))
const chain=fs.readFileSync('data/line_summary.csv','utf8').trim().split('\n').slice(1).map(v=>v.split(',')).filter(v=>v[1]==14)
const lim=read('chain_limits').filter(a=>Math.abs(a[0])<=7)
const trace=(name,kind,i)=>[name,chain.filter(a=>a[0]===kind).map(a=>[+a[2],+a[i],+a[i+11]])]
const limit=i=>['Limit',lim.map(a=>[a[0]+7,a[i]])]
const label='Emitted qubits (N = 14)'
graph(70,75,'A   Distributed price (unit gaps)',xt,[0,10,20,30,40,50],[trace('Exact','haar',10),trace('Rate','haar',11)],label)
graph(665,75,'B   Haar dispersion (bits squared)',xt,[0,1,2,3,4,5,6],[trace('All terms','haar',12),trace('Diagonal only','haar',13)],label)
const deficit=kind=>[kind==='haar'?'Haar':'Uniform box',chain.filter(a=>a[0]===kind).map(a=>[+a[2],a[10]-a[11],+a[22]])]
graph(70,445,'C   Exact price minus rate',xt,[0,.25,.5,.75,1,1.25],[deficit('haar'),deficit('box'),limit(1)],label)
graph(665,445,'D   Cumulative dispersion (bits squared)',xt,[0,1,2,3,4,5,6],[trace('Haar','haar',12),trace('Uniform box','box',12),limit(3)],label)
s+='</svg>'
fs.writeFileSync('figures/chain.svg',s)
fs.writeFileSync('figures/chain.png',new Resvg(s,{fitTo:{mode:'width',value:4200}}).render().asPng())
