function longestPalindrome(s: string): string {
    const n = s.length;
    const expand = (lo: number, hi: number): number => {
        while (lo >= 0 && hi < n && s[lo] === s[hi]) {
            lo--;
            hi++;
        }
        return hi - lo - 1;
    };
    let start = 0, best = 0;
    for (let i = 0; i < n; i++) {
        const len = Math.max(expand(i, i), expand(i, i + 1));
        if (len > best) {
            start = i - ((len - 1) >> 1);
            best = len;
        }
    }
    return s.substring(start, start + best);
}
