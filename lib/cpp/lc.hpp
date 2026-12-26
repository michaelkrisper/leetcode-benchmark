// Harness protocol: see lib/python/lc.py.
// Node ownership: the harness frees every node it created plus all nodes reachable from the
// result/args after each call. Solutions must allocate nodes with `new` and must not `delete`
// input nodes.
#pragma once
#include <bits/stdc++.h>

struct ListNode {
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};

struct TreeNode {
    int val;
    TreeNode *left;
    TreeNode *right;
    TreeNode() : val(0), left(nullptr), right(nullptr) {}
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
    TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
};

#ifdef LC_RANDOM_LIST
class Node {
public:
    int val;
    Node *next;
    Node *random;
    Node(int _val) {
        val = _val;
        next = NULL;
        random = NULL;
    }
};
#endif

namespace lc {

constexpr size_t MAX_NODES = 10'000'000;

// ---- minimal JSON (no objects; LeetCode inputs never need them) ----
struct Json {
    enum Kind { Null, Bool, Int, Float, Str, Arr } kind = Null;
    long long i = 0;
    double d = 0;
    std::string s;
    std::vector<Json> a;
};

struct Parser {
    const char *p, *e;

    void ws() {
        while (p < e && std::isspace((unsigned char)*p)) ++p;
    }

    static void put_utf8(std::string &o, unsigned cp) {
        if (cp < 0x80) {
            o += (char)cp;
        } else if (cp < 0x800) {
            o += (char)(0xC0 | (cp >> 6));
            o += (char)(0x80 | (cp & 0x3F));
        } else if (cp < 0x10000) {
            o += (char)(0xE0 | (cp >> 12));
            o += (char)(0x80 | ((cp >> 6) & 0x3F));
            o += (char)(0x80 | (cp & 0x3F));
        } else {
            o += (char)(0xF0 | (cp >> 18));
            o += (char)(0x80 | ((cp >> 12) & 0x3F));
            o += (char)(0x80 | ((cp >> 6) & 0x3F));
            o += (char)(0x80 | (cp & 0x3F));
        }
    }

    unsigned hex4() {
        unsigned v = 0;
        std::from_chars(p, p + 4, v, 16);
        p += 4;
        return v;
    }

    std::string str() {
        ++p;
        std::string o;
        while (p < e && *p != '"') {
            char c = *p++;
            if (c != '\\') {
                o += c;
                continue;
            }
            char x = *p++;
            switch (x) {
                case 'n': o += '\n'; break;
                case 't': o += '\t'; break;
                case 'r': o += '\r'; break;
                case 'b': o += '\b'; break;
                case 'f': o += '\f'; break;
                case 'u': {
                    unsigned cp = hex4();
                    if (cp >= 0xD800 && cp < 0xDC00 && p + 1 < e && p[0] == '\\' && p[1] == 'u') {
                        p += 2;
                        unsigned lo = hex4();
                        cp = 0x10000 + ((cp - 0xD800) << 10) + (lo - 0xDC00);
                    }
                    put_utf8(o, cp);
                    break;
                }
                default: o += x;
            }
        }
        ++p;
        return o;
    }

    Json value() {
        ws();
        if (p >= e) throw std::runtime_error("unexpected end of JSON");
        Json j;
        if (*p == '[') {
            j.kind = Json::Arr;
            ++p;
            ws();
            if (p < e && *p == ']') {
                ++p;
                return j;
            }
            for (;;) {
                j.a.push_back(value());
                ws();
                if (p < e && *p == ',') {
                    ++p;
                } else if (p < e && *p == ']') {
                    ++p;
                    return j;
                } else {
                    throw std::runtime_error("bad JSON array");
                }
            }
        }
        if (*p == '"') {
            j.kind = Json::Str;
            j.s = str();
            return j;
        }
        if (*p == 't') { j.kind = Json::Bool; j.i = 1; p += 4; return j; }
        if (*p == 'f') { j.kind = Json::Bool; p += 5; return j; }
        if (*p == 'n') { p += 4; return j; }
        const char *s = p;
        bool flt = false;
        while (p < e && (std::isdigit((unsigned char)*p) || *p == '-' || *p == '+' || *p == '.' || *p == 'e' || *p == 'E')) {
            flt |= (*p == '.' || *p == 'e' || *p == 'E');
            ++p;
        }
        if (flt) {
            j.kind = Json::Float;
            std::from_chars(s, p, j.d);
        } else {
            j.kind = Json::Int;
            std::from_chars(s, p, j.i);
            j.d = (double)j.i;
        }
        return j;
    }
};

inline Json parse(const std::string &s) {
    Parser ps{s.data(), s.data() + s.size()};
    return ps.value();
}

inline void write_str(std::string &o, const std::string &s) {
    o += '"';
    for (unsigned char c : s) {
        switch (c) {
            case '"': o += "\\\""; break;
            case '\\': o += "\\\\"; break;
            case '\n': o += "\\n"; break;
            case '\r': o += "\\r"; break;
            case '\t': o += "\\t"; break;
            default:
                if (c < 0x20) {
                    char buf[8];
                    std::snprintf(buf, sizeof buf, "\\u%04x", c);
                    o += buf;
                } else {
                    o += (char)c;
                }
        }
    }
    o += '"';
}

// ---- node registry: every node created by the loader, freed after each call ----
inline std::vector<ListNode *> &list_pool() {
    static std::vector<ListNode *> v;
    return v;
}
inline std::vector<TreeNode *> &tree_pool() {
    static std::vector<TreeNode *> v;
    return v;
}

// ---- conversions JSON <-> C++ types ----
template <class T>
struct conv;

template <>
struct conv<int> {
    static int load(const Json &j) { return (int)j.i; }
    static void dump(std::string &o, int v) { o += std::to_string(v); }
};

template <>
struct conv<long long> {
    static long long load(const Json &j) { return j.i; }
    static void dump(std::string &o, long long v) { o += std::to_string(v); }
};

template <>
struct conv<double> {
    static double load(const Json &j) { return j.d; }
    static void dump(std::string &o, double v) {
        char buf[64];
        auto [end, ec] = std::to_chars(buf, buf + sizeof buf, v);
        o.append(buf, end);
    }
};

template <>
struct conv<bool> {
    static bool load(const Json &j) { return j.i != 0; }
    static void dump(std::string &o, bool v) { o += v ? "true" : "false"; }
};

template <>
struct conv<std::string> {
    static std::string load(const Json &j) { return j.s; }
    static void dump(std::string &o, const std::string &v) { write_str(o, v); }
};

template <>
struct conv<char> {
    static char load(const Json &j) { return j.s.empty() ? '\0' : j.s[0]; }
    static void dump(std::string &o, char v) { write_str(o, std::string(1, v)); }
};

template <class T>
struct conv<std::vector<T>> {
    static std::vector<T> load(const Json &j) {
        std::vector<T> v;
        v.reserve(j.a.size());
        for (const auto &x : j.a) v.push_back(conv<T>::load(x));
        return v;
    }
    static void dump(std::string &o, const std::vector<T> &v) {
        o += '[';
        bool first = true;
        for (const auto &x : v) {
            if (!first) o += ',';
            first = false;
            conv<T>::dump(o, x);
        }
        o += ']';
    }
};

template <>
struct conv<ListNode *> {
    static ListNode *load(const Json &j) {
        ListNode *head = nullptr;
        for (auto it = j.a.rbegin(); it != j.a.rend(); ++it) {
            head = new ListNode((int)it->i, head);
            list_pool().push_back(head);
        }
        return head;
    }
    static void dump(std::string &o, const ListNode *p) {
        o += '[';
        for (size_t n = 0; p; p = p->next, ++n) {
            if (n >= MAX_NODES) throw std::runtime_error("list too long (cycle?)");
            if (n) o += ',';
            o += std::to_string(p->val);
        }
        o += ']';
    }
};

// Tree as an array for tuned solutions: nodes in preorder, children by index, 1 = root, 0 = no node.
struct FlatNode {
    int val;
    unsigned short left, right;
};

inline std::vector<FlatNode> flat(TreeNode *root) {
    std::vector<std::pair<TreeNode *, int>> stack;  // node, parent (negative: right child)
    std::vector<FlatNode> out(1);
    if (root) stack.push_back({root, 0});
    while (!stack.empty()) {
        auto [node, parent] = stack.back();
        stack.pop_back();
        int n = (int)out.size();
        if (parent > 0) out[parent].left = n;
        if (parent < 0) out[-parent].right = n;
        out.push_back({node->val, 0, 0});
        if (node->right) stack.push_back({node->right, -n});
        if (node->left) stack.push_back({node->left, n});
    }
    return out;
}

inline std::vector<int> values(ListNode *head) {
    std::vector<int> out;
    for (; head; head = head->next) out.push_back(head->val);
    return out;
}


template <>
struct conv<TreeNode *> {
    static TreeNode *make(int v) {
        auto *t = new TreeNode(v);
        tree_pool().push_back(t);
        return t;
    }
    static TreeNode *load(const Json &j) {
        const auto &a = j.a;
        if (a.empty() || a[0].kind == Json::Null) return nullptr;
        TreeNode *root = make((int)a[0].i);
        std::vector<TreeNode *> queue{root};
        for (size_t i = 1, qi = 0; i < a.size(); ++qi) {
            TreeNode *node = queue[qi];
            if (a[i].kind != Json::Null) queue.push_back(node->left = make((int)a[i].i));
            ++i;
            if (i < a.size() && a[i].kind != Json::Null) queue.push_back(node->right = make((int)a[i].i));
            ++i;
        }
        return root;
    }
    static void dump(std::string &o, const TreeNode *root) {
        std::vector<const TreeNode *> queue{root};
        std::vector<std::optional<int>> vals;
        for (size_t qi = 0; qi < queue.size(); ++qi) {
            const TreeNode *n = queue[qi];
            if (!n) {
                vals.emplace_back();
                continue;
            }
            if (vals.size() >= MAX_NODES) throw std::runtime_error("tree too large (cycle?)");
            vals.emplace_back(n->val);
            queue.push_back(n->left);
            queue.push_back(n->right);
        }
        while (!vals.empty() && !vals.back()) vals.pop_back();
        o += '[';
        for (size_t i = 0; i < vals.size(); ++i) {
            if (i) o += ',';
            o += vals[i] ? std::to_string(*vals[i]) : "null";
        }
        o += ']';
    }
};

inline TreeNode *tree(const std::vector<FlatNode> &t) {
    std::vector<TreeNode *> nodes{nullptr};
    for (size_t i = 1; i < t.size(); ++i) nodes.push_back(conv<TreeNode *>::make(t[i].val));
    for (size_t i = 1; i < t.size(); ++i) {
        nodes[i]->left = nodes[t[i].left];
        nodes[i]->right = nodes[t[i].right];
    }
    return nodes.size() > 1 ? nodes[1] : nullptr;
}

inline ListNode *list(const std::vector<int> &vals) {
    ListNode *head = nullptr;
    for (size_t i = vals.size(); i-- > 0;) {
        head = new ListNode(vals[i], head);
        list_pool().push_back(head);
    }
    return head;
}

template <class A, class B>
struct conv<std::pair<A, B>> {
    static void dump(std::string &o, const std::pair<A, B> &v) {
        o += '[';
        conv<std::remove_cvref_t<A>>::dump(o, v.first);
        o += ',';
        conv<std::remove_cvref_t<B>>::dump(o, v.second);
        o += ']';
    }
};

template <class T>
struct conv<std::reference_wrapper<T>> {
    static void dump(std::string &o, const std::reference_wrapper<T> &v) {
        conv<std::remove_cv_t<T>>::dump(o, v.get());
    }
};

#ifdef LC_RANDOM_LIST
inline std::vector<Node *> &random_pool() {
    static std::vector<Node *> v;
    return v;
}

template <>
struct conv<Node *> {
    static Node *load(const Json &j) {
        std::vector<Node *> nodes;
        for (const auto &x : j.a) nodes.push_back(new Node((int)x.a[0].i));
        for (size_t i = 0; i < nodes.size(); ++i) {
            if (i + 1 < nodes.size()) nodes[i]->next = nodes[i + 1];
            if (j.a[i].a[1].kind != Json::Null) nodes[i]->random = nodes[j.a[i].a[1].i];
        }
        random_pool().insert(random_pool().end(), nodes.begin(), nodes.end());
        return nodes.empty() ? nullptr : nodes[0];
    }
};

// distinct nodes along next with their index, stops at a cycle
struct RandomNodes {
    std::vector<const Node *> nodes;
    std::unordered_map<const Node *, int> index;
    explicit RandomNodes(const Node *p) {
        for (; p && index.emplace(p, (int)nodes.size()).second; p = p->next) nodes.push_back(p);
    }
    std::string dump() const {
        std::string o = "[";
        for (const Node *x : nodes) {
            if (o.size() > 1) o += ',';
            o += '[' + std::to_string(x->val) + ',';
            if (!x->random) {
                o += "null]";
            } else {
                auto it = index.find(x->random);
                o += (it == index.end() ? "-1" : std::to_string(it->second)) + ']';
            }
        }
        return o + ']';
    }
};

// encoded copy, or a message if it shares nodes with the original or the original was changed
inline std::string dump_copy(const Node *copy, const Node *orig) {
    RandomNodes old(orig), dup(copy);
    for (const Node *x : dup.nodes) {
        if (old.index.count(x) || old.index.count(x->random)) return "\"not a deep copy\"";
    }
    std::string o = dup.dump();
    return o == old.dump() ? o : "\"copy and original differ after the call\"";
}
#endif

template <class T>
T load(const std::string &s) {
    return conv<T>::load(parse(s));
}

// ---- node types about identity ----
inline ListNode *node_at(ListNode *p, long long k) {
    if (k < 0) return nullptr;
    while (k-- > 0) p = p->next;
    return p;
}

inline ListNode *link_tail(ListNode *head, ListNode *target) {
    if (!head) return target;
    ListNode *tail = head;
    while (tail->next) tail = tail->next;
    tail->next = target;
    return head;
}

inline ListNode *load_cycle(const std::string &s) {
    Json j = parse(s);
    ListNode *head = conv<ListNode *>::load(j.a[0]);
    return link_tail(head, node_at(head, j.a[1].i));
}

inline ListNode *load_join(const std::string &s, ListNode *other) {
    Json j = parse(s);
    return link_tail(conv<ListNode *>::load(j.a[0]), node_at(other, j.a[1].i));
}

// index of node in the list, -1 for null, -2 for a node that is not part of it
inline std::string list_index(const ListNode *node, const ListNode *head) {
    if (!node) return "-1";
    std::unordered_set<const ListNode *> seen;
    for (int i = 0; head && seen.insert(head).second; head = head->next, ++i) {
        if (head == node) return std::to_string(i);
    }
    return "-2";
}

template <class Found>
TreeNode *search_tree(TreeNode *root, Found found) {
    std::vector<TreeNode *> stack{root};
    while (!stack.empty()) {
        TreeNode *p = stack.back();
        stack.pop_back();
        if (!p) continue;
        if (found(p)) return p;
        stack.push_back(p->right);
        stack.push_back(p->left);
    }
    return nullptr;
}

inline TreeNode *find_node(const std::string &s, TreeNode *root) {
    int val = std::stoi(s);
    return search_tree(root, [&](TreeNode *x) { return x->val == val; });
}

inline std::string tree_val(TreeNode *node, TreeNode *root) {
    if (!node) return "null";
    bool found = search_tree(root, [&](TreeNode *x) { return x == node; });
    return found ? std::to_string(node->val) : "\"not a node of the input tree\"";
}

template <class T>
std::string dump(const T &v) {
    std::string o;
    conv<T>::dump(o, v);
    return o;
}

// ---- cleanup of nodes reachable from args/result ----
struct NodeSet {
    std::unordered_set<ListNode *> l;
    std::unordered_set<TreeNode *> t;
#ifdef LC_RANDOM_LIST
    std::unordered_set<Node *> r;
#endif
};

template <class T>
void collect(NodeSet &, const T &) {}

inline void collect(NodeSet &s, ListNode *p) {
    std::unordered_set<ListNode *> seen;
    for (; p && seen.insert(p).second; p = p->next) s.l.insert(p);
}

inline void collect(NodeSet &s, TreeNode *root) {
    std::unordered_set<TreeNode *> seen;
    std::vector<TreeNode *> stack{root};
    while (!stack.empty()) {
        TreeNode *p = stack.back();
        stack.pop_back();
        if (!p || !seen.insert(p).second) continue;
        s.t.insert(p);
        stack.push_back(p->left);
        stack.push_back(p->right);
    }
}

#ifdef LC_RANDOM_LIST
inline void collect(NodeSet &s, Node *p) {
    std::unordered_set<Node *> seen;
    for (; p && seen.insert(p).second; p = p->next) s.r.insert(p);
}
#endif

template <class T>
void collect(NodeSet &s, const std::vector<T> &v) {
    for (const auto &x : v) collect(s, x);
}

template <class T>
void collect(NodeSet &s, const std::reference_wrapper<T> &v) {
    collect(s, v.get());
}

template <class A, class B>
void collect(NodeSet &s, const std::pair<A, B> &v) {
    collect(s, v.first);
    collect(s, v.second);
}

template <class... Ts>
void collect(NodeSet &s, const std::tuple<Ts...> &t) {
    std::apply([&](const auto &...x) { (collect(s, x), ...); }, t);
}

template <class A, class R>
void release(const A &args, const R &res) {
    NodeSet s;
    s.l.insert(list_pool().begin(), list_pool().end());
    s.t.insert(tree_pool().begin(), tree_pool().end());
    list_pool().clear();
    tree_pool().clear();
#ifdef LC_RANDOM_LIST
    s.r.insert(random_pool().begin(), random_pool().end());
    random_pool().clear();
#endif
    collect(s, args);
    collect(s, res);
    for (auto *p : s.l) delete p;
    for (auto *p : s.t) delete p;
#ifdef LC_RANDOM_LIST
    for (auto *p : s.r) delete p;
#endif
}

template <class T>
inline void do_not_optimize(T &v) {
    asm volatile("" : : "g"(&v) : "memory");
}

inline long long timer_overhead() {
    std::vector<long long> samples(2001);
    for (auto &s : samples) {
        auto t0 = std::chrono::steady_clock::now();
        s = std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now() - t0).count();
    }
    std::nth_element(samples.begin(), samples.begin() + 1000, samples.end());
    return samples[1000];
}

// Fresh copy of an array (tuned solutions: puts it into the cache).
template <class T>
T copy(const T &x) {
    return x;
}

template <class Parse, class Solve, class Fmt>
void run(int nargs, Parse parse, Solve solve, Fmt fmt) {
    std::ios::sync_with_stdio(false);
    std::cerr << "timer_ns " << timer_overhead() << '\n';
    std::string line;
    std::getline(std::cin, line);
    int reps = std::stoi(line);
    std::getline(std::cin, line);
    int n = std::stoi(line);
    std::vector<long long> times(reps, 0);
    std::vector<std::string> lines(nargs);
    using Args = decltype(parse(lines));
    using R = std::invoke_result_t<Solve &, Args &>;
    for (int c = 0; c < n; ++c) {
        for (auto &l : lines) std::getline(std::cin, l);
        std::string result;
        for (int r = 0; r < reps; ++r) {
            Args args = parse(lines);
            auto t0 = std::chrono::steady_clock::now();
            R out = solve(args);
            do_not_optimize(out);
            auto t1 = std::chrono::steady_clock::now();
            times[r] += std::chrono::duration_cast<std::chrono::nanoseconds>(t1 - t0).count();
            if (r == reps - 1) result = fmt(out);
            release(args, out);
        }
        std::cout << result << '\n';
    }
    std::cout.flush();
    std::cerr << "solve_ns";
    for (auto t : times) std::cerr << ' ' << t;
    std::cerr << '\n';
}

}  // namespace lc
