typedef struct Trie {
    struct Trie* children[26];
    bool isWord;
} Trie;

Trie* trieCreate() {
    return calloc(1, sizeof(Trie));
}

void trieInsert(Trie* obj, char* word) {
    for (; *word; word++) {
        Trie** child = &obj->children[*word - 'a'];
        if (!*child) *child = trieCreate();
        obj = *child;
    }
    obj->isWord = true;
}

static Trie* find(Trie* obj, const char* prefix) {
    for (; obj && *prefix; prefix++) obj = obj->children[*prefix - 'a'];
    return obj;
}

bool trieSearch(Trie* obj, char* word) {
    Trie* node = find(obj, word);
    return node && node->isWord;
}

bool trieStartsWith(Trie* obj, char* prefix) {
    return find(obj, prefix) != NULL;
}

void trieFree(Trie* obj) {
    if (!obj) return;
    for (int i = 0; i < 26; i++) trieFree(obj->children[i]);
    free(obj);
}
