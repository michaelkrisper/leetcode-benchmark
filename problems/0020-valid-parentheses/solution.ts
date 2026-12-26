function isValid(s: string): boolean {
    const stack: string[] = [];
    for (const c of s) {
        switch (c) {
            case "(": stack.push(")"); break;
            case "[": stack.push("]"); break;
            case "{": stack.push("}"); break;
            default: if (stack.pop() !== c) return false;
        }
    }
    return stack.length === 0;
}
