"use strict";
// Play from launch with the browser's own engine. Read the referee's
// snapshot only when all the letters have finished their journeys.
const {readFileSync} = require("node:fs");
const {World} = require("./post.js");
const [side, seed, knocks, mode, path] = process.argv.slice(2);
const world = new World(+side, +seed, mode, 1);
for (let t = 0; t < +knocks; t++) world.step();

const data = readFileSync(path);
if (data.length !== 8 * world.length) throw Error("different slot counts");
let offset = 0;
for (const field of ["exits", "letters"]) {
  for (let i = 0; i < world.length; i++, offset += 4) {
    const a = world[field][i], b = data.readUInt32LE(offset);
    if (a !== b) throw Error(`${field}[${i}] at knock ${world.tick}: JS ${a}, Rust ${b}`);
  }
}
console.log(`Browser and Rust agree on all ${world.length} exits and tagged slots at knock ${world.tick}.`);
