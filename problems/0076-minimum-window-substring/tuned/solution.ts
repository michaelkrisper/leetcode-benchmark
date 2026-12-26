// @algo The window never grows again once a valid one was found: it slides with the best length and only shrinks. The jumps become predictable, the counters work without jumps
const need = new Int32Array(128); // letters of t minus letters in the window

function minWindow(s: string, t: string): string {
    need.fill(0);
    for (let i = 0; i < t.length; i++) need[t.charCodeAt(i)]++;
    let missing = t.length, start = 0, left = 0, best = s.length + 1;
    for (let right = 0; right < s.length; right++) {
        missing -= 1 + (--need[s.charCodeAt(right)] >> 31); // counter not negative now: the letter was missing
        if (right - left + 1 >= best) missing += 1 + (need[s.charCodeAt(left++)]++ >> 31);
        while (missing === 0) {
            start = left;
            best = right - left + 1;
            missing += 1 + (need[s.charCodeAt(left++)]++ >> 31);
        }
    }
    return best > s.length ? "" : s.substring(start, start + best);
}
