type entry struct {
	key, value int
	prev, next *entry
}

type LRUCache struct {
	capacity int
	entries  map[int]*entry
	head     *entry // ring with sentinel: head.next is the most, head.prev the least recently used entry
}

func Constructor(capacity int) LRUCache {
	head := &entry{}
	head.prev, head.next = head, head
	return LRUCache{capacity, map[int]*entry{}, head}
}

func (this *LRUCache) Get(key int) int {
	e, ok := this.entries[key]
	if !ok {
		return -1
	}
	e.unlink()
	this.pushFront(e)
	return e.value
}

func (this *LRUCache) Put(key int, value int) {
	e, ok := this.entries[key]
	if ok {
		e.unlink()
	} else {
		if len(this.entries) < this.capacity {
			e = &entry{}
		} else {
			e = this.head.prev // evict and reuse
			e.unlink()
			delete(this.entries, e.key)
		}
		e.key = key
		this.entries[key] = e
	}
	e.value = value
	this.pushFront(e)
}

func (e *entry) unlink() {
	e.prev.next = e.next
	e.next.prev = e.prev
}

func (this *LRUCache) pushFront(e *entry) {
	e.prev = this.head
	e.next = this.head.next
	e.next.prev = e
	this.head.next = e
}
