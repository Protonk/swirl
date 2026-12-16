//! The reversible post. Only the launch sees the seed and the choice to cross.
//! Readers may examine the slots, but no reading enters a step.
use std::mem;

const PORTS: usize = 24;

// A slow face adds two private waits in each direction. The last address
// must fit, not the count. Checking the ports also bounds cell, tag and
// mixer inputs, all of which are smaller than 24 times the volume.
fn slot_count(side: usize, slow_faces: usize) -> Option<usize> {
    let sites = side.checked_pow(3)?;
    if slow_faces > sites.checked_mul(3)? {
        return None;
    }
    let slots = sites
        .checked_mul(PORTS)?
        .checked_add(slow_faces.checked_mul(4)?)?;
    u32::try_from(slots.checked_sub(1)?).ok()?;
    Some(slots)
}

fn mix(mut x: u32) -> u32 {
    x = (x ^ (x >> 16)).wrapping_mul(0x7feb352d);
    x = (x ^ (x >> 15)).wrapping_mul(0x846ca68b);
    x ^ (x >> 16)
}

pub struct Post {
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
    pub fn new(n: usize, seed: u32, mode: &str, cross: bool) -> Option<Self> {
        if !(3..=96).contains(&n)
            || (mode == "chain" && n % 2 != 0)
            || !matches!(
                mode,
                "mixed" | "equal" | "chain" | "weave" | "frozen" | "frozen-weave" | "frozen-equal"
            )
        {
            return None;
        }
        let ports = slot_count(n, 0)?;
        let vol = ports / PORTS;
        // Count waits before allocation so the mixed post also fits exactly.
        let delays = !mode.contains("equal") && mode != "chain";
        let kind = |face: u32| mix(seed ^ (4 * face));
        let slow_faces = (0..3 * vol as u32)
            .filter(|&face| delays && kind(face) & 1 == 1)
            .count();
        let slots = slot_count(n, slow_faces)?;
        let mut exits = vec![0; slots];
        let mut tags = vec![0; slots];
        let mut cells = Vec::with_capacity(slots);
        cells.extend((0..ports).map(|i| (i / PORTS) as u32));
        for v in 0..vol {
            for plane in 0..3 {
                let face = (3 * v + plane) as u32;
                let choice = kind(face);
                let slow = delays && choice & 1 == 1;
                let axis = (choice >> 1) as usize & 1;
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
                            ring[len] = cells.len();
                            len += 1;
                            cells.push(cell(corner, n) as u32);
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
        assert_eq!(cells.len(), slots);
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
        Some(Self {
            n,
            next: vec![0; slots],
            exits,
            tags,
            cells,
            frozen: mode.contains("frozen"),
        })
    }

    pub fn side(&self) -> usize {
        self.n
    }

    pub fn exits(&self) -> &[u32] {
        &self.exits
    }

    pub fn tags(&self) -> &[u32] {
        &self.tags
    }

    pub fn cells(&self) -> &[u32] {
        &self.cells
    }

    pub fn step(&mut self, reverse: bool) {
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
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn count_ports_and_private_waits_without_allocating() {
        assert_eq!(slot_count(4, 0), Some(1536));
        assert_eq!(slot_count(4, 192), Some(2304));
        assert_eq!(slot_count(4, 193), None);
        assert_eq!(slot_count(96, 3 * 96_usize.pow(3)), Some(31_850_496));
        assert_eq!(slot_count(usize::MAX, 0), None);
        assert_eq!(slot_count(4, usize::MAX), None);
    }

    #[test]
    #[cfg(target_pointer_width = "64")]
    fn last_address_can_use_every_bit() {
        // Side 551 holds 1,003,704,906 letters. Vary only the number of waits.
        let full = 1_usize << 32;
        let slow_faces = 70_036_918;
        assert_eq!(slot_count(551, slow_faces), Some(full));
        assert_eq!(slot_count(551, slow_faces + 1), None);
    }

    #[test]
    fn launch_keeps_the_smaller_working_limit() {
        assert!(Post::new(97, 25, "mixed", false).is_none());
        assert!(Post::new(usize::MAX, 25, "equal", false).is_none());
    }
}
