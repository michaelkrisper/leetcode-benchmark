// @algo The list as one array: compares both ends without waiting for the next pointer (cache misses), no early exit, so SIMD applies
// @in head Ints = lc_ints($)
bool isPalindrome(Ints list) {
    int differences = 0;
    for (int i = 0; i < list.size / 2; i++) differences |= list.at[i] ^ list.at[list.size - 1 - i];
    return !differences;
}
