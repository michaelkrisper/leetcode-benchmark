/**
 * @param {string} s
 * @return {string}
 */
var decodeString = function (s) {
    let out = "";
    const openGroups = []; // [start in out, repeat count]
    let count = 0;
    for (const c of s) {
        if (c >= "0" && c <= "9") {
            count = 10 * count + Number(c);
        } else if (c === "[") {
            openGroups.push([out.length, count]);
            count = 0;
        } else if (c === "]") {
            const [start, times] = openGroups.pop();
            out = out.slice(0, start) + out.slice(start).repeat(times);
        } else {
            out += c;
        }
    }
    return out;
};
