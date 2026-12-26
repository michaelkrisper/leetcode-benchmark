function generateParenthesis(n: number): string[] {
    const res: string[] = [];
    const extend = (prefix: string, opened: number, closed: number): void => {
        if (closed === n) {
            res.push(prefix);
            return;
        }
        if (opened < n) extend(prefix + "(", opened + 1, closed);
        if (closed < opened) extend(prefix + ")", opened, closed + 1);
    };
    extend("", 0, 0);
    return res;
}
