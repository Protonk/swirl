// Standalone bulk player. Build with rustc -O --edition=2021 growth/native.rs.
// The exits and tags are flat u32 buffers. Each junction writes disjoint exits.
use std::{env, mem, process};

const PORTS: usize = 24;

fn mix(mut x: u32) -> u32 {
    x = (x ^ (x >> 16)).wrapping_mul(0x7feb352d);
    x = (x ^ (x >> 15)).wrapping_mul(0x846ca68b);
    x ^ (x >> 16)
}

struct Post {
    n: usize,
    exits: Vec<u32>,
    tags: Vec<u32>,
    next: Vec<u32>,
    cells: Vec<u32>,
    frozen: bool,
}

fn cell([x, y, z]: [usize; 3], n: usize) -> usize {
    ((z % n * n) + y % n) * n + x % n
}

impl Post {
    fn new(n: usize, seed: u32, mode: &str, cross: bool) -> Self {
        let vol = n.pow(3);
        let count = vol * PORTS;
        let mut exits = vec![0; count];
        let mut tags = vec![0; count];
        let mut cells: Vec<u32> = (0..count).map(|i| (i / PORTS) as u32).collect();
        for v in 0..vol {
            for plane in 0..3 {
                let face = (3 * v + plane) as u32;
                let kind = mix(seed ^ (4 * face));
                let slow = !mode.contains("equal") && mode != "chain" && kind & 1 == 1;
                let axis = (kind >> 1) as usize & 1;
                let points = [(0, 0), (1, 0), (1, 1), (0, 1)].map(|(u, w)| {
                    let mut p = [v % n, v / n % n, v / (n * n)];
                    p[plane] += u;
                    p[(plane + 1) % 3] += w;
                    if plane == 2 && mode.contains("weave") {
                        p[1] += w;
                    }
                    p
                });
                for rev in 0..2 {
                    let d = if rev == 0 { 1 } else { 3 };
                    let mut ring = [0_usize; 6];
                    let mut len = 0;
                    for step in 0..4 {
                        let k = step * d % 4;
                        let p = points[k];
                        ring[len] = PORTS * cell(p, n) + 8 * plane + 4 * rev + k;
                        len += 1;
                        if slow && (k + rev) % 2 == axis {
                            let q = points[(k + d) % 4];
                            let corner = [0, 1, 2].map(|i| (p[i] + q[i]) / 2);
                            ring[len] = exits.len();
                            len += 1;
                            cells.push(cell(corner, n) as u32);
                            exits.push(0);
                            tags.push(0);
                        }
                    }
                    for i in 0..len {
                        exits[ring[i]] = ring[(i + 1) % len] as u32;
                    }
                    let mut phase = mix(seed ^ (4 * face + rev as u32 + 1)) as usize % len;
                    if mode == "chain" {
                        let [x, y, z] = points[0];
                        if plane == 0 && rev == 0 && z == 0 && x == y && x < n - 1 {
                            phase = 2 * (x % 2);
                        } else if (x + y + z + phase) % 2 == 0 {
                            phase = (phase + 1) % 4;
                        }
                    }
                    tags[ring[phase]] = 2 * face + rev as u32 + 1;
                }
            }
        }
        if cross {
            let first = mix(!seed) as usize % vol;
            let pair = (0..vol).find_map(|offset| {
                let a = (first + offset) % vol * PORTS;
                let mut ports = a..a + PORTS;
                Some((
                    ports.clone().find(|&i| tags[i] > 0)?,
                    ports.find(|&i| tags[i] == 0)?,
                ))
            });
            let (a, b) = pair.expect("no mixed junction");
            exits.swap(a, b);
        }
        Self {
            n,
            next: vec![0; tags.len()],
            exits,
            tags,
            cells,
            frozen: mode.contains("frozen"),
        }
    }

    fn step(&mut self, reverse: bool) {
        // Everyone first uses the old addresses. In reverse, the new exits
        // lead to the same occupied SET, though possibly the wrong tags.
        let sites = self.n.pow(3);
        if !reverse {
            for (&j, &x) in self.exits.iter().zip(&self.tags) {
                self.next[j as usize] = x;
            }
        }
        if !self.frozen {
            for base in (0..sites * PORTS).step_by(PORTS) {
                let mut pair = [0; 2];
                let mut hits = 0;
                for i in base..base + PORTS {
                    let j = if reverse { self.exits[i] as usize } else { i };
                    if self.tags[j] != 0 {
                        if hits < 2 {
                            pair[hits] = i;
                        }
                        hits += 1;
                        if hits == 3 {
                            break;
                        }
                    }
                }
                if hits == 2 {
                    self.exits.swap(pair[0], pair[1]);
                }
            }
        }
        if reverse {
            for (x, &j) in self.next.iter_mut().zip(&self.exits) {
                *x = self.tags[j as usize];
            }
        }
        mem::swap(&mut self.tags, &mut self.next);
    }

    fn digest(&self) -> u32 {
        let mut h: u32 = 2166136261;
        for (&i, &j) in self.exits.iter().zip(&self.tags) {
            h = (h ^ i).wrapping_mul(16777619);
            h = (h ^ j).wrapping_mul(16777619);
        }
        h
    }

    fn report(&self, tick: usize) {
        let mut seen = vec![false; self.exits.len()];
        let (mut count, mut longest) = (0, 0);
        for i in 0..self.exits.len() {
            if seen[i] {
                continue;
            }
            let (mut j, mut len) = (i, 0);
            while !seen[j] {
                seen[j] = true;
                len += 1;
                j = self.exits[j] as usize;
            }
            assert_eq!(j, i);
            count += 1;
            longest = longest.max(len);
        }
        let mut boxes = vec![0_i64; self.n.pow(3)];
        for (&tag, &v) in self.tags.iter().zip(&self.cells) {
            if tag != 0 {
                boxes[v as usize] += 1;
            }
        }
        assert_eq!(boxes.iter().sum::<i64>(), 6 * boxes.len() as i64);
        let hash = self.digest();
        let n = self.n;
        let mut w = 1;
        let mut tmp = vec![0_i64; boxes.len()];
        loop {
            let mean = 6 * (w as i64).pow(3);
            let err: i64 = boxes.iter().map(|&x| (x - mean).pow(2)).sum();
            let peak = boxes.iter().max().unwrap();
            println!(
                "{tick},{hash:08x},{},{count},{longest},{w},{peak},{err}",
                self.exits.len()
            );
            if 2 * w > n {
                break;
            }
            // All origins, including those crossing every seam. Combine adjacent
            // cubes in x, y, z successively, never subsampling the grid.
            for stride in [1, n, n * n] {
                for i in 0..boxes.len() {
                    let j = if i / stride % n + w < n {
                        i + w * stride
                    } else {
                        i - (n - w) * stride
                    };
                    tmp[i] = boxes[i] + boxes[j];
                }
                mem::swap(&mut tmp, &mut boxes);
            }
            w *= 2;
        }
    }
}

fn usage() -> ! {
    eprintln!("usage: post SIDE SEED KNOCKS INTERVAL mixed|equal|chain|weave|frozen|frozen-weave|frozen-equal straight|crossed [rewind]");
    process::exit(2);
}

fn main() {
    let args: Vec<_> = env::args().collect();
    if !(args.len() == 7 || (args.len() == 8 && args[7] == "rewind")) {
        usage();
    }
    let num = |i: usize| args[i].parse::<usize>().unwrap_or_else(|_| usage());
    let (n, seed, steps, interval) = (num(1), num(2), num(3), num(4));
    let mode = args[5].as_str();
    if !(3..=96).contains(&n)
        || seed > u32::MAX as usize
        || interval == 0
        || (mode == "chain" && n % 2 != 0)
        || !matches!(
            mode,
            "mixed" | "equal" | "chain" | "weave" | "frozen" | "frozen-weave" | "frozen-equal"
        )
        || !matches!(args[6].as_str(), "straight" | "crossed")
    {
        usage();
    }
    let mut post = Post::new(n, seed as u32, mode, args[6] == "crossed");
    let original = if args.len() == 8 {
        Some((post.exits.clone(), post.tags.clone()))
    } else {
        None
    };
    println!("tick,digest,slots,cycles,longest,width,peak,ssd");
    post.report(0);
    for t in 1..=steps {
        post.step(false);
        if t % interval == 0 || t == steps {
            post.report(t);
        }
    }
    if let Some((exits, tags)) = original {
        for _ in 0..steps {
            post.step(true);
        }
        assert!(post.exits == exits && post.tags == tags);
        eprintln!("rewind matched all routes and letters");
    }
}
