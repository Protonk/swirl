const Ink = (function (flow,roads,star) {
  'use strict';
  const {threads, END, PHASE, PITCH, camera, plate} = flow;
  function lens(w,h,zoom,wide=false) {
    if (!wide) return Math.max(h*.797,w*.475)*zoom;
    return (w>=h ? Math.min(w*.159,h*.43) : Math.min(w*.265,h*.13))*zoom;
  }

  // The two pairs straddle the edge of a pinhole camera's field. A
  // stereographic plate preserves every straight sight through its centre.
  // Its antipode has no finite image. Do not fold it onto the pole.
  function depthOf(wide,x,y,z,depth) {
    if (!wide) return depth;
    const length=Math.sqrt(x*x+y*y+z*z);
    const d=(length+depth)/2;
    return d>length*Number.EPSILON ? d : 0;
  }

  // Offsets from the optical centre in units of the focal length.
  function project(axes,ray,wide) {
    const [r,u,f]=axes;
    const d=depthOf(wide,ray[0],ray[1],ray[2],flow.dot(f,ray));
    return d>0 ? [flow.dot(r,ray)/d,-flow.dot(u,ray)/d] : null;
  }

  function direction([r,u,f],x,y,wide) {
    const along=wide ? 1-(x*x+y*y)/4 : 1;
    return flow.unit(flow.add(flow.add(f.map(v=>v*along),r,x),u,-y));
  }

  function deposit(data,width,x,y,copies=1) {
    const px=x|0, py=y|0, a=Math.round(256*(x-px)), b=Math.round(256*(y-py)), k=py*width+px;
    data[k]+=copies*(256-a)*(256-b);
    data[k+1]+=copies*a*(256-b);
    data[k+width]+=copies*(256-a)*b;
    data[k+width+1]+=copies*a*b;
  }

  // A negative repeat takes back exactly what the same reading put down.
  // The lens must stay fixed between the two visits.
  function expose(sheet,[r,u,f],rays,repeats=1) {
    const {width,height,data}=sheet, focus=lens(width,height,.8,true);
    const cx=(width-1)/2, cy=(height-1)/2;
    let visible=0;
    for (let i=0;i<rays.length;i+=4) {
      const x=rays[i], y=rays[i+1], z=rays[i+2], copies=rays[i+3];
      const depth=depthOf(true,x,y,z,f[0]*x+f[1]*y+f[2]*z);
      if (depth<=0) continue;
      const ratio=focus/depth;
      const X=cx+(r[0]*x+r[1]*y+r[2]*z)*ratio;
      if (X<0 || X>=width-1) continue;
      const Y=cy-(u[0]*x+u[1]*y+u[2]*z)*ratio;
      if (Y<0 || Y>=height-1) continue;
      deposit(data,width,X,Y,copies*repeats);
      visible+=copies;
    }
    sheet.single=true;
    sheet.hits+=visible*repeats;
    sheet.count+=repeats;
  }

  // Give the winding roads a short exposure centred on the long one.
  // The curl is already there on a single reading. A long exposure
  // fills the gaps between its turns.
  const short=4;
  function coils(sheet,axes,wind,start,span,repeats) {
    const offset=start+(span-short)/2;
    for (let i=0;i<short;i++) expose(sheet,axes,wind(offset+i),repeats);
  }

  // Average eight neighbouring 49-reading exposures before developing.
  // This eases each end of a trail without inventing positions in between.
  function shutter(sheet,axes,read,wind,lastReading=flow.LAST) {
    const width=49, neighbours=8, span=width+neighbours-1;
    const last=lastReading+1-span, repeats=16;
    let first;
    // Slide the edge of the shutter. Fractional coverage of a reading
    // changes its share of the exposure, never the bearing of a report.
    function slide(low,amount) {
      for (let i=low;i<low+neighbours;i++) {
        expose(sheet,axes,read(i),-amount);
        expose(sheet,axes,read(i+width),amount);
      }
      const offset=low+(span-short)/2;
      expose(sheet,axes,wind(offset),-amount*repeats);
      expose(sheet,axes,wind(offset+short),amount*repeats);
    }
    function show(next) {
      if (!Number.isSafeInteger(next*256) || next<0 || next>last) throw Error('No such exposure');
      if (first===undefined || Math.abs(next-first)>2) {
        first=Math.floor(next);
        sheet.data.fill(0);
        sheet.hits=sheet.count=0;
        for (let i=0;i<span;i++) {
          expose(sheet,axes,read(first+i),Math.min(i+1,neighbours,span-i));
        }
        coils(sheet,axes,wind,first,span,repeats);
      }
      while (first<next) {
        const low=Math.floor(first), end=Math.min(low+1,next);
        slide(low,end-first);
        first=end;
      }
      while (first>next) {
        const low=Math.ceil(first)-1, end=Math.max(low,next);
        slide(low,end-first);
        first=end;
      }
    }
    return {show,last};
  }

  // x,y,z in this loop are integers. Only the view and the paper use
  // floating-point geometry. Each visible address deposits one unit of ink.
  function visit(sheet, view, n, pick) {
    const {width, height, data} = sheet;
    const {eye, axes:[r,u,f]} = camera(view,n);
    const {dx,dy} = plate(n);
    const [ex,ey,ez] = eye;
    const routes = view.road==='relay' ? roads.register(view.eye) : null;
    const level = roads.height(view.eye);
    const focus = lens(width,height,view.zoom,view.wide);
    const cx = (width-1)/2, cy = (height-1)/2;
    const glass=view.star && sheet.glass;
    const magnification=1536*view.zoom/focus;
    const radius=glass ? (glass.width-1)/2 : 0;
    const aperture=radius/magnification;
    const z0 = PHASE * PITCH - ez;
    const maxX = width-1, maxY = height-1;
    let visible = 0;
    const single=view.road==='source';
    function report(x,y,z,i,j) {
      const depth = depthOf(view.wide,x,y,z,f[0]*x + f[1]*y + f[2]*z);
      if (depth <= 0) return;
      const ratio = focus/depth;
      const X = cx + (r[0]*x+r[1]*y+r[2]*z)*ratio;
      if (X<0 || X>=maxX) return;
      const Y = cy - (u[0]*x+u[1]*y+u[2]*z)*ratio;
      if (Y<0 || Y>=maxY) return;
      if (pick) {
        const d = (X-pick.x)**2+(Y-pick.y)**2;
        if (d < pick.limit) {
          pick.count++;
          if (d < pick.nearest) {
            pick.nearest = d;
            pick.address = {thread:i, j};
            pick.relay = routes || single ? roads.relay(view.eye,pick.address) : null;
            pick.n = n;
          }
        }
        return;
      }
      deposit(data,width,X,Y);
      // The narrow plate sees the same arrivals before pixel rounding.
      if (glass && Math.abs(X-cx)<aperture && Math.abs(Y-cy)<aperture) {
        deposit(glass.data,glass.width,
          radius+(X-cx)*magnification,radius+(Y-cy)*magnification);
        glass.hits++;
      }
      visible++;
    }

    if (single) star.light(view.eye,n,report);
    else for (let i=0; i<threads.length; i++) {
      const {stride, sx, sy} = threads[i];
      const base = i*(2*END+1)+END;
      for (let j=-END, h=-END*stride; j<=END; j++,h+=stride) {
        if (!j) continue;
        const l = (PHASE+h) & 65535;
        let x, y, z;
        if (routes) {
          const via = routes[base+j];
          if (via<0) continue;
          const m = (level+h)/2, p = (PHASE+m)&65535, t = threads[via];
          const mx = m*t.sx+dx[p], my = m*t.sy+dy[p];
          // Ask the middle mark first. Only its bearing reaches the eye.
          x = mx-ex; y = my-ey; z = (m-level)*PITCH;
          if (!roads.passes(x,y,z,sx*h+dx[l]-mx,sy*h+dy[l]-my)) continue;
        } else {
          x = sx*h+dx[l]-ex; y = sy*h+dy[l]-ey; z = z0+h*PITCH;
        }
        report(x,y,z,i,j);
      }
    }
    if (!pick) sheet.single=single;
    if (!pick) {sheet.count++; sheet.hits+=visible;}
    if (!pick && glass) glass.count++;
  }

  function paper(width,height) {
    return {width,height,data:new Float64Array(width*height),count:0,hits:0,layers:[]};
  }
  // A pigment scale for density. Zero is the colour of the unmarked paper.
  const colors = [
    [2,6,18],[6,17,49],[14,37,94],[12,60,141],[10,93,155],[12,136,173],
    [64,171,180],[172,208,181],[244,178,83],[255,201,65],[255,225,115],
    [255,241,169],[255,249,210],[255,253,235]
  ];
  const palette = new Uint8ClampedArray(65536 * 4);
  for (let i=0; i<65536; i++) {
    const p = Math.min(colors.length-1.0001, Math.log2(1+i/256)*1.88);
    const j=p|0, a=p-j;
    for (let c=0;c<3;c++) palette[4*i+c] = colors[j][c]*(1-a)+colors[j+1][c]*a;
    palette[4*i+3] = 255;
  }

  // Paper spreads the same ink over a range of widths. Area means go down
  // the pyramid, then bilinear interpolation brings their weighted sum back.
  function develop(sheet, pixels, quick=false, scale=lens(sheet.width,sheet.height,1)/660, sensitivity=1) {
    const {width, height, data, count} = sheet;
    // Eight stops more sensitivity for the sparse single-source exposure.
    // The deposits in both instruments still have exactly the same weight.
    const gain = sensitivity * (sheet.single ? 256 : 1) * 3.8 * Math.pow(scale,1.73) * 256 / (65536 * count);
    const weights = quick ? [.56,.26,.18] : [.422,.22,.143,.09,.064,.04,.021];
    const layers = sheet.layers;
    const wAt=i=>Math.ceil(width / 2**i), hAt=i=>Math.ceil(height / 2**i);
    layers[0] = data;
    for (let i=1; i<weights.length; i++) {
      const w=wAt(i), h=hAt(i), source=layers[i-1], W=wAt(i-1), H=hAt(i-1);
      const dest=layers[i] || (layers[i]=new Float32Array(w*h));
      for (let y=0,j=0;y<h;y++) {
        const row = 2*y+1<H ? W : 0;
        for (let x=0,k=y*2*W;x<w;x++,k+=2) {
          const next = (2*x+1<W ? k+1 : k);
          dest[j++]=(source[k]+source[next]+source[k+row]+source[next+row])*.25;
        }
      }
    }
    for (let i=weights.length-1; i>=0; i--) {
      const w=wAt(i),h=hAt(i);
      const finer=layers[i], coarser=layers[i+1], W=wAt(i+1), H=hAt(i+1);
      const weight=weights[i]*gain;
      const top=i===weights.length-1;
      for (let y=0,j=0;y<h;y++) {
        const a=(y>>1)*W,b=Math.max(0,Math.min(H-1,(y>>1)+(y%2?1:-1)))*W;
        for (let x=0;x<w;x++,j++) {
          let v=weight*finer[j];
          if (!top) {
            const c=x>>1,d=Math.max(0,Math.min(W-1,c+(x%2?1:-1)));
            v+=(9*coarser[a+c]+3*(coarser[a+d]+coarser[b+c])+coarser[b+d])/16;
          }
          if (i) finer[j]=v;
          else {
            const p=Math.min(65535,Math.round(v))*4;
            pixels[4*j]=palette[p];pixels[4*j+1]=palette[p+1];
            pixels[4*j+2]=palette[p+2];pixels[4*j+3]=255;
          }
        }
      }
    }
  }

  return {paper, visit, expose, coils, shutter, lens, project, direction, develop};
})(typeof module !== 'undefined' ? require('./flow.js') : Night,
   typeof module !== 'undefined' ? require('./roads.js') : Roads,
   typeof module !== 'undefined' ? require('./star.js') : Star);
if (typeof module !== 'undefined') module.exports = Ink;
