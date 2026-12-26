// @algo Length computed in advance, groups are repeated by doubling directly in the result: every character is written only once
class Solution {
    struct Group {
        size_t start, times;
    };

    // Calls letter(c) and close(group) in order of the input.
    static void parse(string_view s, auto position, auto letter, auto close) {
        array<Group, 16> open;
        size_t depth = 0, count = 0;
        for (char c : s) {
            if (c >= 'a') {
                letter(c);
            } else if (c <= '9') {
                count = 10 * count + (c - '0');
            } else if (c == '[') {
                open[depth++] = {position(), count};
                count = 0;
            } else {
                close(open[--depth]);
            }
        }
    }

public:
    string decodeString(string_view s) {
        size_t len = 0;
        parse(s, [&] { return len; }, [&](char) { ++len; },
              [&](Group g) { len = g.start + (len - g.start) * g.times; });

        string out;
        out.resize_and_overwrite(len, [&](char* p, size_t) {  // no zeroing first
            size_t end = 0;
            parse(s, [&] { return end; }, [&](char c) { p[end++] = c; },
                  [&](Group g) {
                      size_t have = end - g.start, all = have * g.times;
                      for (size_t n; have < all; have += n) {
                          n = min(have, all - have);
                          memcpy(p + g.start + have, p + g.start, n);
                      }
                      end = g.start + all;
                  });
            return end;
        });
        return out;
    }
};
