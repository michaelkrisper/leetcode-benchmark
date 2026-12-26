// Harness protocol: see lib/python/lc.py. Copied next to solution.go at build time.
package main

import (
	"bufio"
	"encoding/json"
	"fmt"
	"os"
	"reflect"
	"slices"
	"strconv"
	"strings"
	"time"
)

type ListNode struct {
	Val  int
	Next *ListNode
}

type TreeNode struct {
	Val   int
	Left  *TreeNode
	Right *TreeNode
}

const lcMaxNodes = 10_000_000

// The input is read straight into its Go types. Any detour (encoding/json, []any) leaves garbage behind,
// and with Go's small heap the collector would clean that up while the solution is being timed.
type lcReader struct {
	s string
	i int
}

func lcParse(s string) *lcReader { return &lcReader{s: s} }

// next non-blank byte
func (p *lcReader) peek() byte {
	for p.s[p.i] == ' ' || p.s[p.i] == '\t' {
		p.i++
	}
	return p.s[p.i]
}

// open enters an array; false if it is empty (and then already left again).
func (p *lcReader) open() bool {
	if p.peek() != '[' {
		panic(fmt.Sprintf("array expected at %d in %q", p.i, p.s))
	}
	p.i++
	if p.peek() != ']' {
		return true
	}
	p.i++
	return false
}

// more is called after an element; true if another one follows.
func (p *lcReader) more() bool {
	c := p.peek()
	p.i++
	return c == ','
}

// skip moves to the next scalar, whatever the nesting.
func (p *lcReader) skip() {
	for c := p.peek(); c == '[' || c == ']' || c == ','; c = p.peek() {
		p.i++
	}
}

func (p *lcReader) null() bool {
	if p.peek() != 'n' {
		return false
	}
	p.i += 4
	return true
}

func (p *lcReader) token() string {
	p.peek()
	start := p.i
	for ; p.i < len(p.s); p.i++ {
		if c := p.s[p.i]; c == ',' || c == ']' || c == ' ' || c == '\t' {
			break
		}
	}
	return p.s[start:p.i]
}

func lcInt64(p *lcReader) int64 {
	n, err := strconv.ParseInt(p.token(), 10, 64)
	if err != nil {
		panic(err)
	}
	return n
}

func lcInt(p *lcReader) int { return int(lcInt64(p)) }

func lcFloat(p *lcReader) float64 {
	f, err := strconv.ParseFloat(p.token(), 64)
	if err != nil {
		panic(err)
	}
	return f
}

func lcBool(p *lcReader) bool { return p.token() == "true" }

func lcString(p *lcReader) string {
	if p.peek() != '"' {
		panic(fmt.Sprintf("string expected at %d in %q", p.i, p.s))
	}
	start, escaped := p.i, false
	for p.i++; p.s[p.i] != '"'; p.i++ {
		if p.s[p.i] == '\\' {
			escaped = true
			p.i++
		}
	}
	p.i++
	if !escaped {
		return strings.Clone(p.s[start+1 : p.i-1])
	}
	var v string
	if err := json.Unmarshal([]byte(p.s[start:p.i]), &v); err != nil {
		panic(err)
	}
	return v
}

func lcByte(p *lcReader) byte { return lcString(p)[0] }

func lcSlice[T any](f func(*lcReader) T) func(*lcReader) []T {
	return func(p *lcReader) []T {
		if !p.open() {
			return []T{}
		}
		// count the elements first: growing would leave garbage
		n, depth, quoted := 1, 0, false
		for i := p.i; depth >= 0; i++ {
			switch c := p.s[i]; {
			case quoted && c == '\\':
				i++
			case c == '"':
				quoted = !quoted
			case quoted:
			case c == '[':
				depth++
			case c == ']':
				depth--
			case c == ',' && depth == 0:
				n++
			}
		}
		out := make([]T, n)
		for i := range out {
			out[i] = f(p)
			p.more()
		}
		return out
	}
}

func lcList(p *lcReader) *ListNode {
	var head ListNode
	tail := &head
	for more := p.open(); more; more = p.more() {
		tail.Next = &ListNode{Val: lcInt(p)}
		tail = tail.Next
	}
	return head.Next
}

func lcTree(p *lcReader) *TreeNode {
	more := p.open()
	child := func() *TreeNode {
		if !more {
			return nil
		}
		var node *TreeNode
		if !p.null() {
			node = &TreeNode{Val: lcInt(p)}
		}
		more = p.more()
		return node
	}
	root := child()
	queue := append(lcQueue[:0], root)
	for i := 0; more; i++ {
		node := queue[i]
		node.Left = child()
		node.Right = child()
		if node.Left != nil {
			queue = append(queue, node.Left)
		}
		if node.Right != nil {
			queue = append(queue, node.Right)
		}
	}
	clear(queue)
	lcQueue = queue
	return root
}

var lcQueue []*TreeNode // reused by lcTree

// ---- node types about identity ----

func lcNodeAt(p *ListNode, k int) *ListNode {
	if k < 0 {
		return nil
	}
	for ; k > 0; k-- {
		p = p.Next
	}
	return p
}

func lcLinkTail(head, target *ListNode) *ListNode {
	if head == nil {
		return target
	}
	tail := head
	for tail.Next != nil {
		tail = tail.Next
	}
	tail.Next = target
	return head
}

func lcCycle(p *lcReader) *ListNode {
	p.open()
	head := lcList(p)
	p.more()
	return lcLinkTail(head, lcNodeAt(head, lcInt(p)))
}

func lcJoin(p *lcReader, other *ListNode) *ListNode {
	p.open()
	head := lcList(p)
	p.more()
	return lcLinkTail(head, lcNodeAt(other, lcInt(p)))
}

// lcListIndex: index of node in the list, -1 for nil, -2 for a node that is not part of it.
func lcListIndex(node, head *ListNode) string {
	if node == nil {
		return "-1"
	}
	seen := map[*ListNode]bool{}
	for i := 0; head != nil && !seen[head]; i++ {
		if head == node {
			return strconv.Itoa(i)
		}
		seen[head] = true
		head = head.Next
	}
	return "-2"
}

// Tree as an array for tuned solutions: nodes in preorder, children by index, 1 = root, 0 = no node.
type lcNode struct {
	val         int32
	left, right uint16
}

func lcFlat(root *TreeNode) []lcNode {
	type entry struct {
		node   *TreeNode
		parent int
		right  bool
	}
	out, stack := make([]lcNode, 1), []entry{{root, 0, false}}
	for len(stack) > 0 {
		e := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if e.node == nil {
			continue
		}
		n := len(out)
		out = append(out, lcNode{val: int32(e.node.Val)})
		if e.right {
			out[e.parent].right = uint16(n)
		} else if e.parent > 0 {
			out[e.parent].left = uint16(n)
		}
		stack = append(stack, entry{e.node.Right, n, true}, entry{e.node.Left, n, false})
	}
	return out
}

func lcMakeTree(t []lcNode) *TreeNode {
	nodes := make([]*TreeNode, len(t))
	for i := len(t) - 1; i > 0; i-- {
		nodes[i] = &TreeNode{Val: int(t[i].val)}
	}
	for i, x := range t[1:] {
		nodes[i+1].Left, nodes[i+1].Right = nodes[x.left], nodes[x.right]
	}
	if len(t) < 2 {
		return nil
	}
	return nodes[1]
}

// List as an array for tuned solutions.
func lcValues(head *ListNode) []int32 {
	out := []int32{}
	for ; head != nil; head = head.Next {
		out = append(out, int32(head.Val))
	}
	return out
}

func lcMakeList(vals []int32) *ListNode {
	var head *ListNode
	for i := len(vals) - 1; i >= 0; i-- {
		head = &ListNode{int(vals[i]), head}
	}
	return head
}

func lcSearchTree(root *TreeNode, found func(*TreeNode) bool) *TreeNode {
	stack := []*TreeNode{root}
	for len(stack) > 0 {
		node := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if node == nil {
			continue
		}
		if found(node) {
			return node
		}
		stack = append(stack, node.Right, node.Left)
	}
	return nil
}

func lcFindNode(p *lcReader, root *TreeNode) *TreeNode {
	val := lcInt(p)
	return lcSearchTree(root, func(x *TreeNode) bool { return x.Val == val })
}

func lcTreeVal(node, root *TreeNode) string {
	if node == nil {
		return "null"
	}
	if lcSearchTree(root, func(x *TreeNode) bool { return x == node }) == nil {
		return "\"not a node of the input tree\""
	}
	return strconv.Itoa(node.Val)
}

func lcArray(items []string) string { return "[" + strings.Join(items, ",") + "]" }

// lcOut converts results to JSON-friendly values (nodes -> arrays, bytes -> 1-char strings).
func lcOut(v any) any {
	switch x := v.(type) {
	case nil:
		return []any{}
	case *ListNode:
		out := []int{}
		for ; x != nil; x = x.Next {
			if len(out) >= lcMaxNodes {
				panic("list too long (cycle?)")
			}
			out = append(out, x.Val)
		}
		return out
	case *TreeNode:
		out := []any{}
		queue := []*TreeNode{x}
		for qi := 0; qi < len(queue); qi++ {
			n := queue[qi]
			if n == nil {
				out = append(out, nil)
				continue
			}
			if len(out) >= lcMaxNodes {
				panic("tree too large (cycle?)")
			}
			out = append(out, n.Val)
			queue = append(queue, n.Left, n.Right)
		}
		for len(out) > 0 && out[len(out)-1] == nil {
			out = out[:len(out)-1]
		}
		return out
	case byte:
		return string([]byte{x})
	case []byte:
		out := make([]string, len(x))
		for i, c := range x {
			out[i] = string([]byte{c})
		}
		return out
	}
	rv := reflect.ValueOf(v)
	if rv.Kind() == reflect.Slice || rv.Kind() == reflect.Array {
		out := make([]any, rv.Len())
		for i := range out {
			out[i] = lcOut(rv.Index(i).Interface())
		}
		return out
	}
	return v
}

// lcInt32s converts to 32-bit numbers (tuned solutions).
func lcInt32s(nums []int) []int32 {
	out := make([]int32, len(nums))
	for i, x := range nums {
		out[i] = int32(x)
	}
	return out
}

func lcJSON(v any) string {
	var b strings.Builder
	enc := json.NewEncoder(&b)
	enc.SetEscapeHTML(false)
	if err := enc.Encode(lcOut(v)); err != nil {
		panic(err)
	}
	return strings.TrimRight(b.String(), "\n")
}

func lcTimerOverhead() int64 {
	samples := make([]int64, 2001)
	for i := range samples {
		t0 := time.Now()
		samples[i] = time.Since(t0).Nanoseconds()
	}
	slices.Sort(samples)
	return samples[1000]
}

func lcRun[A, R any](nargs int, parse func([]string) A, solve func(A) R, format func(R) string) {
	fmt.Fprintln(os.Stderr, "timer_ns", lcTimerOverhead())
	in := bufio.NewReaderSize(os.Stdin, 1<<16)
	readLine := func() string {
		s, err := in.ReadString('\n')
		if err != nil && s == "" {
			panic(err)
		}
		return strings.TrimRight(s, "\r\n")
	}
	reps := lcInt(lcParse(readLine()))
	n := lcInt(lcParse(readLine()))
	times := make([]int64, reps)
	out := bufio.NewWriter(os.Stdout)
	lines := make([]string, nargs)
	for c := 0; c < n; c++ {
		for i := range lines {
			lines[i] = readLine()
		}
		var res R
		for r := 0; r < reps; r++ {
			a := parse(lines)
			t0 := time.Now()
			res = solve(a)
			times[r] += time.Since(t0).Nanoseconds()
		}
		out.WriteString(format(res))
		out.WriteByte('\n')
	}
	out.Flush()
	ts := make([]string, reps)
	for i, t := range times {
		ts[i] = strconv.FormatInt(t, 10)
	}
	fmt.Fprintln(os.Stderr, "solve_ns", strings.Join(ts, " "))
}
