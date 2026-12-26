/**
 * @param {ListNode} head
 * @return {ListNode}
 */
var sortList = function (head) {
    const merge = (a, b) => {
        const dummy = new ListNode(0);
        let tail = dummy;
        while (a && b) {
            if (a.val <= b.val) {
                tail.next = a;
                a = a.next;
            } else {
                tail.next = b;
                b = b.next;
            }
            tail = tail.next;
        }
        tail.next = a ?? b;
        return dummy.next;
    };
    // bottom-up merge sort: runs[i] is empty or a sorted run of 2^i nodes
    const runs = new Array(32).fill(null);
    while (head) {
        let run = head;
        head = head.next;
        run.next = null;
        let i = 0;
        for (; runs[i]; i++) {
            run = merge(runs[i], run);
            runs[i] = null;
        }
        runs[i] = run;
    }
    let res = null;
    for (const run of runs) res = merge(run, res);
    return res;
};
