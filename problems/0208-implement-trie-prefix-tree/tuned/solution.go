// @algo All edges of the tree in one flat hash table (8 bytes per node) instead of 26 pointers per node: far less memory and fewer cache misses
type edge struct {
	key   uint32 // parent node * 32 + letter, 0 = free
	child uint32 // node * 2 + (a word ends here)
}

type Trie struct {
	edges []edge
	shift uint32 // 32 - number of bits of the size
	nodes uint32
}

func Constructor() Trie {
	return Trie{make([]edge, 1024), 22, 1}
}

func (t *Trie) slotOf(key uint32) *edge {
	i := key * 0x9E3779B1 >> t.shift
	for {
		e := &t.edges[i]
		if e.key == key || e.key == 0 {
			return e
		}
		i = (i + 1) & uint32(len(t.edges)-1)
	}
}

func (t *Trie) grow() {
	old := t.edges
	t.edges = make([]edge, 4*len(old))
	t.shift -= 2
	for _, e := range old {
		if e.key != 0 {
			*t.slotOf(e.key) = e
		}
	}
}

func (t *Trie) Insert(word string) {
	var e *edge
	child := uint32(0)
	for i := range len(word) {
		if int(t.nodes)*2 > len(t.edges) {
			t.grow()
		}
		key := child/2*32 + uint32(word[i]-'a') + 1
		e = t.slotOf(key)
		if e.key == 0 {
			*e = edge{key, t.nodes * 2}
			t.nodes++
		}
		child = e.child
	}
	e.child |= 1
}

func (t *Trie) Search(word string) bool {
	return t.find(word)&1 == 1
}

func (t *Trie) StartsWith(prefix string) bool {
	return t.find(prefix) != 0
}

// The node and whether a word ends there, 0 = not found.
func (t *Trie) find(prefix string) uint32 {
	child := uint32(0)
	for i := range len(prefix) {
		child = t.slotOf(child/2*32 + uint32(prefix[i]-'a') + 1).child
		if child == 0 {
			break
		}
	}
	return child
}
