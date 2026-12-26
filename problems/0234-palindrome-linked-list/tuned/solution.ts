// @algo The list as one typed array: compares both ends without waiting for the next pointer (cache misses)
// @in head Int32Array = Int32Array.from(__lc.fromList($))
function isPalindrome(list: Int32Array): boolean {
    for (let i = 0, j = list.length - 1; i < j; i++, j--) {
        if (list[i] !== list[j]) return false;
    }
    return true;
}
