var Trie = function () {
    this.children = new Array(26).fill(null);
    this.isWord = false;
};

/**
 * @param {string} word
 * @return {void}
 */
Trie.prototype.insert = function (word) {
    let node = this;
    for (let i = 0; i < word.length; i++) {
        const c = word.charCodeAt(i) - 97;
        if (!node.children[c]) node.children[c] = new Trie();
        node = node.children[c];
    }
    node.isWord = true;
};

/**
 * @param {string} word
 * @return {boolean}
 */
Trie.prototype.search = function (word) {
    const node = this.find(word);
    return node !== null && node.isWord;
};

/**
 * @param {string} prefix
 * @return {boolean}
 */
Trie.prototype.startsWith = function (prefix) {
    return this.find(prefix) !== null;
};

Trie.prototype.find = function (prefix) {
    let node = this;
    for (let i = 0; i < prefix.length && node; i++) {
        node = node.children[prefix.charCodeAt(i) - 97];
    }
    return node;
};
