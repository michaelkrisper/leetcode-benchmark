var MinStack = function () {
    this.vals = [];
    this.mins = []; // mins[i] = minimum of vals[0..i]
};

/**
 * @param {number} val
 * @return {void}
 */
MinStack.prototype.push = function (val) {
    const mins = this.mins;
    this.vals.push(val);
    mins.push(mins.length ? Math.min(val, mins[mins.length - 1]) : val);
};

/**
 * @return {void}
 */
MinStack.prototype.pop = function () {
    this.vals.pop();
    this.mins.pop();
};

/**
 * @return {number}
 */
MinStack.prototype.top = function () {
    return this.vals[this.vals.length - 1];
};

/**
 * @return {number}
 */
MinStack.prototype.getMin = function () {
    return this.mins[this.mins.length - 1];
};
