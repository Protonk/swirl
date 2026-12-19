// The register is made at preparation. Only the mark between the two ends
// decides whether to pass a sighting at a particular reading.
const Roads = (function forFan(flow) {
  'use strict';
  const {threads, END, at, sub} = flow;
  const height = p => threads[p.thread].stride * p.j;

  // Every positive height has the same list of threads as its negative.
  // The gap at zero is real. No unmarked crossing can relay a sighting.
  const first = new Uint32Array(1 + END * Math.max(...threads.map(t=>t.stride)));
  const next = new Uint32Array(1 + END*threads.length);
  for (let i=0; i<threads.length; i++) {
    const {stride} = threads[i];
    for (let j=1; j<=END; j++) {
      const h = stride*j, k = i*END+j;
      next[k] = first[h];
      first[h] = k;
    }
  }

  const square = x => BigInt(x)*BigInt(x);
  const margin = 2**28;
  function compare(x,y,u,v) {
    const d = square(x)+square(y)-square(u)-square(v);
    return d < 0n ? -1 : d > 0n ? 1 : 0;
  }

  // The transverse coordinates are integers below 2^36 in magnitude.
  // Even doubled offsets are below 2^38. The sum of two rounded squares
  // errs by < 2^26. Settle close comparisons, including ties, in integers.
  function between(m,sumX,sumY) {
    let best = Infinity, bx, by, winner = -1;
    for (let k=first[Math.abs(m)]; k; k=next[k]) {
      const i = Math.floor((k-1)/END), t = threads[i];
      const x = 2*m*t.sx-sumX, y = 2*m*t.sy-sumY;
      const d = x*x+y*y;
      if (d > best+margin) continue;
      if (d >= best-margin) {
        const order = compare(x,y,bx,by);
        if (order > 0) continue;
        if (order === 0) { winner = -1; continue; }
      }
      best = d; bx = x; by = y; winner = i;
    }
    return winner;
  }

  // A different lift changes the vertical midpoint only. The source
  // keeps its own preparation coordinates and its own shear displacement.
  function relay(eye,source,turns=0) {
    const a = height(eye), b = height(source), m = (a+b+turns*flow.N)/2;
    if (a===m || !Number.isInteger(m)) return null;
    const p = threads[eye.thread], q = threads[source.thread];
    const i = between(m, a*p.sx+b*q.sx, a*p.sy+b*q.sy);
    return i<0 ? null : {thread:i, j:m/threads[i].stride};
  }

  // One small integer per source. Only the two most recent seats are kept.
  const seats = new Map();
  function register(eye) {
    const key = eye.thread+','+eye.j;
    if (seats.has(key)) return seats.get(key);
    const a = height(eye), e = threads[eye.thread], x = a*e.sx, y = a*e.sy;
    const routes = new Int16Array(threads.length*(2*END+1)).fill(-1);
    for (let i=0; i<threads.length; i++) {
      const t = threads[i], base = i*(2*END+1)+END;
      for (let j=-END; j<=END; j++) {
        const b = t.stride*j;
        if (j && a!==b && !((a+b)&1)) {
          routes[base+j] = between((a+b)/2, x+b*t.sx, y+b*t.sy);
        }
      }
    }
    if (seats.size===2) seats.delete(seats.keys().next().value);
    seats.set(key,routes);
    return routes;
  }

  // Heights advance equally on the two legs of each road.
  function passes(x,y,z,u,v,w=z) {
    const d = x*u+y*v+z*w;
    if (Math.abs(d)>margin) return d>0;
    return BigInt(x)*BigInt(u)+BigInt(y)*BigInt(v)+BigInt(z)*BigInt(w)>0n;
  }

  function open(n,eye,mid,source) {
    const p = at(n,mid);
    const [x,y,z] = sub(p,at(n,eye)), [u,v] = sub(at(n,source),p);
    return passes(x,y,z,u,v);
  }

  // z and rz point from the respective seats towards their relays.
  // Here m and w differ by zero or four periods, so the two relays
  // get exactly the same stored displacement on every reading.
  function path(level,i,j,l,r,m,w) {
    const {PHASE,PITCH}=flow, t=threads[i], h=j*t.stride;
    return {i,j,z:(m-level)*PITCH,rz:(w-level)*PITCH,
      layer:(PHASE+h)&65535,half:(PHASE+m)&65535,
      x:h*t.sx,y:h*t.sy,lx:m*threads[l].sx,ly:m*threads[l].sy,
      rx:w*threads[r].sx,ry:w*threads[r].sy};
  }
  const byLastLeg=(p,q)=>p.z-q.z || p.lx-q.lx || p.ly-q.ly;

  // Try every marked place P as a join between two existing roads.
  // Their relays lie on one layer and move together. P must be strictly
  // inside the ball with those relays as diameter for its turn to pass.
  // Reject whole histories whose vertical separation alone rules it out.
  function ordinary(a,b,keys) {
    const level=height(a), {PITCH}=flow;
    if (level!==height(b)) throw Error('The seats must be level');
    const list=[];
    function include(i,j,l,r) {
      if (l<0 || r<0 || l===r) return;
      const t=threads[i], h=j*t.stride, m=(level+h)/2, z=(m-level)*PITCH;
      const p=threads[l], q=threads[r];
      const x=m*(p.sx-q.sx), y=m*(p.sy-q.sy);
      if (Math.abs(x)+Math.abs(y)<=2*Math.abs(z) || compare(x,y,2*z,0)<=0) return;
      list.push(path(level,i,j,l,r,m,m));
    }
    if (keys) {
      // The index names only joints. Repeat both elections over the entire
      // fan, including marks which never participate in an open path.
      for (const key of keys) {
        const thread=Math.floor(key/(2*END+1)), j=key%(2*END+1)-END;
        const joint={thread,j};
        include(thread,j,relay(a,joint)?.thread ?? -1,relay(b,joint)?.thread ?? -1);
      }
      // Equal last legs now arrive together. Keep every separate turn test.
      list.sort(byLastLeg);
    } else {
      const left=register(a), right=register(b);
      for (let i=0;i<threads.length;i++) {
        const base=i*(2*END+1)+END;
        for (let j=-END;j<=END;j++) include(i,j,left[base+j],right[base+j]);
      }
    }

    return {visit:crossings(a,b,list),list};
  }

  function joins(a,b,keys) {
    return ordinary(a,b,keys).visit;
  }

  // Admit a second family of roads. From A, P lies between A and a
  // copy of B eight periods away. From B, seek that same P eight
  // periods back. Both elections still use the whole fan.
  function windings(a,b) {
    const {N}=flow, level=height(a), list=[];
    if (level!==height(b)) throw Error('The seats must be level');
    const ax=level*threads[a.thread].sx, ay=level*threads[a.thread].sy;
    const bx=level*threads[b.thread].sx, by=level*threads[b.thread].sy;
    for (let i=0;i<threads.length;i++) {
      const t=threads[i];
      for (let j=-END;j<=END;j++) {
        const h=j*t.stride, delta=h-level, m=(level+h)/2;
        if (!j || Math.abs(delta)<N || Math.abs(delta)>=8*N) continue;
        // The aperture selects last relays of stride 64 or 128.
        // Skip impossible levels, then check who actually won.
        if (m%64 || Math.abs(m)>128*END) continue;
        const x=h*t.sx, y=h*t.sy, l=between(m,ax+x,ay+y);
        if (l<0 || (threads[l].stride!==64 && threads[l].stride!==128)) continue;
        const w=m-Math.sign(delta)*4*N, r=between(w,bx+x,by+y);
        if (r>=0) list.push(path(level,i,j,l,r,m,w));
      }
    }
    list.sort(byLastLeg);
    return {visit:crossings(a,b,list),size:list.length};
  }

  // Reversing a path exchanges its end tests and preserves its middle
  // test. Keep multiplicity even when several paths share a last leg.
  function crossings(a,b,list) {
    return function visit(n,fromRight,report) {
      const {dx,dy}=flow.plate(n), [ax,ay]=at(n,a), [bx,by]=at(n,b);
      let count=0;
      for (const p of list) {
        const x=p.x+dx[p.layer], y=p.y+dy[p.layer], z=p.z;
        const lx=p.lx+dx[p.half], ly=p.ly+dy[p.half];
        const rx=p.rx+dx[p.half], ry=p.ry+dy[p.half];
        if (!passes(x-lx,y-ly,z,rx-x,ry-y,-p.rz) ||
            !passes(lx-ax,ly-ay,z,x-lx,y-ly) ||
            !passes(rx-bx,ry-by,p.rz,x-rx,y-ry)) continue;
        count++;
        if (fromRight) report(lx-ax,ly-ay,z,p.i,p.j);
        else report(rx-bx,ry-by,p.rz,p.i,p.j);
      }
      return count;
    };
  }

  // An investigator can inspect who else contributes exactly the same
  // thing at this relay, even on readings outside the current exposure.
  // This enumeration never participates in admission or in painting.
  function senders(eye,mid,source) {
    const result=[], h=2*height(mid)-height(eye);
    const flags=Array.from({length:flow.LAST+1},(_,n)=>open(n,eye,mid,source));
    for (let i=0; i<threads.length; i++) {
      const j=h/threads[i].stride;
      if (!Number.isInteger(j) || Math.abs(j)>END || !j) continue;
      const other={thread:i,j};
      const via=relay(eye,other);
      if (via && via.thread===mid.thread && via.j===mid.j &&
          flags.every((flag,n)=>open(n,eye,mid,other)===flag)) result.push(other);
    }
    return result;
  }

  return {height, relay, register, passes, open, senders, ordinary, joins, windings, forFan};
})(typeof module !== 'undefined' ? require('./flow.js') : Night);
if (typeof module !== 'undefined') module.exports = Roads;
