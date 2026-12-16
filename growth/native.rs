// Standalone bulk player. Build with rustc -O --edition=2021 growth/native.rs.
mod post;

use post::Post;
use std::{
    env,
    fs::File,
    io::{self, BufWriter, Write},
    mem, process,
};

fn squared_error(boxes: &[i64], mean: i64) -> i128 {
    boxes.iter().map(|&x| i128::from(x - mean).pow(2)).sum()
}

impl Post {
    // A single forward snapshot. The size in the CSV fixes both slice lengths.
    fn write_state(&self, mut writer: impl Write) -> io::Result<()> {
        for &word in self.exits().iter().chain(self.tags()) {
            writer.write_all(&word.to_le_bytes())?;
        }
        writer.flush()
    }

    fn digest(&self) -> u32 {
        let mut h: u32 = 2166136261;
        for (&i, &j) in self.exits().iter().zip(self.tags()) {
            h = (h ^ i).wrapping_mul(16777619);
            h = (h ^ j).wrapping_mul(16777619);
        }
        h
    }

    fn report(&self, tick: usize) {
        let exits = self.exits();
        let mut seen = vec![false; exits.len()];
        let (mut count, mut longest) = (0_usize, 0_usize);
        for i in 0..exits.len() {
            if seen[i] {
                continue;
            }
            let (mut j, mut len) = (i, 0);
            while !seen[j] {
                seen[j] = true;
                len += 1;
                j = exits[j] as usize;
            }
            assert_eq!(j, i);
            count += 1;
            longest = longest.max(len);
        }
        drop(seen);
        let n = self.side();
        let mut boxes = vec![0_i64; n.pow(3)];
        for (&tag, &v) in self.tags().iter().zip(self.cells()) {
            if tag != 0 {
                boxes[v as usize] += 1;
            }
        }
        assert_eq!(boxes.iter().sum::<i64>(), 6 * boxes.len() as i64);
        let hash = self.digest();
        let mut w = 1;
        let mut tmp = vec![0_i64; boxes.len()];
        loop {
            let mean = 6 * (w as i64).pow(3);
            let err = squared_error(&boxes, mean);
            let peak = boxes.iter().max().unwrap();
            println!(
                "{tick},{hash:08x},{},{count},{longest},{w},{peak},{err}",
                exits.len()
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
    eprintln!("usage: post SIDE SEED KNOCKS INTERVAL mixed|equal|chain|weave|frozen|frozen-weave|frozen-equal straight|crossed [rewind] [state PATH]");
    process::exit(2);
}

fn main() -> io::Result<()> {
    let args: Vec<_> = env::args().collect();
    let tail = args.get(7..).unwrap_or_else(|| usage());
    let rewind = tail.first().is_some_and(|arg| arg == "rewind");
    let state = match &tail[usize::from(rewind)..] {
        [] => None,
        [flag, path] if flag == "state" => Some(path),
        _ => usage(),
    };
    let num = |i: usize| args[i].parse::<usize>().unwrap_or_else(|_| usage());
    let seed = args[2].parse::<u32>().unwrap_or_else(|_| usage());
    let (steps, interval) = (num(3), num(4));
    if interval == 0 || !matches!(args[6].as_str(), "straight" | "crossed") {
        usage();
    }
    let mut post =
        Post::new(num(1), seed, &args[5], args[6] == "crossed").unwrap_or_else(|| usage());
    let original = rewind.then(|| (post.exits().to_vec(), post.tags().to_vec()));
    println!("tick,digest,slots,cycles,longest,width,peak,ssd");
    post.report(0);
    for t in 1..=steps {
        post.step(false);
        if t % interval == 0 || t == steps {
            post.report(t);
        }
    }
    if let Some(path) = state {
        post.write_state(BufWriter::new(
            File::options().write(true).create_new(true).open(path)?,
        ))?;
    }
    if let Some((exits, tags)) = original {
        for _ in 0..steps {
            post.step(true);
        }
        assert!(post.exits() == exits && post.tags() == tags);
        eprintln!("rewind matched all routes and letters");
    }
    Ok(())
}

#[test]
fn squares_can_sum_past_i64() {
    let boxes = [0, 1_000_000_000].repeat(40);
    assert_eq!(
        squared_error(&boxes, 500_000_000),
        20_000_000_000_000_000_000
    );
}
