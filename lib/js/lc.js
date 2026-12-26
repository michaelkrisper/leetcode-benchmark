// Harness protocol: see lib/python/lc.py.
"use strict";
const fs = require("fs");
const { StringDecoder } = require("string_decoder");

const MAX_NODES = 1e7;

function ListNode(val, next) {
    this.val = val === undefined ? 0 : val;
    this.next = next === undefined ? null : next;
}

function TreeNode(val, left, right) {
    this.val = val === undefined ? 0 : val;
    this.left = left === undefined ? null : left;
    this.right = right === undefined ? null : right;
}

function _Node(val, next, random) {
    this.val = val === undefined ? 0 : val;
    this.next = next === undefined ? null : next;
    this.random = random === undefined ? null : random;
}

const each = (f) => (v) => v.map((x) => f(x));

function toList(v) {
    let head = null;
    for (let i = v.length - 1; i >= 0; i--) head = new ListNode(v[i], head);
    return head;
}

function fromList(node) {
    const out = [];
    for (; node; node = node.next) {
        if (out.length >= MAX_NODES) throw new Error("list too long (cycle?)");
        out.push(node.val);
    }
    return out;
}

function toTree(v) {
    if (v.length === 0 || v[0] === null) return null;
    const root = new TreeNode(v[0]);
    const queue = [root];
    for (let i = 1, qi = 0; i < v.length; qi++) {
        const node = queue[qi];
        if (v[i] !== null) queue.push((node.left = new TreeNode(v[i])));
        i++;
        if (i < v.length && v[i] !== null) queue.push((node.right = new TreeNode(v[i])));
        i++;
    }
    return root;
}

function fromTree(root) {
    const out = [];
    const queue = [root];
    for (let qi = 0; qi < queue.length; qi++) {
        const node = queue[qi];
        if (!node) {
            out.push(null);
            continue;
        }
        if (out.length >= MAX_NODES) throw new Error("tree too large (cycle?)");
        out.push(node.val);
        queue.push(node.left, node.right);
    }
    while (out.length && out[out.length - 1] === null) out.pop();
    return out;
}

// ---- node types about identity ----

function nodeAt(head, k) {
    if (k < 0) return null;
    while (k-- > 0) head = head.next;
    return head;
}

function linkTail(head, target) {
    if (!head) return target;
    let tail = head;
    while (tail.next) tail = tail.next;
    tail.next = target;
    return head;
}

function toCycle(v) {
    const head = toList(v[0]);
    return linkTail(head, nodeAt(head, v[1]));
}

function toJoin(v, other) {
    return linkTail(toList(v[0]), nodeAt(other, v[1]));
}

// distinct nodes along next -> index, stops at a cycle
function walk(head) {
    const nodes = new Map();
    for (; head && !nodes.has(head); head = head.next) nodes.set(head, nodes.size);
    return nodes;
}

// index of node in the list, -1 for null, -2 for a node that is not part of it
function listIndex(node, head) {
    return node ? walk(head).get(node) ?? -2 : -1;
}

function toRandom(v) {
    const nodes = v.map((x) => new _Node(x[0]));
    nodes.forEach((node, i) => {
        node.next = nodes[i + 1] ?? null;
        node.random = v[i][1] === null ? null : nodes[v[i][1]];
    });
    return nodes[0] ?? null;
}

function fromRandom(nodes) {
    return [...nodes.keys()].map((x) => [x.val, x.random ? nodes.get(x.random) ?? -1 : null]);
}

// encoded copy, or a message if it shares nodes with the original or the original was changed
function fromCopy(copy, orig) {
    const old = walk(orig), nodes = walk(copy);
    for (const x of nodes.keys()) if (old.has(x) || old.has(x.random)) return "not a deep copy";
    const out = fromRandom(nodes);
    return JSON.stringify(out) === JSON.stringify(fromRandom(old)) ? out : "copy and original differ after the call";
}

/** Tree as an array for tuned solutions: nodes in preorder, children by index, 1 = root, 0 = no node. Returns val, left and right. */
function flat(root) {
    const out = [[0], [0], [0]], stack = [[root, 0, 0]];
    while (stack.length) {
        const [node, parent, side] = stack.pop();
        if (!node) continue;
        const n = out[0].push(node.val) - 1;
        out[1].push(0);
        out[2].push(0);
        if (parent) out[side][parent] = n;
        stack.push([node.right, n, 2], [node.left, n, 1]);
    }
    return out.map((v) => Int32Array.from(v));
}

function tree(t) {
    const nodes = Array.from(t[0], (v, i) => (i ? new TreeNode(v) : null));
    for (let i = 1; i < nodes.length; i++) {
        nodes[i].left = nodes[t[1][i]];
        nodes[i].right = nodes[t[2][i]];
    }
    return nodes[1] || null;
}

function searchTree(root, found) {
    const stack = [root];
    while (stack.length) {
        const node = stack.pop();
        if (!node) continue;
        if (found(node)) return node;
        stack.push(node.right, node.left);
    }
    return null;
}

const findNode = (v, root) => searchTree(root, (x) => x.val === v);

function treeVal(node, root) {
    if (!node) return null;
    return searchTree(root, (x) => x === node) ? node.val : "not a node of the input tree";
}

// ---- design problems ----

// [operation names, argument lists] -> [{op: code, a: arguments}, ...]
function loadCalls(l, table) {
    const args = JSON.parse(l[1]);
    return JSON.parse(l[0]).map((name, i) => ({ op: table[name], a: args[i] }));
}

function makeReader(fd) {
    const buf = Buffer.allocUnsafe(1 << 16);
    const dec = new StringDecoder("utf8");
    let rest = "";
    let eof = false;
    return function readLine() {
        let idx = rest.indexOf("\n");
        while (idx < 0 && !eof) {
            const n = fs.readSync(fd, buf, 0, buf.length, null);
            const chunk = n === 0 ? dec.end() : dec.write(buf.subarray(0, n));
            if (n === 0) eof = true;
            const k = chunk.indexOf("\n");
            if (k >= 0) idx = rest.length + k;
            rest += chunk;
        }
        if (idx < 0) idx = rest.length;
        const line = rest.slice(0, idx).replace(/\r$/, "");
        rest = rest.slice(idx + 1);
        return line;
    };
}

function timerOverhead() {
    // long enough for the JIT, first half ignored: cold calls cost almost twice as much
    const samples = [];
    for (let i = 0; i < 20001; i++) {
        const t0 = process.hrtime.bigint();
        samples.push(Number(process.hrtime.bigint() - t0));
    }
    return samples.slice(10000).sort((a, b) => a - b)[5000];
}

function run(nargs, parse, solve, fmt = JSON.stringify) {
    fs.writeSync(2, "timer_ns " + timerOverhead() + "\n");
    const readLine = makeReader(0);
    const reps = parseInt(readLine(), 10);
    const n = parseInt(readLine(), 10);
    const times = new Array(reps).fill(0);
    const out = [];
    for (let c = 0; c < n; c++) {
        const lines = [];
        for (let i = 0; i < nargs; i++) lines.push(readLine());
        let res;
        for (let r = 0; r < reps; r++) {
            res = undefined;
            const args = parse(lines);
            const t0 = process.hrtime.bigint();
            res = solve(args);
            times[r] += Number(process.hrtime.bigint() - t0);
        }
        out.push(fmt(res));
    }
    if (out.length) fs.writeSync(1, out.join("\n") + "\n");
    fs.writeSync(2, "solve_ns " + times.join(" ") + "\n");
}

module.exports = {
    run, ListNode, TreeNode, _Node, each, toList, fromList, toTree, fromTree, toCycle, toJoin, listIndex, toRandom,
    fromCopy, flat, tree, findNode, treeVal, loadCalls,
};
