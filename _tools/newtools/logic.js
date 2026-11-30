var LG=(function(){
function parse(src){
  var s=src.replace(/\bAND\b/gi,'*').replace(/\bOR\b/gi,'+').replace(/\bXOR\b/gi,'^').replace(/\bNOT\b/gi,'!')
    .replace(/[·∙&∧]/g,'*').replace(/[|∨]/g,'+').replace(/[¬~]/g,'!').replace(/[’`]/g,"'").replace(/⊕/g,'^').replace(/−/g,'!');
  var t=[],i=0;
  while(i<s.length){var c=s[i];
    if(/\s/.test(c)){i++;continue}
    if(/[A-Za-z]/.test(c)){t.push({k:'v',v:c.toUpperCase()});i++;continue}
    if(c==='0'||c==='1'){t.push({k:'c',v:+c});i++;continue}
    if('+*^!()\''.indexOf(c)>-1){t.push({k:c});i++;continue}
    throw new Error('Unknown symbol "'+c+'"');}
  var p=0;
  function peek(){return t[p]} function eat(k){if(!t[p]||t[p].k!==k)throw new Error('Expected '+k);return t[p++]}
  function orE(){var n=xorE();while(peek()&&peek().k==='+'){p++;n={o:'+',a:n,b:xorE()}}return n}
  function xorE(){var n=andE();while(peek()&&peek().k==='^'){p++;n={o:'^',a:n,b:andE()}}return n}
  function starts(x){return x&&(x.k==='v'||x.k==='c'||x.k==='('||x.k==='!')}
  function andE(){var n=unE();while(peek()&&(peek().k==='*'||starts(peek()))){if(peek().k==='*')p++;n={o:'*',a:n,b:unE()}}return n}
  function unE(){if(peek()&&peek().k==='!'){p++;return {o:'!',a:unE()}}var n=prim();while(peek()&&peek().k==="'"){p++;n={o:'!',a:n}}return n}
  function prim(){var x=peek();if(!x)throw new Error('Expression ends too early');
    if(x.k==='v'){p++;return {v:x.v}} if(x.k==='c'){p++;return {c:x.v}}
    if(x.k==='('){p++;var n=orE();eat(')');return n} throw new Error('Unexpected "'+x.k+'"');}
  if(!t.length)throw new Error('Enter an expression');
  var tree=orE(); if(p<t.length)throw new Error('Unexpected "'+t[p].k+'"');
  var vars={};(function walk(n){if(n.v)vars[n.v]=1;if(n.a)walk(n.a);if(n.b)walk(n.b)})(tree);
  return {tree:tree,vars:Object.keys(vars).sort()};
}
function ev(n,env){if('c' in n)return n.c;if(n.v)return env[n.v];
  if(n.o==='!')return 1-ev(n.a,env);var a=ev(n.a,env),b=ev(n.b,env);
  return n.o==='+'?(a|b):n.o==='*'?(a&b):(a^b);}
function table(pr){var V=pr.vars,N=V.length,rows=[];
  for(var m=0;m<(1<<N);m++){var env={};V.forEach(function(v,i){env[v]=(m>>(N-1-i))&1});rows.push(ev(pr.tree,env))}return rows;}
function bits(x){var c=0;while(x){c+=x&1;x>>=1}return c}
function primes(N,ones,dc){
  var all=ones.concat(dc),cur={},PI=[],steps=[];
  all.forEach(function(m){cur[m+'|0']={v:m,mask:0,ms:[m]}});
  while(Object.keys(cur).length){var next={},used={},ks=Object.keys(cur),L=ks.map(function(k){return cur[k]});
    for(var i=0;i<L.length;i++)for(var j=i+1;j<L.length;j++){var a=L[i],b=L[j];
      if(a.mask!==b.mask)continue;var d=a.v^b.v;if(bits(d)!==1)continue;
      var v=a.v&~d,mask=a.mask|d,k=v+'|'+mask;used[a.v+'|'+a.mask]=used[b.v+'|'+b.mask]=1;
      if(!next[k])next[k]={v:v,mask:mask,ms:a.ms.concat(b.ms).sort(function(x,y){return x-y})}}
    ks.forEach(function(k){if(!used[k])PI.push(cur[k])});steps.push(ks.length);cur=next;}
  return PI;
}
function cover(PI,ones){
  if(!ones.length)return [];
  var cand=PI.filter(function(p){return p.ms.some(function(m){return ones.indexOf(m)>-1})});
  var chosen=[],left=ones.slice();
  // essentials
  ones.forEach(function(m){var c=cand.filter(function(p){return p.ms.indexOf(m)>-1});if(c.length===1&&chosen.indexOf(c[0])<0){chosen.push(c[0]);c[0].ess=1}});
  left=ones.filter(function(m){return !chosen.some(function(p){return p.ms.indexOf(m)>-1})});
  var rest=cand.filter(function(p){return chosen.indexOf(p)<0});
  if(!left.length)return chosen;
  function lits(p){return 0}
  var best=null;
  if(rest.length<=18){
    for(var k=1;k<=rest.length&&!best;k++){
      (function comb(st,acc){if(best&&acc.length>=0&&false)return;
        if(acc.length===k){if(left.every(function(m){return acc.some(function(p){return p.ms.indexOf(m)>-1})})){
            var cost=acc.reduce(function(s,p){return s-bits(p.mask)},0);if(!best||cost<best.cost)best={set:acc.slice(),cost:cost}}return}
        for(var i=st;i<rest.length;i++){acc.push(rest[i]);comb(i+1,acc);acc.pop()}})(0,[]);
    }
    return chosen.concat(best.set);
  }
  while(left.length){rest.sort(function(a,b){var ca=a.ms.filter(function(m){return left.indexOf(m)>-1}).length,cb=b.ms.filter(function(m){return left.indexOf(m)>-1}).length;return cb-ca||bits(b.mask)-bits(a.mask)});
    var p=rest.shift();chosen.push(p);left=left.filter(function(m){return p.ms.indexOf(m)<0})}
  return chosen;
}
function term(p,V,pos){var N=V.length,out=[];
  for(var i=0;i<N;i++){var bit=1<<(N-1-i);if(p.mask&bit)continue;var one=(p.v&bit)?1:0;
    if(!pos)out.push(V[i]+(one?'':"'"));else out.push(V[i]+(one?"'":''));}
  if(!out.length)return pos?'0':'1';
  return pos?(out.length>1?'('+out.join(' + ')+')':out[0]):out.join('');}
function minimize(V,ones,dc){dc=dc||[];var N=V.length,total=1<<N;
  var zeros=[];for(var m=0;m<total;m++)if(ones.indexOf(m)<0&&dc.indexOf(m)<0)zeros.push(m);
  var PI=primes(N,ones,dc),C=cover(PI,ones),sop;
  if(!ones.length)sop='0';else if(!zeros.length)sop='1';else sop=C.map(function(p){return term(p,V,false)}).join(' + ');
  var PI0=primes(N,zeros,dc),C0=cover(PI0,zeros),pos;
  if(!zeros.length)pos='1';else if(!ones.length)pos='0';else pos=C0.map(function(p){return term(p,V,true)}).join('');
  return {sop:sop,pos:pos,PI:PI,C:C,C0:C0,zeros:zeros};}
return {parse:parse,table:table,minimize:minimize,term:term};
})();
if(typeof module!=='undefined')module.exports=LG;
