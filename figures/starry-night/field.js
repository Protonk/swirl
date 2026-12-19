// Same two seats and the same shear. Let all 4,096 strands compete
// for the appointments, including the ones used to recover the aim.
const Field = (() => {
  'use strict';
  const node=typeof module !== 'undefined';
  const flow=node ? require('./flow.js').prepare(require('./fine-passage.js'),require('./circuits.js')) : Night;
  const routes=node ? require('./roads.js').forFan(flow) : Roads;
  const scope=node ? require('./star.js').instrument(flow,routes) : Star;

  function opening(portrait) {
    // Frame the coils above the horizon. The pole stays put.
    return scope.roll(scope.opening(portrait).axes,portrait ? 1.304 : -.126);
  }

  // Store every different last leg with its multiplicity. Reports can
  // coincide in the eye even though the turns that earned them differ.
  function receiver(keys) {
    return group(routes.joins(...scope.eyes,keys),new Int32Array(keys.length*4));
  }

  function windingReceiver({visit,size}=routes.windings(...scope.eyes)) {
    // A single component can exceed two turns. Preserve the signed
    // integers even when they no longer fit in an Int32Array.
    return group(visit,new Float64Array(size*4));
  }

  function group(visit,buffer) {
    const limit=buffer instanceof Int32Array ? 2**31 : 2**53;
    let end;
    function save(x,y,z) {
      if (end && buffer[end-4]===x && buffer[end-3]===y && buffer[end-2]===z) {
        buffer[end-1]++;
        return;
      }
      if (Math.max(Math.abs(x),Math.abs(y),Math.abs(z))>=limit)
        throw Error('A sight exceeds the plate store');
      buffer[end++]=x; buffer[end++]=y; buffer[end++]=z; buffer[end++]=1;
    }
    return n=>{
      end=0;
      visit(n,true,save);
      return buffer.slice(0,end);
    };
  }
  // A shutter uses one more reading than its span while it slides.
  // Check the date as well as the slot, including after a resize or reset.
  function windowed(receive,capacity) {
    const ring=new Array(capacity);
    return n=>{
      const slot=n%capacity;
      if (ring[slot]?.n!==n) ring[slot]={n,rays:receive(n)};
      return ring[slot].rays;
    };
  }
  return {flow,routes,scope,opening,receiver,windingReceiver,windowed};
})();
if (typeof module !== 'undefined') module.exports=Field;
