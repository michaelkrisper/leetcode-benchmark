// Harness protocol: see lib/python/lc.py.
#![allow(dead_code)]

use std::cell::RefCell;
use std::collections::HashMap;
use std::fmt::Write as _;
use std::hint::black_box;
use std::io::{self, BufRead, Write};
use std::rc::Rc;
use std::time::Instant;

const MAX_NODES: usize = 10_000_000;

#[derive(PartialEq, Eq, Clone, Debug)]
pub struct ListNode {
    pub val: i32,
    pub next: Option<Box<ListNode>>,
}

impl ListNode {
    #[inline]
    pub fn new(val: i32) -> Self {
        ListNode { next: None, val }
    }
}

#[derive(Debug, PartialEq, Eq)]
pub struct TreeNode {
    pub val: i32,
    pub left: Option<Rc<RefCell<TreeNode>>>,
    pub right: Option<Rc<RefCell<TreeNode>>>,
}

impl TreeNode {
    #[inline]
    pub fn new(val: i32) -> Self {
        TreeNode { val, left: None, right: None }
    }
}

// ---- minimal JSON (no objects; LeetCode inputs never need them) ----

pub enum Json {
    Null,
    Bool(bool),
    Int(i64),
    Float(f64),
    Str(String),
    Arr(Vec<Json>),
}

struct Parser<'a> {
    s: &'a [u8],
    i: usize,
}

impl Parser<'_> {
    fn ws(&mut self) {
        while self.i < self.s.len() && self.s[self.i].is_ascii_whitespace() {
            self.i += 1;
        }
    }

    fn value(&mut self) -> Json {
        self.ws();
        match self.s.get(self.i) {
            Some(b'[') => {
                self.i += 1;
                let mut v = Vec::new();
                self.ws();
                if self.s.get(self.i) == Some(&b']') {
                    self.i += 1;
                    return Json::Arr(v);
                }
                loop {
                    v.push(self.value());
                    self.ws();
                    match self.s.get(self.i) {
                        Some(b',') => self.i += 1,
                        Some(b']') => {
                            self.i += 1;
                            return Json::Arr(v);
                        }
                        _ => panic!("bad JSON array at byte {}", self.i),
                    }
                }
            }
            Some(b'"') => Json::Str(self.string()),
            Some(b't') => {
                self.i += 4;
                Json::Bool(true)
            }
            Some(b'f') => {
                self.i += 5;
                Json::Bool(false)
            }
            Some(b'n') => {
                self.i += 4;
                Json::Null
            }
            _ => self.number(),
        }
    }

    fn number(&mut self) -> Json {
        let start = self.i;
        let mut float = false;
        while let Some(&c) = self.s.get(self.i) {
            if !matches!(c, b'-' | b'+' | b'.' | b'e' | b'E' | b'0'..=b'9') {
                break;
            }
            float |= matches!(c, b'.' | b'e' | b'E');
            self.i += 1;
        }
        let t = std::str::from_utf8(&self.s[start..self.i]).unwrap();
        if float {
            Json::Float(t.parse().unwrap_or_else(|_| panic!("bad number {t:?}")))
        } else {
            Json::Int(t.parse().unwrap_or_else(|_| panic!("bad number {t:?}")))
        }
    }

    fn hex4(&mut self) -> u32 {
        let h = std::str::from_utf8(&self.s[self.i..self.i + 4]).unwrap();
        self.i += 4;
        u32::from_str_radix(h, 16).unwrap()
    }

    fn string(&mut self) -> String {
        self.i += 1;
        let mut out: Vec<u8> = Vec::new();
        loop {
            let c = self.s[self.i];
            self.i += 1;
            match c {
                b'"' => return String::from_utf8(out).unwrap(),
                b'\\' => {
                    let e = self.s[self.i];
                    self.i += 1;
                    let ch = match e {
                        b'n' => '\n',
                        b't' => '\t',
                        b'r' => '\r',
                        b'b' => '\u{8}',
                        b'f' => '\u{c}',
                        b'u' => {
                            let mut cp = self.hex4();
                            if (0xD800..0xDC00).contains(&cp) && self.s.get(self.i) == Some(&b'\\') {
                                self.i += 2;
                                let lo = self.hex4();
                                cp = 0x10000 + ((cp - 0xD800) << 10) + (lo - 0xDC00);
                            }
                            char::from_u32(cp).unwrap_or('\u{FFFD}')
                        }
                        other => other as char,
                    };
                    let mut buf = [0u8; 4];
                    out.extend_from_slice(ch.encode_utf8(&mut buf).as_bytes());
                }
                _ => out.push(c),
            }
        }
    }
}

pub fn parse_json(s: &str) -> Json {
    Parser { s: s.as_bytes(), i: 0 }.value()
}

pub trait FromJson: Sized {
    fn from_json(j: &Json) -> Self;
}

impl FromJson for i64 {
    fn from_json(j: &Json) -> Self {
        match j {
            Json::Int(v) => *v,
            _ => panic!("expected integer"),
        }
    }
}

impl FromJson for i32 {
    fn from_json(j: &Json) -> Self {
        i64::from_json(j) as i32
    }
}

impl FromJson for f64 {
    fn from_json(j: &Json) -> Self {
        match j {
            Json::Int(v) => *v as f64,
            Json::Float(v) => *v,
            _ => panic!("expected number"),
        }
    }
}

impl FromJson for bool {
    fn from_json(j: &Json) -> Self {
        match j {
            Json::Bool(v) => *v,
            _ => panic!("expected bool"),
        }
    }
}

impl FromJson for String {
    fn from_json(j: &Json) -> Self {
        match j {
            Json::Str(s) => s.clone(),
            _ => panic!("expected string"),
        }
    }
}

impl FromJson for char {
    fn from_json(j: &Json) -> Self {
        String::from_json(j).chars().next().expect("empty char")
    }
}

impl<T: FromJson> FromJson for Vec<T> {
    fn from_json(j: &Json) -> Self {
        match j {
            Json::Arr(a) => a.iter().map(T::from_json).collect(),
            _ => panic!("expected array"),
        }
    }
}

impl FromJson for Option<Box<ListNode>> {
    fn from_json(j: &Json) -> Self {
        let vals: Vec<i32> = Vec::from_json(j);
        let mut head = None;
        for &val in vals.iter().rev() {
            head = Some(Box::new(ListNode { val, next: head }));
        }
        head
    }
}

/// Tree as an array for tuned solutions: nodes in preorder, children by index, 1 = root, 0 = no node.
#[derive(Clone, Copy, Default)]
pub struct FlatNode {
    pub val: i32,
    pub left: u16,
    pub right: u16,
}

pub fn flat(root: &Option<Rc<RefCell<TreeNode>>>) -> Vec<FlatNode> {
    let mut stack: Vec<_> = root.iter().map(|r| (r.clone(), 0, false)).collect(); // node, parent, is it the right child
    let mut out = vec![FlatNode::default()];
    while let Some((node, parent, right)) = stack.pop() {
        let n = out.len();
        let node = node.borrow();
        out.push(FlatNode { val: node.val, left: 0, right: 0 });
        if parent > 0 {
            let p: &mut FlatNode = &mut out[parent];
            *(if right { &mut p.right } else { &mut p.left }) = n as u16;
        }
        stack.extend(node.right.iter().map(|c| (c.clone(), n, true)));
        stack.extend(node.left.iter().map(|c| (c.clone(), n, false)));
    }
    out
}

pub fn tree(t: &[FlatNode]) -> Option<Rc<RefCell<TreeNode>>> {
    let nodes: Vec<_> = t.iter().map(|x| Rc::new(RefCell::new(TreeNode::new(x.val)))).collect();
    let child = |i: u16| if i > 0 { Some(nodes[i as usize].clone()) } else { None };
    for (node, x) in nodes.iter().zip(t).skip(1) {
        let mut node = node.borrow_mut();
        node.left = child(x.left);
        node.right = child(x.right);
    }
    nodes.get(1).cloned()
}

/// List as an array for tuned solutions.
pub fn values(head: &Option<Box<ListNode>>) -> Vec<i32> {
    std::iter::successors(head.as_deref(), |x| x.next.as_deref()).map(|x| x.val).collect()
}

pub fn list(vals: &[i32]) -> Option<Box<ListNode>> {
    vals.iter().rev().fold(None, |next, &val| Some(Box::new(ListNode { val, next })))
}

impl FromJson for Option<Rc<RefCell<TreeNode>>> {
    fn from_json(j: &Json) -> Self {
        let Json::Arr(a) = j else { panic!("expected array") };
        let val = |x: &Json| match x {
            Json::Null => None,
            other => Some(i32::from_json(other)),
        };
        let v0 = val(a.first()?)?;
        let root = Rc::new(RefCell::new(TreeNode::new(v0)));
        let mut queue = vec![root.clone()];
        let (mut qi, mut i) = (0, 1);
        while i < a.len() {
            let node = queue[qi].clone();
            qi += 1;
            if let Some(v) = val(&a[i]) {
                let c = Rc::new(RefCell::new(TreeNode::new(v)));
                node.borrow_mut().left = Some(c.clone());
                queue.push(c);
            }
            i += 1;
            if i < a.len() {
                if let Some(v) = val(&a[i]) {
                    let c = Rc::new(RefCell::new(TreeNode::new(v)));
                    node.borrow_mut().right = Some(c.clone());
                    queue.push(c);
                }
            }
            i += 1;
        }
        Some(root)
    }
}

pub trait ToJson {
    fn to_json(&self, out: &mut String);
}

macro_rules! display_json {
    ($($t:ty),*) => {$(
        impl ToJson for $t {
            fn to_json(&self, out: &mut String) {
                write!(out, "{}", self).unwrap();
            }
        }
    )*};
}
display_json!(i32, i64, f64, bool);

fn write_str(s: &str, out: &mut String) {
    out.push('"');
    for c in s.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c if (c as u32) < 0x20 => write!(out, "\\u{:04x}", c as u32).unwrap(),
            c => out.push(c),
        }
    }
    out.push('"');
}

impl ToJson for String {
    fn to_json(&self, out: &mut String) {
        write_str(self, out);
    }
}

impl ToJson for char {
    fn to_json(&self, out: &mut String) {
        write_str(&self.to_string(), out);
    }
}

impl<T: ToJson> ToJson for Vec<T> {
    fn to_json(&self, out: &mut String) {
        out.push('[');
        for (i, x) in self.iter().enumerate() {
            if i > 0 {
                out.push(',');
            }
            x.to_json(out);
        }
        out.push(']');
    }
}

impl<A: ToJson, B: ToJson> ToJson for (A, B) {
    fn to_json(&self, out: &mut String) {
        out.push('[');
        self.0.to_json(out);
        out.push(',');
        self.1.to_json(out);
        out.push(']');
    }
}

impl ToJson for Option<Box<ListNode>> {
    fn to_json(&self, out: &mut String) {
        out.push('[');
        let mut cur = self.as_deref();
        let mut n = 0;
        while let Some(node) = cur {
            assert!(n < MAX_NODES, "list too long (cycle?)");
            if n > 0 {
                out.push(',');
            }
            write!(out, "{}", node.val).unwrap();
            cur = node.next.as_deref();
            n += 1;
        }
        out.push(']');
    }
}

impl ToJson for Option<Rc<RefCell<TreeNode>>> {
    fn to_json(&self, out: &mut String) {
        let mut vals: Vec<Option<i32>> = Vec::new();
        let mut queue = vec![self.clone()];
        let mut qi = 0;
        while qi < queue.len() {
            let node = queue[qi].clone();
            qi += 1;
            match node {
                None => vals.push(None),
                Some(n) => {
                    assert!(vals.len() < MAX_NODES, "tree too large (cycle?)");
                    let n = n.borrow();
                    vals.push(Some(n.val));
                    queue.push(n.left.clone());
                    queue.push(n.right.clone());
                }
            }
        }
        while vals.last() == Some(&None) {
            vals.pop();
        }
        out.push('[');
        for (i, v) in vals.iter().enumerate() {
            if i > 0 {
                out.push(',');
            }
            match v {
                Some(v) => write!(out, "{v}").unwrap(),
                None => out.push_str("null"),
            }
        }
        out.push(']');
    }
}

pub fn load<T: FromJson>(s: &str) -> T {
    T::from_json(&parse_json(s))
}

/// k-th argument of a call in a design problem.
pub fn arg<T: FromJson>(args: &Json, k: usize) -> T {
    match args {
        Json::Arr(a) => T::from_json(&a[k]),
        _ => panic!("expected array"),
    }
}

// ---- node types about identity ----
// LeetCode has no Rust version of these list problems (Box cannot be shared), so the node type is ours.

pub struct Node {
    pub val: i32,
    pub next: Option<Rc<RefCell<Node>>>,
    pub random: Option<Rc<RefCell<Node>>>,
}

impl Node {
    #[inline]
    pub fn new(val: i32) -> Self {
        Node { val, next: None, random: None }
    }
}

pub type Link = Option<Rc<RefCell<Node>>>;
type Tree = Option<Rc<RefCell<TreeNode>>>;

fn make_nodes(vals: &[i32]) -> Vec<Rc<RefCell<Node>>> {
    let nodes: Vec<_> = vals.iter().map(|&v| Rc::new(RefCell::new(Node::new(v)))).collect();
    for w in nodes.windows(2) {
        w[0].borrow_mut().next = Some(w[1].clone());
    }
    nodes
}

pub fn load_shared(s: &str) -> Link {
    make_nodes(&load::<Vec<i32>>(s)).first().cloned()
}

fn nodes_and_index(s: &str) -> (Vec<Rc<RefCell<Node>>>, i32) {
    let j = parse_json(s);
    (make_nodes(&arg::<Vec<i32>>(&j, 0)), arg(&j, 1))
}

pub fn load_cycle(s: &str) -> Link {
    let (nodes, pos) = nodes_and_index(s);
    if pos >= 0 {
        nodes.last().unwrap().borrow_mut().next = Some(nodes[pos as usize].clone());
    }
    nodes.first().cloned()
}

pub fn load_join(s: &str, other: &Link) -> Link {
    let (nodes, k) = nodes_and_index(s);
    let mut target = if k >= 0 { other.clone() } else { None };
    for _ in 0..k {
        target = target.and_then(|n| n.borrow().next.clone());
    }
    match nodes.last() {
        None => target,
        Some(tail) => {
            tail.borrow_mut().next = target;
            nodes.first().cloned()
        }
    }
}

pub fn load_random(s: &str) -> Link {
    let Json::Arr(items) = parse_json(s) else { panic!("expected array") };
    let nodes = make_nodes(&items.iter().map(|x| arg(x, 0)).collect::<Vec<i32>>());
    for (node, x) in nodes.iter().zip(&items) {
        let Json::Arr(x) = x else { unreachable!() };
        if let Json::Int(r) = x[1] {
            node.borrow_mut().random = Some(nodes[r as usize].clone());
        }
    }
    nodes.first().cloned()
}

type Index = HashMap<*const RefCell<Node>, usize>;

/// Distinct nodes along next with their index, stops at a cycle.
fn walk(head: &Link) -> (Vec<Rc<RefCell<Node>>>, Index) {
    let (mut nodes, mut index) = (Vec::new(), HashMap::new());
    let mut cur = head.clone();
    while let Some(n) = cur {
        if index.contains_key(&Rc::as_ptr(&n)) {
            break;
        }
        index.insert(Rc::as_ptr(&n), nodes.len());
        cur = n.borrow().next.clone();
        nodes.push(n);
    }
    (nodes, index)
}

/// Index of node in the list, -1 for None, -2 for a node that is not part of it.
pub fn list_index(node: &Link, head: &Link) -> String {
    match node {
        None => "-1".to_string(),
        Some(n) => walk(head).1.get(&Rc::as_ptr(n)).map_or("-2".to_string(), |i| i.to_string()),
    }
}

fn dump_random(nodes: &[Rc<RefCell<Node>>], index: &Index) -> String {
    let items: Vec<String> = nodes
        .iter()
        .map(|n| {
            let n = n.borrow();
            let r = n.random.as_ref().map_or("null".to_string(), |r| match index.get(&Rc::as_ptr(r)) {
                Some(i) => i.to_string(),
                None => "-1".to_string(),
            });
            format!("[{},{r}]", n.val)
        })
        .collect();
    format!("[{}]", items.join(","))
}

/// Encoded copy, or a message if it shares nodes with the original or the original was changed.
pub fn dump_copy(copy: &Link, orig: &Link) -> String {
    let (old, old_index) = walk(orig);
    let (nodes, index) = walk(copy);
    let shared = |n: &Rc<RefCell<Node>>| old_index.contains_key(&Rc::as_ptr(n));
    if nodes.iter().any(|n| shared(n) || n.borrow().random.as_ref().is_some_and(shared)) {
        return "\"not a deep copy\"".to_string();
    }
    let out = dump_random(&nodes, &index);
    if out != dump_random(&old, &old_index) {
        return "\"copy and original differ after the call\"".to_string();
    }
    out
}

fn search_tree(root: &Tree, found: impl Fn(&Rc<RefCell<TreeNode>>) -> bool) -> Tree {
    let mut stack: Vec<_> = root.iter().cloned().collect();
    while let Some(n) = stack.pop() {
        if found(&n) {
            return Some(n);
        }
        stack.extend(n.borrow().right.clone());
        stack.extend(n.borrow().left.clone());
    }
    None
}

pub fn find_node(s: &str, root: &Tree) -> Tree {
    let val: i32 = load(s);
    search_tree(root, |n| n.borrow().val == val)
}

pub fn tree_val(node: &Tree, root: &Tree) -> String {
    match node {
        None => "null".to_string(),
        Some(n) if search_tree(root, |x| Rc::ptr_eq(x, n)).is_some() => n.borrow().val.to_string(),
        _ => "\"not a node of the input tree\"".to_string(),
    }
}

pub trait Unlink {
    fn unlink(&self);
}

impl Unlink for Link {
    fn unlink(&self) {
        let mut cur = self.clone();
        while let Some(n) = cur {
            let mut n = n.borrow_mut();
            n.random = None;
            cur = n.next.take();
        }
    }
}

impl Unlink for Tree {
    fn unlink(&self) {
        let mut stack: Vec<_> = self.iter().cloned().collect();
        while let Some(n) = stack.pop() {
            let mut n = n.borrow_mut();
            stack.extend(n.left.take());
            stack.extend(n.right.take());
        }
    }
}

/// Unlinks all nodes on drop: frees reference cycles and avoids deep recursive drops.
pub struct Keep<T: Unlink>(pub T);

impl<T: Unlink> Drop for Keep<T> {
    fn drop(&mut self) {
        self.0.unlink();
    }
}

pub fn dump<T: ToJson>(v: &T) -> String {
    let mut s = String::new();
    v.to_json(&mut s);
    s
}

fn timer_overhead() -> u128 {
    let mut samples: Vec<u128> = (0..2001)
        .map(|_| {
            let t0 = Instant::now();
            black_box(());
            t0.elapsed().as_nanos()
        })
        .collect();
    samples.sort_unstable();
    samples[1000]
}

pub fn run<A, R>(
    nargs: usize,
    parse: impl Fn(&[String]) -> A,
    solve: impl Fn(A) -> R,
    fmt: impl Fn(&R) -> String,
) {
    eprintln!("timer_ns {}", timer_overhead());
    let mut input = io::stdin().lock();
    let mut read_line = || {
        let mut s = String::new();
        input.read_line(&mut s).unwrap();
        let len = s.trim_end_matches(['\n', '\r']).len();
        s.truncate(len);
        s
    };
    let reps: usize = read_line().trim().parse().unwrap();
    let n: usize = read_line().trim().parse().unwrap();
    let mut times = vec![0u128; reps];
    let mut out = io::BufWriter::new(io::stdout().lock());
    for _ in 0..n {
        let lines: Vec<String> = (0..nargs).map(|_| read_line()).collect();
        let mut res: Option<R> = None;
        for t in times.iter_mut() {
            res.take();
            let args = parse(&lines);
            let start = Instant::now();
            let r = black_box(solve(black_box(args)));
            *t += start.elapsed().as_nanos();
            res = Some(r);
        }
        writeln!(out, "{}", fmt(res.as_ref().unwrap())).unwrap();
    }
    out.flush().unwrap();
    let ts: Vec<String> = times.iter().map(|t| t.to_string()).collect();
    eprintln!("solve_ns {}", ts.join(" "));
}
