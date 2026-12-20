// A bead is one arrival. Its lacquer, apparent size and the height of a
// bank of beads are properties of this print, downstream of the observer.
const Shore = (() => {
  'use strict';
  const {fleck}=SkyPlate;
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

  // At each direction, lay out one grain per delivery. Close to an edge,
  // move the stack inwards so a high count can still be read in full.
  function bank() {
    const atlas=lacquer();
    return (c,counts,turn,w,h,y,selected)=>{
      const unit=w/counts.length, grain=Math.min(unit*1.12,h/52);
      const pitch=Math.max(grain*.80,Math.min(2.5,unit*1.7));
      for (let i=0;i<counts.length;i++) {
        const n=counts[i];
        if (!n) continue;
        const slot=(i+turn)%counts.length;
        const x=(slot+.5)*unit, step=Math.min(pitch,h/(n+1));
        const height=(n-1)*step;
        const top=Math.min(h-grain/2-height,Math.max(grain/2,y-height/2));
        const color=slot===selected ? 7 : Math.min(6,2+Math.floor(Math.sqrt(n)));
        for (let j=0;j<n;j++) {
          const pose=fleck(i*AntSky.size+j)%poses;
          c.drawImage(atlas,pose*cell,color*cell,cell,cell,
            x-grain/2,top+j*step-grain/2,grain,grain);
        }
      }
    };
  }
  return {bank};
})();
