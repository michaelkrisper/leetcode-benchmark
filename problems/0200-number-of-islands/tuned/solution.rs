// @algo Rows as bit sets: every strip of land gets a number, every contact with the row above is a bit and joins two numbers (union-find). Islands = strips minus joins
// @in grid &[Vec<u8>] = $.iter().map(|row| row.iter().map(|&c| c as u8).collect()).collect::<Vec<_>>()
const WORDS: usize = 5; // 300 columns

#[derive(Clone, Copy, Default)]
struct Word {
    land: u64,  // cells with land
    first: u64, // leftmost cell of each strip
    id: u16,    // number of the first strip that starts here
}

struct Strips(Vec<u16>);

impl Strips {
    fn find(&mut self, mut x: u16) -> u16 {
        while self.0[x as usize] != x {
            let up = self.0[self.0[x as usize] as usize];
            self.0[x as usize] = up;
            x = up;
        }
        x
    }

    /// Joins the strips of two words that contain this cell; false if they were connected.
    fn join(&mut self, a: Word, b: Word, up_to_cell: u64) -> bool {
        let mut strip = |w: Word| self.find((w.id + (w.first & up_to_cell).count_ones() as u16).wrapping_sub(1));
        let (x, y) = (strip(a), strip(b));
        self.0[x.max(y) as usize] = x.min(y);
        x != y
    }
}

fn starts(bits: u64, carry: &mut u64) -> u64 {
    bits & !(bits << 1 | std::mem::replace(carry, bits >> 63))
}

impl Solution {
    pub fn num_islands(grid: &[Vec<u8>]) -> i32 {
        let mut strips = Strips(Vec::with_capacity(45_000));
        let mut above = [Word::default(); WORDS];
        let mut joined = 0;
        for row in grid {
            let (mut carry, mut carry_touch) = (0, 0);
            for (cells, above) in row.chunks(64).zip(&mut above) {
                let land = Self::pack(cells);
                let first = starts(land, &mut carry);
                let id = strips.0.len() as u16;
                let word = Word { land, first, id };
                strips.0.extend(id..id + first.count_ones() as u16);
                let mut touch = starts(land & above.land, &mut carry_touch);
                while touch != 0 {
                    joined += strips.join(word, *above, touch ^ (touch - 1)) as i32;
                    touch &= touch - 1;
                }
                *above = word;
            }
        }
        strips.0.len() as i32 - joined
    }

    /// The lowest bits of up to 64 cells.
    fn pack(cells: &[u8]) -> u64 {
        let (eights, rest) = cells.as_chunks::<8>();
        let mut land = 0;
        for (i, &eight) in eights.iter().enumerate() {
            let low = u64::from_le_bytes(eight) & 0x0101_0101_0101_0101;
            land |= (low.wrapping_mul(0x0102_0408_1020_4080) >> 56) << (8 * i);
        }
        for (i, &c) in rest.iter().enumerate() {
            land |= (c as u64 & 1) << (8 * eights.len() + i);
        }
        land
    }
}
