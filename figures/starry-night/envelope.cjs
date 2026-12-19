// Offline bounds for every combination of the three circuit positions.
const {flow}=require('./field.js');
const {N,COEF,sine,current}=flow;
const square=x=>BigInt(x)*BigInt(x);
function upper(x,y) {
  // Use the floating estimate only as a starting point.
  const s=square(x)+square(y);
  let r=Math.ceil(Math.hypot(x,y));
  while (square(r)<s) r++;
  while (r>0 && square(r-1)>=s) r--;
  return r;
}

// Enclose the prefix sums of each circuit in a disk. Their sum stays
// in the sum of the disks even if their periods are relatively prime.
let [a,b]=flow.weights(flow.LAST), c=0, radius=0;
for (const {x,y,length} of current.lanes) {
  const u=Math.round(x[length/2]/2), v=Math.round(y[length/2]/2);
  let r=0;
  for (let i=0;i<length;i++) r=Math.max(r,upper(x[i]-u,y[i]-v));
  a+=u; c+=v; radius+=r;
}
const disk={a,b,c,radius};
const sin=i=>sine[i & (N-1)], cos=i=>sin(i+N/4);
// A point contains its integer position at the disk centre followed
// by its response to the two components of the variable coefficient.
function displacement(i) {
  const s=sin(i), t=cos(i);
  return [Math.round((a*s+b*sin(2*i)+c*t)/COEF),
          Math.round((a*t+b*cos(2*i)-c*s)/COEF), 0, s, t];
}
// On a leg the coefficient acts by a scaled rotation or reflection.
// Two ends at two settings cost at most two units per component.
function excursion(leg) {
  return Math.ceil(radius*upper(leg[3],leg[4])/COEF)+3;
}

function possible(p) {
  // At the middle turn the relays have the same displacement. The
  // join must be inside the ball whose diameter connects the relays.
  const leg=flow.sub(displacement(p.layer),displacement(p.half));
  const x=2*(p.x+leg[0])-p.lx-p.rx, y=2*(p.y+leg[1])-p.ly-p.ry;
  const lower=Math.max(0,upper(x,y)-1-2*excursion(leg));
  return square(lower)+square(2*p.z) < square(p.lx-p.rx)+square(p.ly-p.ry);
}
module.exports={disk,upper,displacement,excursion,possible};
