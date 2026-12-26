struct Node* copyRandomList(struct Node* head) {
    // put every copy right behind its original
    for (struct Node* node = head; node; node = node->next->next) {
        struct Node* copy = malloc(sizeof(struct Node));
        copy->val = node->val;
        copy->next = node->next;
        copy->random = NULL;
        node->next = copy;
    }
    for (struct Node* node = head; node; node = node->next->next) {
        if (node->random) node->next->random = node->random->next;
    }
    // separate the two lists
    struct Node* res = head ? head->next : NULL;
    for (struct Node* node = head; node; node = node->next) {
        struct Node* copy = node->next;
        node->next = copy->next;
        if (copy->next) copy->next = copy->next->next;
    }
    return res;
}
