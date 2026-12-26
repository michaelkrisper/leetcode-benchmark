const KEYS = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"];

/**
 * @param {string} digits
 * @return {string[]}
 */
var letterCombinations = function (digits) {
    const res = [];
    if (digits.length === 0) return res;
    const extend = (pos, prefix) => {
        if (pos === digits.length) {
            res.push(prefix);
            return;
        }
        for (const c of KEYS[Number(digits[pos])]) extend(pos + 1, prefix + c);
    };
    extend(0, "");
    return res;
};
