class Solution {
public:
    Node* copyRandomList(Node* head) {
        // put every copy right behind its original
        for (Node* node = head; node; node = node->next->next) {
            Node* copy = new Node(node->val);
            copy->next = node->next;
            node->next = copy;
        }
        for (Node* node = head; node; node = node->next->next) {
            if (node->random) node->next->random = node->random->next;
        }
        // separate the two lists
        Node* res = head ? head->next : nullptr;
        for (Node* node = head; node; node = node->next) {
            Node* copy = node->next;
            node->next = copy->next;
            if (copy->next) copy->next = copy->next->next;
        }
        return res;
    }
};
