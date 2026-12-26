class Trie {
    private children: (Trie | null)[] = new Array(26).fill(null);
    private isWord = false;

    constructor() {}

    insert(word: string): void {
        let node: Trie = this;
        for (let i = 0; i < word.length; i++) {
            const c = word.charCodeAt(i) - 97;
            node = node.children[c] ??= new Trie();
        }
        node.isWord = true;
    }

    search(word: string): boolean {
        const node = this.find(word);
        return node !== null && node.isWord;
    }

    startsWith(prefix: string): boolean {
        return this.find(prefix) !== null;
    }

    private find(prefix: string): Trie | null {
        let node: Trie | null = this;
        for (let i = 0; i < prefix.length && node; i++) {
            node = node.children[prefix.charCodeAt(i) - 97];
        }
        return node;
    }
}
