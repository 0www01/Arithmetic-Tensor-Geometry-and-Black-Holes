/* Distributed detectors, continuous Gaussian and bounded uniform inputs. */
const {study,dot,zeros}=require('./haar.cjs'),fs=require('fs'),crypto=require('node:crypto');
const header='ensemble,N,draw,k,entropy,page,rank_bound,smooth90,capacity,cov_prev,fisher,chain_bound,chain_rate,chain_variance,diagonal_sum'
let lines=[header],stats=[header.replace('draw,','')+','+header.split(',').slice(4).map(s=>'se_'+s).join(',')],corr=['ensemble,N,draw,i,j,covariance'];
function sample(name,N,j){
 const x=zeros(2**(N+1)),buf=crypto.createHash('shake256',{outputLength:4*x.length}).update('release-v2/'+name+'/'+N+'/'+j).digest()
 const uniform=t=>(buf.readUInt32LE(t*4)+.5)/4294967296
 for(let i=0;i<x.length;i+=2){
  let a=uniform(i),b=uniform(i+1);
  if(name==='haar'){let r=Math.sqrt(-2*Math.log(a));x[i]=r*Math.cos(b*2*Math.PI);x[i+1]=r*Math.sin(b*2*Math.PI)}
  else {x[i]=a-.5;x[i+1]=b-.5}
 }
 const norm=Math.sqrt(dot(x,x));return x.map(z=>z/norm)
}
for(const name of ['haar','box'])for(const [N,num] of [[8,72],[10,48],[12,32],[14,24]]){
 let block=Array.from({length:N+1},()=>[])
 for(let j=0;j<num;j++){
  const x=sample(name,N,j),v=zeros(x.length),history=[]
  let ex=0,rate=0,diag=0,variance=0
  for(let k=0;k<=N;k++){
   const [y,row]=study(x,N,k,history.at(-1)||zeros(x.length))
   ex+=row[2];rate+=row[0];diag+=row[4];variance+=row[4]
   for(let i=0;i<k;i++){
    let cov=dot(history[i],y)
    corr.push([name,N,j,i,k,cov].join(','))
    if(cov**2>dot(history[i],history[i])*row[4]+1e-10)throw Error('CS inequality')
    variance+=2*cov
   }
   for(let i=0;i<v.length;i++)v[i]+=y[i]
   if(Math.abs(dot(v,v)-variance)>1e-9)throw Error('Gram sum')
   history.push(y)
   const values=[...row,ex,rate,variance,diag];block[k].push(values)
   lines.push([name,N,j,k,...values].join(','))
  }
 }
 block.forEach((b,k)=>{
  const avg=b[0].map((_,i)=>b.reduce((s,a)=>s+a[i],0)/num)
  const se=avg.map((v,i)=>Math.sqrt(b.reduce((s,a)=>s+(a[i]-v)**2,0)/(num*(num-1))))
  stats.push([name,N,k,...avg,...se].join(','))
  if(k===N/2||k===N)console.log(name,N,k,avg[5],se[5],avg.slice(7),se[9])
 })
 for(const [s,p] of [[lines,'line'],[stats,'line_summary'],[corr,'all_cov']])fs.writeFileSync('data/'+p+'.csv',s.join('\n')+'\n')
}
