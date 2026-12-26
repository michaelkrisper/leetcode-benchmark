"""Selftest entries of gen.py that need more than an echo: node types about identity and design classes.

Each entry: signature, case(rng) -> argument tuple, expected(*args) and one solution per language.
"""

STR_CHARS = "abcXYZ019 _-/\"\\\n\täö€😀"


def _vals(rng, lo, hi):
    return [rng.randint(-3, 3) for _ in range(rng.randint(lo, hi))]  # many equal values on purpose


def _cycle_case(rng):
    vals = _vals(rng, 0, 7)
    return ([vals, rng.randint(-1, len(vals) - 1)], rng.randint(0, 20))


def _cycle_expected(head, n):
    vals, pos = head
    i = 0 if vals else -1
    for _ in range(n):
        if i >= 0:
            i = i + 1 if i + 1 < len(vals) else pos
    return i


def _join_case(rng):
    a = _vals(rng, 1, 5)
    return (a, [_vals(rng, 0, 3), rng.randint(-1, len(a) - 1)])


def _join_expected(a, b):
    return len(a) - 1 if b[1] >= 0 else -2 if b[0] else -1  # -2: node of b that is not part of a


def _random_case(rng):
    n = rng.randint(0, 5)
    return ([[rng.randint(-3, 3), rng.choice([None, rng.randrange(n)])] for _ in range(n)],)


def _tree_case(rng):
    import trees
    vals = rng.sample(range(-50, 50), rng.randint(1, 12))
    return (trees.dump(trees.random_tree(rng, vals)), rng.choice(vals))


def _tree_expected(root, p):
    import trees
    stack = [trees.build(root)]
    while stack:
        node = stack.pop()
        if node:
            if node.val == p:
                return node.left.val if node.left else None
            stack += [node.left, node.right]


def _class_case(rng):
    text = lambda n: "".join(rng.choice(STR_CHARS) for _ in range(n))
    make = {
        "add": lambda: [rng.randint(-1000, 1000), rng.randint(-1000, 1000)],
        "greet": lambda: [text(rng.randint(0, 6)), rng.choice("abc#\"\\ ")],
        "half": lambda: [],
        "big": lambda: [rng.randint(-(2**53), 2**53), rng.choice([0.5, -2.25, 1e-3])],
        "reset": lambda: [rng.random() < 0.5],
        "isZero": lambda: [],
        "first": lambda: [],
    }
    ops = rng.choices(list(make), k=rng.randint(0, 25))
    return (["Echo"] + ops, [[rng.randint(-5, 5), rng.choice("abc#\"\\ ") + "x"]] + [make[op]() for op in ops])


def _class_expected(ops, args):
    value, label = args[0]
    out = [None]
    for op, a in zip(ops[1:], args[1:]):
        res = None
        if op == "add":
            value += a[0] - a[1]
            res = value
        elif op == "reset":
            value = 0 if a[0] else value
        else:
            res = {"greet": lambda: a[0], "half": lambda: value / 2, "big": lambda: a[0],
                   "isZero": lambda: value == 0, "first": lambda: label[0]}[op]()
        out.append(res)
    return out


CUSTOM = [
    {
        "signature": "echo(head: CycleList, n: int) -> ListIndex",
        "case": _cycle_case,
        "expected": _cycle_expected,
        "code": {
            "python": """
class Solution:
    def echo(self, head, n):
        while n > 0 and head:
            head = head.next
            n -= 1
        return head
""",
            "rust": """
impl Solution {
    pub fn echo(mut head: lc::Link, n: i32) -> lc::Link {
        for _ in 0..n {
            head = head.and_then(|node| node.borrow().next.clone());
        }
        head
    }
}
""",
            "c": """
struct ListNode* echo(struct ListNode* head, int n) {
    while (n-- > 0 && head) head = head->next;
    return head;
}
""",
            "cpp": """
class Solution {
public:
    ListNode* echo(ListNode* head, int n) {
        while (n-- > 0 && head) head = head->next;
        return head;
    }
};
""",
            "csharp": """
public class Solution {
    public ListNode Echo(ListNode head, int n) {
        while (n-- > 0 && head != null) head = head.next;
        return head;
    }
}
""",
            "java": """
class Solution {
    public ListNode echo(ListNode head, int n) {
        while (n-- > 0 && head != null) head = head.next;
        return head;
    }
}
""",
            "go": """
func echo(head *ListNode, n int) *ListNode {
	for ; n > 0 && head != nil; n-- {
		head = head.Next
	}
	return head
}
""",
            "js": """
var echo = function(head, n) {
    while (n-- > 0 && head) head = head.next;
    return head;
};
""",
            "ts": """
function echo(head: ListNode | null, n: number): ListNode | null {
    while (n-- > 0 && head) head = head.next;
    return head;
}
""",
        },
    },
    {
        "signature": "last(a: SharedList, b: JoinList) -> ListIndex",
        "case": _join_case,
        "expected": _join_expected,
        "code": {
            "python": """
class Solution:
    def last(self, a, b):
        while b and b.next:
            b = b.next
        return b
""",
            "rust": """
impl Solution {
    pub fn last(a: lc::Link, b: lc::Link) -> lc::Link {
        let mut b = b?;
        loop {
            let next = b.borrow().next.clone();
            match next {
                Some(node) => b = node,
                None => return Some(b),
            }
        }
    }
}
""",
            "c": """
struct ListNode* last(struct ListNode* a, struct ListNode* b) {
    while (b && b->next) b = b->next;
    return b;
}
""",
            "cpp": """
class Solution {
public:
    ListNode* last(ListNode* a, ListNode* b) {
        while (b && b->next) b = b->next;
        return b;
    }
};
""",
            "csharp": """
public class Solution {
    public ListNode Last(ListNode a, ListNode b) {
        while (b?.next != null) b = b.next;
        return b;
    }
}
""",
            "java": """
class Solution {
    public ListNode last(ListNode a, ListNode b) {
        while (b != null && b.next != null) b = b.next;
        return b;
    }
}
""",
            "go": """
func last(a *ListNode, b *ListNode) *ListNode {
	for b != nil && b.Next != nil {
		b = b.Next
	}
	return b
}
""",
            "js": """
var last = function(a, b) {
    while (b && b.next) b = b.next;
    return b;
};
""",
            "ts": """
function last(a: ListNode | null, b: ListNode | null): ListNode | null {
    while (b && b.next) b = b.next;
    return b;
}
""",
        },
    },
    {
        # returning the original must be detected; real copies are covered by problem 138
        "signature": "same(head: RandomList) -> RandomList",
        "case": _random_case,
        "expected": lambda head: "not a deep copy" if head else [],
        "code": {
            "python": "class Solution:\n    def same(self, head: 'Optional[Node]') -> 'Optional[Node]':\n        return head\n",
            "rust": "impl Solution {\n    pub fn same(head: lc::Link) -> lc::Link { head }\n}\n",
            "c": "struct Node* same(struct Node* head) { return head; }\n",
            "cpp": "class Solution {\npublic:\n    Node* same(Node* head) { return head; }\n};\n",
            "csharp": "public class Solution {\n    public Node Same(Node head) { return head; }\n}\n",
            "java": "class Solution {\n    public Node same(Node head) { return head; }\n}\n",
            "go": "func same(head *Node) *Node { return head }\n",
            "js": "var same = function(head) { return head; };\n",
            "ts": "function same(head: _Node | null): _Node | null { return head; }\n",
        },
    },
    {
        "signature": "left(root: TreeNode, p: TreeRef) -> TreeVal",
        "case": _tree_case,
        "expected": _tree_expected,
        "code": {
            "python": "class Solution:\n    def left(self, root, p):\n        return p.left\n",
            "rust": """
use std::cell::RefCell;
use std::rc::Rc;

impl Solution {
    pub fn left(root: Option<Rc<RefCell<TreeNode>>>, p: Option<Rc<RefCell<TreeNode>>>) -> Option<Rc<RefCell<TreeNode>>> {
        p?.borrow().left.clone()
    }
}
""",
            "c": "struct TreeNode* left(struct TreeNode* root, struct TreeNode* p) { return p->left; }\n",
            "cpp": "class Solution {\npublic:\n    TreeNode* left(TreeNode* root, TreeNode* p) { return p->left; }\n};\n",
            "csharp": "public class Solution {\n    public TreeNode Left(TreeNode root, TreeNode p) { return p.left; }\n}\n",
            "java": "class Solution {\n    public TreeNode left(TreeNode root, TreeNode p) { return p.left; }\n}\n",
            "go": "func left(root *TreeNode, p *TreeNode) *TreeNode { return p.Left }\n",
            "js": "var left = function(root, p) { return p.left; };\n",
            "ts": "function left(root: TreeNode | null, p: TreeNode | null): TreeNode | null { return p!.left; }\n",
        },
    },
    {
        "signature": "class Echo(start: int, label: string) { add(x: int, y: int) -> int; "
                     "greet(name: string, c: char) -> string; half() -> double; big(x: long, y: double) -> long; "
                     "reset(on: bool) -> void; isZero() -> bool; first() -> char }",
        "case": _class_case,
        "expected": _class_expected,
        "code": {
            "python": """
class Echo:
    def __init__(self, start, label):
        self.value, self.label = start, label

    def add(self, x, y):
        self.value += x - y
        return self.value

    def greet(self, name, c):
        return name

    def half(self):
        return self.value / 2

    def big(self, x, y):
        return x

    def reset(self, on):
        if on:
            self.value = 0

    def isZero(self):
        return self.value == 0

    def first(self):
        return self.label[0]
""",
            "rust": """
struct Echo {
    value: i32,
    label: String,
}

impl Echo {
    fn new(start: i32, label: String) -> Self {
        Echo { value: start, label }
    }
    fn add(&mut self, x: i32, y: i32) -> i32 {
        self.value += x - y;
        self.value
    }
    fn greet(&self, name: String, c: char) -> String {
        name
    }
    fn half(&self) -> f64 {
        self.value as f64 / 2.0
    }
    fn big(&self, x: i64, y: f64) -> i64 {
        x
    }
    fn reset(&mut self, on: bool) {
        if on {
            self.value = 0;
        }
    }
    fn is_zero(&self) -> bool {
        self.value == 0
    }
    fn first(&self) -> char {
        self.label.chars().next().unwrap()
    }
}
""",
            "c": """
typedef struct {
    int value;
    char* label;
} Echo;

Echo* echoCreate(int start, char* label) {
    Echo* obj = malloc(sizeof(Echo));
    obj->value = start;
    obj->label = strdup(label);
    return obj;
}

int echoAdd(Echo* obj, int x, int y) { return obj->value += x - y; }
char* echoGreet(Echo* obj, char* name, char c) { return strdup(name); }
double echoHalf(Echo* obj) { return obj->value / 2.0; }
long long echoBig(Echo* obj, long long x, double y) { return x; }
void echoReset(Echo* obj, bool on) { if (on) obj->value = 0; }
bool echoIsZero(Echo* obj) { return obj->value == 0; }
char echoFirst(Echo* obj) { return obj->label[0]; }

void echoFree(Echo* obj) {
    free(obj->label);
    free(obj);
}
""",
            "cpp": """
class Echo {
    int value;
    string label;

public:
    Echo(int start, string label) : value(start), label(label) {}
    int add(int x, int y) { return value += x - y; }
    string greet(string name, char c) { return name; }
    double half() { return value / 2.0; }
    long long big(long long x, double y) { return x; }
    void reset(bool on) { if (on) value = 0; }
    bool isZero() { return value == 0; }
    char first() { return label[0]; }
};
""",
            "csharp": """
public class Echo {
    int value;
    readonly string label;
    public Echo(int start, string label) { value = start; this.label = label; }
    public int Add(int x, int y) { return value += x - y; }
    public string Greet(string name, char c) { return name; }
    public double Half() { return value / 2.0; }
    public long Big(long x, double y) { return x; }
    public void Reset(bool on) { if (on) value = 0; }
    public bool IsZero() { return value == 0; }
    public char First() { return label[0]; }
}
""",
            "java": """
class Echo {
    private int value;
    private final String label;
    public Echo(int start, String label) { value = start; this.label = label; }
    public int add(int x, int y) { return value += x - y; }
    public String greet(String name, char c) { return name; }
    public double half() { return value / 2.0; }
    public long big(long x, double y) { return x; }
    public void reset(boolean on) { if (on) value = 0; }
    public boolean isZero() { return value == 0; }
    public char first() { return label.charAt(0); }
}
""",
            "go": """
type Echo struct {
	value int
	label string
}

func Constructor(start int, label string) Echo { return Echo{start, label} }

func (this *Echo) Add(x int, y int) int {
	this.value += x - y
	return this.value
}

func (this *Echo) Greet(name string, c byte) string { return name }
func (this *Echo) Half() float64                    { return float64(this.value) / 2 }
func (this *Echo) Big(x int64, y float64) int64     { return x }

func (this *Echo) Reset(on bool) {
	if on {
		this.value = 0
	}
}

func (this *Echo) IsZero() bool { return this.value == 0 }
func (this *Echo) First() byte  { return this.label[0] }
""",
            "js": """
var Echo = function(start, label) {
    this.value = start;
    this.label = label;
};
Echo.prototype.add = function(x, y) { return this.value += x - y; };
Echo.prototype.greet = function(name, c) { return name; };
Echo.prototype.half = function() { return this.value / 2; };
Echo.prototype.big = function(x, y) { return x; };
Echo.prototype.reset = function(on) { if (on) this.value = 0; };
Echo.prototype.isZero = function() { return this.value === 0; };
Echo.prototype.first = function() { return this.label[0]; };
""",
            "ts": """
class Echo {
    constructor(private value: number, private label: string) {}
    add(x: number, y: number): number { return this.value += x - y; }
    greet(name: string, c: string): string { return name; }
    half(): number { return this.value / 2; }
    big(x: number, y: number): number { return x; }
    reset(on: boolean): void { if (on) this.value = 0; }
    isZero(): boolean { return this.value === 0; }
    first(): string { return this.label[0]; }
}
""",
        },
    },
]
