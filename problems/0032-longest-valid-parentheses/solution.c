int longestValidParentheses(char* s) {
    int best = 0;
    // indices of unmatched '(' on top of the last unmatched ')'
    int* stack = malloc((strlen(s) + 1) * sizeof(int));
    int top = 0;
    stack[top++] = -1;
    for (int i = 0; s[i]; i++) {
        if (s[i] == '(') {
            stack[top++] = i;
            continue;
        }
        top--;
        if (top == 0) {
            stack[top++] = i;
        } else if (i - stack[top - 1] > best) {
            best = i - stack[top - 1];
        }
    }
    free(stack);
    return best;
}
