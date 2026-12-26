/**
 * @param {string} s
 * @return {number}
 */
var longestValidParentheses = function (s) {
    let best = 0;
    const stack = [-1]; // indices of unmatched '(' on top of the last unmatched ')'
    for (let i = 0; i < s.length; i++) {
        if (s[i] === "(") {
            stack.push(i);
            continue;
        }
        stack.pop();
        if (stack.length === 0) {
            stack.push(i);
        } else {
            best = Math.max(best, i - stack[stack.length - 1]);
        }
    }
    return best;
};
