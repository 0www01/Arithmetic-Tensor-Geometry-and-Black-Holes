/* Complex Haar prefix statistics from a real symmetric embedding of each Gram matrix. */
const fs=require('fs'),path=require('path'),{Matrix,EigenvalueDecomposition:EVD}=require('ml-matrix');
process.chdir(path.join(__dirname,'..'));
fs.mkdirSync('data',{recursive:true});
let seed=20261218;
function uniform(){seed=(Math.imul(1664525,seed)+1013904223)>>>0; return (seed+.5)/4294967296}
const log=Math.log2, zeros=n=>new Float64Array(n), dot=(x,y)=>x.reduce((s,t,i)=>s+t*y[i],0);
function draw(n){
 let x=zeros(2*n);
 for(let i=0;i<2*n;i+=2){let r=Math.sqrt(-2*Math.log(uniform())),a=2*Math.PI*uniform();x[i]=r*Math.cos(a);x[i+1]=r*Math.sin(a)}
 let norm=Math.sqrt(dot(x,x));return x.map(y=>y/norm)
}
function study(x,N,k,old){
 let m=2**Math.min(k,N-k),l=2**N/m;
 function at(i,j){return k*2<=N?2*(i*l+j):2*(j*m+i)}
 const a=Matrix.zeros(2*m,2*l);
 for(let i=0;i<m;i++)for(let j=0;j<l;j++){
  let t=at(i,j); a.set(i,j,x[t]);a.set(i+m,j,x[t+1]);a.set(i,j+l,-x[t+1]);a.set(i+m,j+l,x[t]);
 }
 let g=a.mmul(a.transpose()),e=new EVD(g,{assumeSymmetric:true}),u=e.eigenvectorMatrix;
 let eig=e.realEigenvalues;
 if(Math.min(...eig)<=0)throw Error('nonpositive eigenvalue');
 let p=Array.from({length:m},(_,j)=>(eig[2*j]+eig[2*j+1])/2).sort((a,b)=>b-a);
 let ent=-p.reduce((v,t)=>v+t*log(t),0),cap=p.reduce((v,t)=>v+t*(log(t)+ent)**2,0);
 let rank=0,sum=0;while(sum<.9)sum+=p[rank++];
 let z=u.mmul(Matrix.diag(eig.map(v=>-log(v)-ent))).mmul(u.transpose()).mmul(a),y=zeros(x.length);
 for(let i=0;i<m;i++)for(let j=0;j<l;j++){let t=at(i,j);y[t]=z.get(i,j);y[t+1]=z.get(i+m,j)}
 if(Math.abs(dot(y,y)-cap)>1e-9||Math.abs(dot(y,x))>1e-9)throw Error('vector check');
 let page=-(m-1)/(2*l);for(let j=l+1;j<=m*l;j++)page+=1/j;
 return [y,[ent,page/Math.LN2,log(m),log(rank),cap,dot(old,y),cap*Math.LN2**2]]
}
module.exports={study,dot,zeros};
if(require.main===module){
let raw=['N,draw,k,entropy,page,exact,smooth90,capacity,cov_prev,fisher'],stats=['N,k,entropy,page,exact,smooth90,capacity,cov_prev,fisher,se_entropy,se_page,se_exact,se_smooth90,se_capacity,se_cov_prev,se_fisher'];
for(let [N,r] of [[8,120],[10,80],[12,36],[14,12]]){
 let block=Array.from({length:N+1},()=>[]);
 for(let j=0;j<r;j++){
  let x=draw(2**N),v=zeros(x.length);
  for(let k=0;k<=N;k++){
   let [y,row]=study(x,N,k,v);v=y;block[k].push(row);raw.push([N,j,k,...row].join(','))
  }
 }
 block.forEach((b,k)=>{
  let m=b[0].map((_,i)=>b.reduce((s,a)=>s+a[i],0)/r);
  let se=m.map((v,i)=>Math.sqrt(b.reduce((s,a)=>s+(a[i]-v)**2,0)/(r*(r-1))));
  stats.push([N,k,...m,...se].join(',')); if(k==N/2)console.log(stats.at(-1))
 })
 fs.writeFileSync('data/haar_node.csv',raw.join('\n')+'\n');fs.writeFileSync('data/summary_node.csv',stats.join('\n')+'\n');
}
}
