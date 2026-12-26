// @algo The list as one array: compares both ends without waiting for the next pointer (cache misses)
// @in head int[] = Lc.values($)
class Solution {
    public boolean isPalindrome(int[] list) {
        for (int i = 0, j = list.length - 1; i < j; i++, j--) {
            if (list[i] != list[j]) return false;
        }
        return true;
    }
}
