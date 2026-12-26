/**
 * @param {number} n
 * @return {string[]}
 */
var generateParenthesis = function (n) {
    const res = [];
    const extend = (prefix, opened, closed) => {
        if (closed === n) {
            res.push(prefix);
            return;
        }
        if (opened < n) extend(prefix + "(", opened + 1, closed);
        if (closed < opened) extend(prefix + ")", opened, closed + 1);
    };
    extend("", 0, 0);
    return res;
};
