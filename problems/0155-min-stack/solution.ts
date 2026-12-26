class MinStack {
    private vals: number[] = [];
    private mins: number[] = []; // mins[i] = minimum of vals[0..i]

    constructor() {}

    push(val: number): void {
        const mins = this.mins;
        this.vals.push(val);
        mins.push(mins.length ? Math.min(val, mins[mins.length - 1]) : val);
    }

    pop(): void {
        this.vals.pop();
        this.mins.pop();
    }

    top(): number {
        return this.vals[this.vals.length - 1];
    }

    getMin(): number {
        return this.mins[this.mins.length - 1];
    }
}
