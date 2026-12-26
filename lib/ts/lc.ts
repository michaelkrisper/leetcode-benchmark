// Harness protocol: see lib/python/lc.py. TS port of lib/js/lc.js (no @types/node needed).
declare const require: (m: string) => any;
declare const process: { hrtime: { bigint(): bigint } };

const fs = require("fs");
const { StringDecoder } = require("string_decoder");
const NodeBuffer = require("buffer").Buffer;

const MAX_NODES = 1e7;

export class ListNode {
    val: number;
    next: ListNode | null;
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val;
        this.next = next === undefined ? null : next;
    }
}

export class TreeNode {
    val: number;
    left: TreeNode | null;
    right: TreeNode | null;
    constructor(val?: number, left?: TreeNode | null, right?: TreeNode | null) {
        this.val = val === undefined ? 0 : val;
        this.left = left === undefined ? null : left;
        this.right = right === undefined ? null : right;
    }
}

export class _Node {
    val: number;
    next: _Node | null;
    random: _Node | null;
    constructor(val?: number, next?: _Node | null, random?: _Node | null) {
        this.val = val === undefined ? 0 : val;
        this.next = next === undefined ? null : next;
        this.random = random === undefined ? null : random;
    }
}

export const each = (f: (x: any) => any) => (v: any): any[] => v.map((x: any) => f(x));

export function toList(v: any): ListNode | null {
    let head: ListNode | null = null;
    for (let i = v.length - 1; i >= 0; i--) head = new ListNode(v[i], head);
    return head;
}

export function fromList(node: any): number[] {
    const out: number[] = [];
    for (; node; node = node.next) {
        if (out.length >= MAX_NODES) throw new Error("list too long (cycle?)");
        out.push(node.val);
    }
    return out;
}

export function toTree(v: any): TreeNode | null {
    if (v.length === 0 || v[0] === null) return null;
    const root = new TreeNode(v[0]);
    const queue: TreeNode[] = [root];
    for (let i = 1, qi = 0; i < v.length; qi++) {
        const node = queue[qi];
        if (v[i] !== null) queue.push((node.left = new TreeNode(v[i])));
        i++;
        if (i < v.length && v[i] !== null) queue.push((node.right = new TreeNode(v[i])));
        i++;
    }
    return root;
}

export function fromTree(root: any): (number | null)[] {
    const out: (number | null)[] = [];
    const queue: (TreeNode | null)[] = [root];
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

function nodeAt(head: any, k: number): any {
    if (k < 0) return null;
    while (k-- > 0) head = head.next;
    return head;
}

function linkTail(head: any, target: any): any {
    if (!head) return target;
    let tail = head;
    while (tail.next) tail = tail.next;
    tail.next = target;
    return head;
}

export function toCycle(v: any): ListNode | null {
    const head = toList(v[0]);
    return linkTail(head, nodeAt(head, v[1]));
}

export function toJoin(v: any, other: ListNode | null): ListNode | null {
    return linkTail(toList(v[0]), nodeAt(other, v[1]));
}

// distinct nodes along next -> index, stops at a cycle
function walk(head: any): Map<any, number> {
    const nodes = new Map();
    for (; head && !nodes.has(head); head = head.next) nodes.set(head, nodes.size);
    return nodes;
}

// index of node in the list, -1 for null, -2 for a node that is not part of it
export function listIndex(node: any, head: any): number {
    return node ? walk(head).get(node) ?? -2 : -1;
}

export function toRandom(v: any): _Node | null {
    const nodes = v.map((x: any) => new _Node(x[0]));
    nodes.forEach((node: any, i: number) => {
        node.next = nodes[i + 1] ?? null;
        node.random = v[i][1] === null ? null : nodes[v[i][1]];
    });
    return nodes[0] ?? null;
}

function fromRandom(nodes: Map<any, number>): any[] {
    return [...nodes.keys()].map((x) => [x.val, x.random ? nodes.get(x.random) ?? -1 : null]);
}

// encoded copy, or a message if it shares nodes with the original or the original was changed
export function fromCopy(copy: any, orig: any): any {
    const old = walk(orig), nodes = walk(copy);
    for (const x of nodes.keys()) if (old.has(x) || old.has(x.random)) return "not a deep copy";
    const out = fromRandom(nodes);
    return JSON.stringify(out) === JSON.stringify(fromRandom(old)) ? out : "copy and original differ after the call";
}

/** Tree as an array for tuned solutions: nodes in preorder, children by index, 1 = root, 0 = no node. Returns val, left and right. */
export function flat(root: any): Int32Array[] {
    const out: number[][] = [[0], [0], [0]], stack: any[] = [[root, 0, 0]];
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

export function tree(t: any): TreeNode | null {
    const nodes: (TreeNode | null)[] = Array.from(t[0], (v: any, i) => (i ? new TreeNode(v) : null));
    for (let i = 1; i < nodes.length; i++) {
        nodes[i]!.left = nodes[t[1][i]];
        nodes[i]!.right = nodes[t[2][i]];
    }
    return nodes[1] || null;
}

function searchTree(root: any, found: (x: any) => boolean): any {
    const stack = [root];
    while (stack.length) {
        const node = stack.pop();
        if (!node) continue;
        if (found(node)) return node;
        stack.push(node.right, node.left);
    }
    return null;
}

export const findNode = (v: any, root: TreeNode | null): TreeNode | null => searchTree(root, (x) => x.val === v);

export function treeVal(node: any, root: any): any {
    if (!node) return null;
    return searchTree(root, (x) => x === node) ? node.val : "not a node of the input tree";
}

// ---- design problems ----

// [operation names, argument lists] -> [{op: code, a: arguments}, ...]
export function loadCalls(l: string[], table: Record<string, number>): { op: number; a: any[] }[] {
    const args = JSON.parse(l[1]);
    return JSON.parse(l[0]).map((name: string, i: number) => ({ op: table[name], a: args[i] }));
}

function makeReader(fd: number): () => string {
    const buf = NodeBuffer.allocUnsafe(1 << 16);
    const dec = new StringDecoder("utf8");
    let rest = "";
    let eof = false;
    return function readLine(): string {
        let idx = rest.indexOf("\n");
        while (idx < 0 && !eof) {
            const n: number = fs.readSync(fd, buf, 0, buf.length, null);
            const chunk: string = n === 0 ? dec.end() : dec.write(buf.subarray(0, n));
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

function timerOverhead(): number {
    // long enough for the JIT, first half ignored: cold calls cost almost twice as much
    const samples: number[] = [];
    for (let i = 0; i < 20001; i++) {
        const t0 = process.hrtime.bigint();
        samples.push(Number(process.hrtime.bigint() - t0));
    }
    return samples.slice(10000).sort((a, b) => a - b)[5000];
}

export function run<A, R>(
    nargs: number,
    parse: (lines: string[]) => A,
    solve: (args: A) => R,
    fmt: (res: R) => string = (r) => JSON.stringify(r),
): void {
    fs.writeSync(2, "timer_ns " + timerOverhead() + "\n");
    const readLine = makeReader(0);
    const reps = parseInt(readLine(), 10);
    const n = parseInt(readLine(), 10);
    const times: number[] = new Array(reps).fill(0);
    const out: string[] = [];
    for (let c = 0; c < n; c++) {
        const lines: string[] = [];
        for (let i = 0; i < nargs; i++) lines.push(readLine());
        let res: R | undefined;
        for (let r = 0; r < reps; r++) {
            res = undefined;
            const args = parse(lines);
            const t0 = process.hrtime.bigint();
            res = solve(args);
            times[r] += Number(process.hrtime.bigint() - t0);
        }
        out.push(fmt(res as R));
    }
    if (out.length) fs.writeSync(1, out.join("\n") + "\n");
    fs.writeSync(2, "solve_ns " + times.join(" ") + "\n");
}
