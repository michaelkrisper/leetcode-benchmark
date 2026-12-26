class Trie {
    Trie* children[26] = {};
    bool isWord = false;

    Trie* find(const string& prefix) {
        Trie* node = this;
        for (char c : prefix) {
            node = node->children[c - 'a'];
            if (!node) return nullptr;
        }
        return node;
    }

public:
    Trie() {}

    ~Trie() {
        for (Trie* child : children) delete child;
    }

    void insert(string word) {
        Trie* node = this;
        for (char c : word) {
            Trie*& child = node->children[c - 'a'];
            if (!child) child = new Trie();
            node = child;
        }
        node->isWord = true;
    }

    bool search(string word) {
        Trie* node = find(word);
        return node && node->isWord;
    }

    bool startsWith(string prefix) {
        return find(prefix) != nullptr;
    }
};
