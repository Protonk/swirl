// One phase stamp per eye. Half a lap later every sight turns half a turn.
// The colour print can therefore reuse the first 1,024 lines.
const SkyPlate = (() => {
  'use strict';
  const {size, directions, look} = typeof module==='undefined' ? AntSky : require('./road.js');
  const lap = size/2, W = 1536, H = 2*lap;
  const cols = W/4, rows = H/4;

  // Surface grain belongs to the print. It never decides a turn or a bearing.
  function fleck(k) {
    k = Math.imul(k ^ k>>>16, 0x7feb352d);
    k = Math.imul(k ^ k>>>15, 0x846ca68b);
    return (k ^ k>>>16) >>> 0;
  }

  function receive(atMarks=false) {
    return Array.from({length:lap}, (_,eye) => {
      const rays = [];
      const counts = look(eye, (slot, d, side, r) => {
        // Leave half a receptor at the cut so slot zero prints whole.
        rays.push(atMarks ? (slot+.5)/directions : (side/(4*r)+.5/directions)%1, slot);
      });
      return {counts, rays:new Float32Array(rays)};
    });
  }

  // The upper and lower edges meet with the two halves exchanged. Even the
  // soft light must cross this join, including in the middle of an exposure.
  function index(x,y,w,h) {
    if (y<0) { y+=h; x+=w/2; }
    if (y>=h) { y-=h; x+=w/2; }
    return y*w + (x+w)%w;
  }

  function deposit(f,w,h,x,y,light) {
    const i=Math.floor(x), j=Math.floor(y), a=x-i, b=y-j;
    f[index(i,j,w,h)] += light*(1-b)*(1-a);
    f[index(i+1,j,w,h)] += light*(1-b)*a;
    f[index(i,j+1,w,h)] += light*b*(1-a);
    f[index(i+1,j+1,w,h)] += light*b*a;
  }

  function soften(a, tmp, r) {
    const d=2*r+1;
    for (let y=0;y<rows;y++) {
      let sum=0;
      for (let x=-2*r;x<cols;x++) {
        sum+=a[index(x+r,y,cols,rows)];
        if (x>0) sum-=a[index(x-r-1,y,cols,rows)];
        if (x>=0) tmp[y*cols+x]=sum/d;
      }
    }
    for (let x=0;x<cols;x++) {
      let sum=0;
      for (let y=-2*r;y<rows;y++) {
        sum+=tmp[index(x,y+r,cols,rows)];
        if (y>0) sum-=tmp[index(x,y-r-1,cols,rows)];
        if (y>=0) a[y*cols+x]=sum/d;
      }
    }
  }

  function halo(field) {
    const tmp=new Float32Array(field.length), out=new Float32Array(field.length);
    for (const [r,weight] of [[1,.035],[3,0],[3,.042],[10,0],[9,.052]]) {
      soften(field,tmp,r);
      if (weight) for (let i=0;i<out.length;i++) out[i]+=field[i]*weight;
    }
    return out;
  }

  function read(f,x,y) {
    const i=x>>2, j=y>>2, a=(x&3)/4, b=(y&3)/4, p=j*cols+i;
    const l=index(i+1,j,cols,rows), m=index(i,j+1,cols,rows), n=index(i+1,j+1,cols,rows);
    return (1-b)*((1-a)*f[p]+a*f[l])+b*((1-a)*f[m]+a*f[n]);
  }

  // Every report contributes one unit at its bearing. Keep a second copy
  // weighted by the crowd in the receptor, for the colour of the glow.
  function expose(lines) {
    const dust=new Float32Array(W*H), flux=new Float32Array(cols*rows);
    const warmth=new Float32Array(flux.length);
    for (let k=0;k<lap;k++) {
      const {counts,rays}=lines[k];
      for (let i=0;i<rays.length;i+=2) {
        const x=W*rays[i], y=H-1-2*k;
        const heat=Math.min(1,Math.max(0,(Math.sqrt(counts[rays[i+1]])-1.45)*.27));
        deposit(flux,cols,rows,x/4,y/4,1);
        deposit(warmth,cols,rows,x/4,y/4,heat);
        const seed=fleck(k*size+i);
        const a=(seed&1023)*Math.PI/512;
        const radius=1.8/((seed>>>10&1023)/1024+.01)-1.75;
        const grain=(seed>>>20)/4096;
        deposit(dust,W,H,x+radius*Math.cos(a),y+radius*Math.sin(a),
          .22+grain**5+15*grain**96);
      }
    }
    return {flux,warmth,dust};
  }

  function develop({flux,warmth,dust},data) {
    const blue=halo(flux), amber=halo(warmth);
    const curve=Float32Array.from({length:4096},(_,i)=>255*(1-Math.exp(-i/512)));
    // A bright grain bleeds a little light onto the surrounding emulsion.
    // The same kernel applies to every point on the negative.
    const bloom=new Float32Array(dust.length);
    for (let y=0,p=0;y<H;y++) for (let x=0;x<W;x++,p++) {
      const spill=dust[p]-2;
      if (spill<=0) continue;
      for (let dy=-9;dy<=9;dy++) for (let dx=-9;dx<=9;dx++) {
        const r=dx*dx+dy*dy;
        if (r<81) bloom[index(x+dx,y+dy,W,H)]+=.3*spill*(1/(1+r)-1/82);
      }
    }
    for (let y=0,p=0;y<H;y++) for (let x=0;x<W;x++,p++) {
      const light=read(blue,x,y), heat=read(amber,x,y);
      const u=heat/(light+.005), l=light*.48+dust[p]+bloom[p];
      const a=Math.min(4095,Math.floor((54+564*u)*l));
      const b=Math.min(4095,Math.floor((235+105*u)*l));
      const c=Math.min(4095,Math.floor((424-323*u)*l));
      data[4*p]=curve[a]; data[4*p+1]=curve[b]; data[4*p+2]=curve[c]; data[4*p+3]=255;
    }
  }

  function print(lines) {
    const film=document.createElement('canvas');
    film.width=W; film.height=H;
    const ctx=film.getContext('2d',{alpha:false});
    const image=ctx.createImageData(W,H);
    develop(expose(lines),image.data);
    ctx.putImageData(image,0,0);
    return film;
  }

  function surface(w,h) {
    const canvas=document.createElement('canvas');
    canvas.width=w; canvas.height=h;
    return canvas;
  }

  function ground(w,h) {
    const page=surface(w,h);
    const g=page.getContext('2d');
    const grad=g.createLinearGradient(0,0,w,h);
    grad.addColorStop(0,'#030613');
    grad.addColorStop(.47,'#09162b');
    grad.addColorStop(1,'#050a18');
    g.fillStyle=grad;
    g.fillRect(0,0,w,h);
    const grain=g.getImageData(0,0,w,h);
    for(let i=0;i<w*h;i++) {
      const delta=(fleck(i)&31)/4-4;
      for(let c=0;c<3;c++) grain.data[4*i+c]+=delta;
    }
    g.putImageData(grain,0,0);
    return page;
  }

  // Each half-lap is a copy of the same print, shifted half a turn.
  function draw(c,paper,film,time,pitch) {
    const {width:w,height:h}=paper;
    c.drawImage(paper,0,0);
    c.save();
    c.globalCompositeOperation='lighter';
    const tile=Math.floor(time/lap);
    for(let i=tile;i<=tile+1;i++) {
      const base=h+(time-i*lap)*pitch;
      if(base<=0)break;
      const x=i%2===0 ? 0 : -w*.5;
      c.drawImage(film,x,base-lap*pitch,w,lap*pitch);
      if(x)c.drawImage(film,x+w,base-lap*pitch,w,lap*pitch);
    }
    c.restore();
  }

  return {receive, print, develop, expose, deposit, index, lap, fleck, W, H, ground, draw};
})();
if (typeof module !== 'undefined') module.exports = SkyPlate;
