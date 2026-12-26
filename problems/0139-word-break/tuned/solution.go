// @algo For each position first the short, then the long words that end there, stopping at the first hit. Reachable positions are bits, the words are in a hash table by start, end and length

import "math/bits"

type word struct {
	ends uint64 // first and last four letters
	next int32  // next word with the same hash, 0 = none, otherwise index + 1
}

func endsOf(w string) uint64 {
	n := len(w)
	if n < 4 {
		return uint64(w[0]) | uint64(w[n/2])<<8 | uint64(w[n-1])<<16
	}
	return uint64(load4(w))<<32 | uint64(load4(w[n-4:]))
}

func load4(w string) uint32 {
	_ = w[3]
	return uint32(w[0]) | uint32(w[1])<<8 | uint32(w[2])<<16 | uint32(w[3])<<24
}

func slotOf(ends uint64, n int) uint64 { return (ends + uint64(n)) * 0x9E3779B97F4A7C15 >> 53 }

func wordBreak(s string, wordDict []string) bool {
	var heads [2048]int32
	var words [1000]word
	lens, behind := uint32(0), uint32(1) // bit k: a word has length k; s can be split up to k letters before the current end
	for i, w := range wordDict {
		ends := endsOf(w)
		head := &heads[slotOf(ends, len(w))]
		words[i] = word{ends, *head}
		*head = int32(i + 1)
		lens |= 1 << len(w)
	}
	for end := 1; end <= len(s); end++ {
		behind <<= 1
		for open := lens & behind; open != 0; open &= open - 1 {
			n := bits.TrailingZeros32(open)
			part := s[end-n : end]
			ends := endsOf(part)
			w := heads[slotOf(ends, n)]
			for w > 0 && !(words[w-1].ends == ends && wordDict[w-1] == part) {
				w = words[w-1].next
			}
			if w > 0 {
				behind |= 1
				break
			}
		}
	}
	return behind&1 != 0
}
