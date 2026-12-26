/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* dailyTemperatures(int* temperatures, int temperaturesSize, int* returnSize) {
    int* res = calloc(temperaturesSize, sizeof(int));
    int* stack = malloc(temperaturesSize * sizeof(int));  // days still waiting for a warmer one
    int top = 0;
    for (int i = 0; i < temperaturesSize; i++) {
        while (top > 0 && temperatures[stack[top - 1]] < temperatures[i]) {
            top--;
            res[stack[top]] = i - stack[top];
        }
        stack[top++] = i;
    }
    free(stack);
    *returnSize = temperaturesSize;
    return res;
}
