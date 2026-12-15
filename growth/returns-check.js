/* Emit the browser's exact receipts and door reports for growth.check. */
"use strict";
const Returns = require("./returns.js");
const films = [false,true].map(side=>Returns.play(side,1024).map(f=>{
  const value = f.action.zero.toString(16);
  const extra = Returns.trial(f.action,[2]).value.toString(16);
  const reset = Returns.trial(f.action,[2],true).value.toString(16);
  return [value,extra,reset,f.next,...f.houses.map(h=>h.verdict)];
}));
process.stdout.write(JSON.stringify(films));
