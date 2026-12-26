// @algo Entries addressed directly by the key (at most 10001) instead of a hash map; the order is a ring of indices in the same array
const head = 10001 // after the largest key

type entry struct {
	value      int32 // -1: not in the cache
	prev, next int16
}

type LRUCache struct {
	at     [head + 1]entry // ring through head: its next is the most, its prev the least recently used key
	unused int
}

func Constructor(capacity int) LRUCache {
	c := LRUCache{unused: capacity}
	for i := range c.at {
		c.at[i] = entry{-1, head, head}
	}
	return c
}

func (c *LRUCache) Get(key int) int {
	e := c.at[key]
	if e.value >= 0 {
		c.unlink(e)
		c.pushFront(key)
	}
	return int(e.value)
}

func (c *LRUCache) Put(key int, value int) {
	if e := c.at[key]; e.value >= 0 {
		c.unlink(e)
	} else if c.unused > 0 {
		c.unused--
	} else {
		last := &c.at[c.at[head].prev]
		last.value = -1
		c.unlink(*last)
	}
	c.at[key].value = int32(value)
	c.pushFront(key)
}

func (c *LRUCache) unlink(e entry) {
	c.at[e.prev].next = e.next
	c.at[e.next].prev = e.prev
}

func (c *LRUCache) pushFront(key int) {
	first := c.at[head].next
	c.at[key].prev = head
	c.at[key].next = first
	c.at[first].prev = int16(key)
	c.at[head].next = int16(key)
}
