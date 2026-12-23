// Fixed-denominator cutoff regression; standalone, no volume solver.
// Run: node verification/fixed-denominator/check-split.js
"use strict";
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function digits(a,q){const w=[];while(a){w.push(Math.floor(q/a));[q,a]=[a,q%a];}return w;}
function fraction(w){let p0=1,p1=0,q0=0,q1=1;for(const a of w){[p0,p1]=[p1,a*p1+p0];[q0,q1]=[q1,a*q1+q0];}return [p1,q1];}
function prefix(w,q){let old=0,k=1,n=0;for(const a of w){const d=a*k+old;if(d*d>q)break;[old,k]=[k,d];n++;}return w.slice(0,n);}
function equal(a,b){return a.length===b.length&&a.every((x,i)=>x===b[i]);}
function canonical(w){const r=w.slice();if(r.length>1&&r.at(-1)===1){r.pop();r[r.length-1]++;}return r;}
function check(ok,msg,a,q){if(!ok)throw new Error(msg+" at "+a+"/"+q);}
let count=0,gap=[0,0],odd=0,reverseNoncanonical=0,fold=0;
for(let q=5;q<=1000;q++)for(let a=1;a<q;a++){
  if(gcd(a,q)!==1)continue;
  const w=digits(a,q),e=w.slice();
  if(e.length%2){const z=e.pop();e.push(z-1,1);odd++;}
  const [ae,qe]=fraction(e);check(e.length%2===0&&ae===a&&qe===q,"parity",a,q);
  const rev=e.slice().reverse(),[b,qb]=fraction(rev);
  check(qb===q&&b>0&&b<q&&(a*b+1)%q===0,"reverse numerator",a,q);
  const rc=canonical(rev);
  if(!equal(rc,rev))reverseNoncanonical++;
  check(equal(rc,digits(b,q)),"canonical reverse",a,q);
  const l=prefix(e,q),r=prefix(rev,q);
  check(equal(l,prefix(w,q))&&equal(r,prefix(rc,q)),"cutoff parity invariance",a,q);
  const g=e.length-l.length-r.length;check(g===0||g===1,"uncovered digits",a,q);
  if(a*2>q){const folded=[w[1]+1,...w.slice(2)];check(w[0]===1&&equal(folded,digits(q-a,q)),"lower half reflection",a,q);fold++;}
  gap[g]++;count++;
}
check(count===304186&&gap[0]===41008&&gap[1]===263178,"aggregate fixture",0,0);
console.log(JSON.stringify({denominators:"5..1000",fractions:count,gaps:gap,odd,reverseNoncanonical,fold}));
