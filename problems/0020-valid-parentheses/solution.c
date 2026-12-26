bool isValid(char* s) {
    char* stack = malloc(strlen(s) + 1);
    int top = 0;
    bool ok = true;
    for (; ok && *s; s++) {
        switch (*s) {
            case '(': stack[top++] = ')'; break;
            case '[': stack[top++] = ']'; break;
            case '{': stack[top++] = '}'; break;
            default: ok = top > 0 && stack[--top] == *s;
        }
    }
    free(stack);
    return ok && top == 0;
}
