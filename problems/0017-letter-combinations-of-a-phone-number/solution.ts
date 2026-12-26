const KEYS = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"];

function letterCombinations(digits: string): string[] {
    const res: string[] = [];
    if (digits.length === 0) return res;
    const extend = (pos: number, prefix: string): void => {
        if (pos === digits.length) {
            res.push(prefix);
            return;
        }
        for (const c of KEYS[Number(digits[pos])]) extend(pos + 1, prefix + c);
    };
    extend(0, "");
    return res;
}
