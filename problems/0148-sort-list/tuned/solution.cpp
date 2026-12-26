// @algo Copies the values to an array, sorts it with a radix sort and writes them back to the nodes instead of relinking pointers
class Solution {
public:
    ListNode* sortList(ListNode* head) {
        static constexpr unsigned LIMIT = 100000, DIGIT = 512;
        static vector<unsigned> vals, sorted;  // kept between calls
        vals.clear();
        array<int, DIGIT> low{}, high{};
        for (ListNode* node = head; node; node = node->next) {
            unsigned x = node->val + LIMIT;  // below 2^18
            vals.push_back(x);
            ++low[x % DIGIT];
            ++high[x / DIGIT];
        }
        exclusive_scan(low.begin(), low.end(), low.begin(), 0);
        exclusive_scan(high.begin(), high.end(), high.begin(), 0);
        sorted.resize(vals.size());
        for (unsigned x : vals) sorted[low[x % DIGIT]++] = x;
        for (unsigned x : sorted) vals[high[x / DIGIT]++] = x;
        ListNode* node = head;
        for (unsigned x : vals) {
            node->val = x - LIMIT;
            node = node->next;
        }
        return head;
    }
};
