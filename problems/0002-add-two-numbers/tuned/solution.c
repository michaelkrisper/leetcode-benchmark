// @algo Digits as bytes: one 64-bit addition adds 8 digits, adding 246 per byte makes the carry ripple by itself; one memory block instead of a node per digit
// @in l1 Digits = toDigits($)
// @in l2 Digits = toDigits($)
// @out Digits = toList($)
enum { WORDS = 13 };  // room for 104 digits

typedef struct {
    uint64_t* words;  // 8 digits each, one per byte, lowest first, then zeros
    int size;
} Digits;

static Digits toDigits(struct ListNode* head) {
    Digits d = {calloc(WORDS, 8), 0};
    for (; head; head = head->next) ((uint8_t*)d.words)[d.size++] = head->val;
    return d;
}

static struct ListNode* toList(Digits d) {
    int vals[8 * WORDS];
    for (int i = 0; i < d.size; i++) vals[i] = ((uint8_t*)d.words)[i];
    return lc_list((Ints){vals, d.size});
}

Digits addTwoNumbers(Digits l1, Digits l2) {
    Digits sum = {malloc(WORDS * 8), l1.size > l2.size ? l1.size : l2.size};
    const uint64_t each = 0x0101010101010101;
    uint64_t carry = 0;
    for (int i = 0; i < WORDS; i++) {
        uint64_t s = l1.words[i] + l2.words[i] + carry + 246 * each;  // a byte overflows if its sum is at least 10
        carry = s < 246 * each;
        sum.words[i] = s - (s >> 7 & each) * 246;  // the others are 246 too large
    }
    sum.size += sum.words[sum.size / 8] >> sum.size % 8 * 8 & 1;
    return sum;
}
