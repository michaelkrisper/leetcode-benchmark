// @algo Digits as bytes: one 64-bit addition adds 8 digits, adding 246 per byte makes the carry ripple by itself; one memory block instead of a node per digit
// @in l1 = toDigits($)
// @in l2 = toDigits($)
// @out = toList($)
struct Digits {
    vector<uint64_t> words = vector<uint64_t>(13);  // 8 digits each, one per byte, lowest first, then zeros
    int size = 0;
};

Digits toDigits(ListNode* head) {
    Digits d;
    for (; head; head = head->next, ++d.size) d.words[d.size / 8] |= (uint64_t)head->val << d.size % 8 * 8;
    return d;
}

ListNode* toList(const Digits& d) {
    vector<int> vals;
    for (int i = 0; i < d.size; ++i) vals.push_back(d.words[i / 8] >> i % 8 * 8 & 255);
    return lc::list(vals);
}

class Solution {
public:
    Digits addTwoNumbers(const Digits& l1, const Digits& l2) {
        constexpr uint64_t each = 0x0101010101010101;
        Digits sum{.size = max(l1.size, l2.size)};
        uint64_t carry = 0;
        for (size_t i = 0; i < sum.words.size(); ++i) {
            uint64_t s = l1.words[i] + l2.words[i] + carry + 246 * each;  // a byte overflows if its sum is at least 10
            carry = s < 246 * each;
            sum.words[i] = s - (s >> 7 & each) * 246;  // the others are 246 too large
        }
        sum.size += sum.words[sum.size / 8] >> sum.size % 8 * 8 & 1;
        return sum;
    }
};
