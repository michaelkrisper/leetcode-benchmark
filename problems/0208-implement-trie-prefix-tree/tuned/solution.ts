// @algo All edges of the tree in one flat hash table of two Int32Arrays instead of an object and an array per node: far less memory and fewer cache misses
class Trie {
    private keys = new Int32Array(1024); // parent node * 32 + letter, 0 = free
    private children = new Int32Array(1024); // node * 2 + (a word ends here)
    private bits = 10; // 2^bits slots
    private nodes = 1;

    insert(word: string): void {
        let child = 0, slot = 0;
        for (let i = 0; i < word.length; i++) {
            if (this.nodes * 2 > this.keys.length) this.grow();
            const key = (child >> 1) * 32 + word.charCodeAt(i) - 96;
            slot = slotOf(this.keys, this.bits, key);
            if (this.keys[slot] === 0) {
                this.keys[slot] = key;
                this.children[slot] = this.nodes++ * 2;
            }
            child = this.children[slot];
        }
        this.children[slot] |= 1;
    }

    search(word: string): boolean {
        return (this.find(word) & 1) === 1;
    }

    startsWith(prefix: string): boolean {
        return this.find(prefix) !== 0;
    }

    /** The node and whether a word ends there, 0 = not found. */
    private find(prefix: string): number {
        const { keys, children, bits } = this;
        let child = 0;
        for (let i = 0; i < prefix.length; i++) {
            child = children[slotOf(keys, bits, (child >> 1) * 32 + prefix.charCodeAt(i) - 96)];
            if (child === 0) break;
        }
        return child;
    }

    private grow(): void {
        const { keys, children } = this;
        this.bits += 2;
        this.keys = new Int32Array(1 << this.bits);
        this.children = new Int32Array(1 << this.bits);
        for (let i = 0; i < keys.length; i++) {
            if (keys[i] === 0) continue;
            const slot = slotOf(this.keys, this.bits, keys[i]);
            this.keys[slot] = keys[i];
            this.children[slot] = children[i];
        }
    }
}

function slotOf(keys: Int32Array, bits: number, key: number): number {
    let i = Math.imul(key, 0x9E3779B1) >>> 32 - bits;
    while (keys[i] !== 0 && keys[i] !== key) i = i + 1 & keys.length - 1;
    return i;
}
