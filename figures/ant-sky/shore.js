// A bead is one arrival. Its lacquer, apparent size and the height of a
// bank of beads are properties of this print, downstream of the observer.
const Shore = (() => {
  'use strict';
  const {lap, fleck}=SkyPlate;
  const palette=[
    [22,43,74], [19,66,100], [14,95,132], [15,127,151],
    [32,156,153], [102,188,164], [239,171,92], [224,96,50], [182,56,38]
  ];
  const cell=56, poses=7;

  function lacquer() {
    const atlas=document.createElement('canvas');
    const w=atlas.width=cell*poses,h=atlas.height=cell*palette.length;
    const c=atlas.getContext('2d');
    const image=c.createImageData(w,h), data=image.data;
    for (let i=0;i<w;i++) for (let j=0;j<h;j++) {
      const a=Math.floor(i/cell), col=palette[Math.floor(j/cell)];
      const x=((i%cell+.5)/cell-.5)*2.17, y=((j%cell+.5)/cell-.5)*2.17;
      const angle=(a-3)*.23, cs=Math.cos(angle), sn=Math.sin(angle);
      const u=x*cs+y*sn, v=(y*cs-x*sn)/(.69+.055*(a%3));
      const q=v-.16*(u*u-.25);
      const r=u*u+q*q, p=(j*w+i)*4;
      if (r>1) continue;
      const z=Math.sqrt(1-r);
      const glint=Math.exp(-98*((u+.28*cs+.55*sn)**2+(q+.56*cs-.28*sn)**2));
      const side=Math.exp(-17*(.92+u*.4+q)**2);
      const rim=Math.exp(-140*(z-.28)**2);
      const light=Math.max(.04,.36+z*.35-y*.7-x*.21);
      const sky=Math.exp(-250*(y+.39*z+.13)**2)*(.14+z*.43);
      const belly=.56*Math.max(0,y+.2)*r;
      for(let k=0;k<3;k++)
        data[p+k]=col[k]*(light+belly)+[255,202,134][k]*(sky+side*.23+glint)
          +[88,151,184][k]*rim*(.24+.5*Math.max(0,-y))+100*glint;
      data[p+3]=255*Math.min(1,(1-r)*16);
    }
    c.putImageData(image,0,0);
    return atlas;
  }

  function bank(lines) {
    const atlas=lacquer();
    const cache=[];
    function dress(phase) {
      const {counts,rays}=lines[phase], beads=new Float32Array(6*rays.length/2);
      for (let i=0,j=0;i<rays.length;i+=2) {
        const n=counts[rays[i+1]], seed=fleck(phase*AntSky.size+i);
        const a=(seed&1023)/1024, b=(seed>>>10&1023)/1024, f=(seed>>>20)/4096;
        const swell=Math.min(1,Math.sqrt(n/40));
        const tint=Math.min(8,Math.floor(8*swell+b*1.9-1.2));
        beads[j++]=rays[i]; beads[j++]=1-.42*swell+(a-.5)*.13;
        beads[j++]=.68+f*.76; beads[j++]=b-.5;
        beads[j++]=cell*Math.floor(a*poses); beads[j++]=cell*tint;
      }
      return beads;
    }

    // Inverse perspective. Each new row belongs to the ant immediately
    // ahead of the last. The rows meet the eye in that same order.
    function draw(c,w,h,edge,time,reach) {
      const scale=Math.min(1.7,Math.sqrt(w*h/1024000)), first=Math.floor(time)+1;
      const depth=h-edge;
      for (let k=first;k<=time+1.23*reach;k++) {
        const phase=k&(lap-1), v=(k-time)/reach;
        const near=v/(4-3*v), turn=k&lap ? .5 : 0;
        const spread=w*(1+near*.6), bottom=depth*near;
        const size=(2.5+25*near)*scale;
        const beads=cache[phase] || (cache[phase]=dress(phase));
        for (let j=0;j<beads.length;j+=6) {
          let x=beads[j]+turn;
          if(x>=1) x--;
          const d=size*beads[j+2];
          x=w*.5+(x-.5)*spread+beads[j+3]*near*18*scale;
          if(x<-d || x>w+d) continue;
          const y=edge+bottom*beads[j+1];
          if(y>h+d) continue;
          c.drawImage(atlas,beads[j+4],beads[j+5],cell,cell,x-d*.5,y-d*.5,d,d);
        }
      }
    }
    return draw;
  }

  return {bank};
})();
