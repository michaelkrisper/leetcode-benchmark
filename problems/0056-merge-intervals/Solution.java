class Solution {
    public int[][] merge(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        var res = new ArrayList<int[]>();
        int[] last = null;
        for (var interval : intervals) {
            if (last != null && interval[0] <= last[1]) {
                last[1] = Math.max(last[1], interval[1]);
            } else {
                last = new int[] {interval[0], interval[1]};
                res.add(last);
            }
        }
        return res.toArray(new int[0][]);
    }
}
