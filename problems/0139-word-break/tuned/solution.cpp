// @algo For each position first the short, then the long words that end there, stopping at the first hit. Reachable positions are bits, the words are in a hash table by start, end and length
class Solution {
    static constexpr int SLOTS = 2048;
    struct Word {
        uint64_t ends;  // first and last four letters
        int next;       // next word with the same hash
    };

    static uint64_t endsOf(string_view w) {
        size_t len = w.size();
        if (len < 4) return w[0] | w[len / 2] << 8 | w[len - 1] << 16;
        uint32_t first, last;
        memcpy(&first, w.data(), 4);
        memcpy(&last, w.data() + len - 4, 4);
        return (uint64_t)first << 32 | last;
    }

    static int slotOf(uint64_t ends, size_t len) { return (ends + len) * 0x9E3779B97F4A7C15 >> 53; }

public:
    bool wordBreak(string_view s, span<const string> wordDict) {
        array<short, SLOTS> heads;
        array<Word, 1000> words;
        heads.fill(-1);
        unsigned lens = 0, behind = 1;  // bit k: a word has length k; s can be split up to k letters before the current end
        for (size_t w = 0; w < wordDict.size(); ++w) {
            uint64_t ends = endsOf(wordDict[w]);
            short& head = heads[slotOf(ends, wordDict[w].size())];
            words[w] = {ends, exchange(head, w)};
            lens |= 1u << wordDict[w].size();
        }
        for (size_t end = 1; end <= s.size(); ++end) {
            behind <<= 1;
            for (unsigned open = lens & behind; open; open &= open - 1) {
                int len = countr_zero(open);
                string_view part = s.substr(end - len, len);
                uint64_t ends = endsOf(part);
                int w = heads[slotOf(ends, len)];
                while (w >= 0 && !(words[w].ends == ends && wordDict[w] == part)) w = words[w].next;
                if (w >= 0) {
                    behind |= 1;
                    break;
                }
            }
        }
        return behind & 1;
    }
};
