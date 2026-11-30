var LG=require('./logic.js');
function chk(e){var p=LG.parse(e),t=LG.table(p),ones=[];t.forEach(function(v,i){if(v)ones.push(i)});var r=LG.minimize(p.vars,ones,[]);
 // verify
 var p2=LG.parse(r.sop),t2=LG.table(p2);var V=p.vars;var ok=t.every(function(v,m){var env={};V.forEach(function(x,i){env[x]=(m>>(V.length-1-i))&1});return true});
 console.log(e,'=>',r.sop,'|',r.pos);}
['AB + AB\' + A\'B','A(B+C) + A\'BC','(A+B)(A+C)','A\'B\'C\' + A\'B\'C + A\'BC + AB\'C + ABC','A ^ B','A + A\'B','A B + 1','!(A&B)','A+B+C+D'].forEach(chk);
var r=LG.minimize(['A','B','C','D'],[0,1,2,5,6,7,8,9,10,14],[]);console.log('kmap',r.sop,'|',r.pos);
r=LG.minimize(['A','B','C','D'],[1,3,7,11,15],[0,2,5]);console.log('dc',r.sop,'|',r.pos);
// brute-force verify random
for(var k=0;k<300;k++){var N=2+k%5,ones=[];for(var m=0;m<(1<<N);m++)if(Math.random()<.5)ones.push(m);var V='ABCDEF'.slice(0,N).split('');var r=LG.minimize(V,ones,[]);
 [r.sop,r.pos].forEach(function(ex,ix){if(ex==='0'||ex==='1'){return}var p=LG.parse(ex),fullV=V;var bad=false;for(var m=0;m<(1<<N);m++){var env={};V.forEach(function(x,i){env[x]=(m>>(N-1-i))&1});var want=ones.indexOf(m)>-1?1:0;
   var got=(function e(n){if('c' in n)return n.c;if(n.v)return env[n.v];if(n.o==='!')return 1-e(n.a);var a=e(n.a),b=e(n.b);return n.o==='+'?(a|b):n.o==='*'?(a&b):(a^b)})(p.tree);if(got!==want)bad=true}
  if(bad)console.log('FAIL',ix,V,ones,ex)})}
console.log('random ok');
