/**
 * @param {string} s
 * @return {boolean}
 */
var isValid = function (s) {
    const stack = [];
    for (const c of s) {
        switch (c) {
            case "(": stack.push(")"); break;
            case "[": stack.push("]"); break;
            case "{": stack.push("}"); break;
            default: if (stack.pop() !== c) return false;
        }
    }
    return stack.length === 0;
};
