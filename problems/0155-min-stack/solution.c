typedef struct {
    int* vals;
    int* mins;  // mins[i] = minimum of vals[0..i]
    int size, cap;
} MinStack;

MinStack* minStackCreate() {
    MinStack* obj = malloc(sizeof(MinStack));
    obj->size = 0;
    obj->cap = 16;
    obj->vals = malloc(obj->cap * sizeof(int));
    obj->mins = malloc(obj->cap * sizeof(int));
    return obj;
}

void minStackPush(MinStack* obj, int val) {
    if (obj->size == obj->cap) {
        obj->cap *= 2;
        obj->vals = realloc(obj->vals, obj->cap * sizeof(int));
        obj->mins = realloc(obj->mins, obj->cap * sizeof(int));
    }
    int n = obj->size++;
    obj->vals[n] = val;
    obj->mins[n] = n && obj->mins[n - 1] < val ? obj->mins[n - 1] : val;
}

void minStackPop(MinStack* obj) {
    obj->size--;
}

int minStackTop(MinStack* obj) {
    return obj->vals[obj->size - 1];
}

int minStackGetMin(MinStack* obj) {
    return obj->mins[obj->size - 1];
}

void minStackFree(MinStack* obj) {
    free(obj->vals);
    free(obj->mins);
    free(obj);
}
