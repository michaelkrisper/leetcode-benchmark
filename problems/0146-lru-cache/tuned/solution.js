// @algo Entries addressed directly by the key (at most 10001) instead of a hash map; the order is a ring of indices in the same array
const HEAD = 10001; // after the largest key

class LRUCache {
    constructor(capacity) {
        this.unused = capacity;
        this.value = new Int32Array(HEAD + 1).fill(-1); // -1: not in the cache
        // ring through HEAD: its next is the most, its prev the least recently used key
        this.prev = new Int16Array(HEAD + 1).fill(HEAD);
        this.next = new Int16Array(HEAD + 1).fill(HEAD);
    }

    get(key) {
        const v = this.value[key];
        if (v >= 0) {
            this.unlink(key);
            this.pushFront(key);
        }
        return v;
    }

    put(key, value) {
        if (this.value[key] >= 0) {
            this.unlink(key);
        } else if (this.unused > 0) {
            this.unused--;
        } else {
            const last = this.prev[HEAD];
            this.value[last] = -1;
            this.unlink(last);
        }
        this.value[key] = value;
        this.pushFront(key);
    }

    unlink(key) {
        const { prev, next } = this;
        next[prev[key]] = next[key];
        prev[next[key]] = prev[key];
    }

    pushFront(key) {
        const { prev, next } = this, first = next[HEAD];
        prev[key] = HEAD;
        next[key] = first;
        prev[first] = key;
        next[HEAD] = key;
    }
}
