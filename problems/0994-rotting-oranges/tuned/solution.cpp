// @algo The whole grid as a bit mask (11 bits per row): a minute is four shifts instead of a queue
class Solution {
public:
    int orangesRotting(const vector<vector<int>>& grid) {
        unsigned __int128 fresh = 0, rotten = 0;  // 11 bits per row, the last one stays empty
        for (const auto& row : grid | views::reverse) {
            unsigned f = 0, x = 0;
            for (size_t c = 0; c < row.size(); ++c) {
                f |= (row[c] & 1) << c;
                x |= (row[c] >> 1) << c;
            }
            fresh = fresh << 11 | f;
            rotten = rotten << 11 | x;
        }
        for (int minutes = 0;; ++minutes) {
            rotten = (rotten << 1 | rotten >> 1 | rotten << 11 | rotten >> 11) & fresh;
            if (!rotten) return fresh ? -1 : minutes;
            fresh ^= rotten;
        }
    }
};
