int largestRectangleArea(int* heights, int heightsSize) {
    int best = 0;
    int* stack = malloc((heightsSize + 1) * sizeof(int));  // indices of bars with increasing height
    int top = 0;
    for (int i = 0; i <= heightsSize; i++) {
        int h = i < heightsSize ? heights[i] : 0;
        while (top > 0 && heights[stack[top - 1]] >= h) {
            int height = heights[stack[--top]];
            int left = top > 0 ? stack[top - 1] + 1 : 0;
            if (height * (i - left) > best) best = height * (i - left);
        }
        stack[top++] = i;
    }
    free(stack);
    return best;
}
