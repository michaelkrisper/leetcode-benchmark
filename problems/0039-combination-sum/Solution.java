class Solution {
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        Arrays.sort(candidates);
        var res = new ArrayList<List<Integer>>();
        extend(candidates, 0, target, new ArrayList<>(), res);
        return res;
    }

    private static void extend(int[] candidates, int start, int left, List<Integer> path, List<List<Integer>> res) {
        if (left == 0) {
            res.add(new ArrayList<>(path));
            return;
        }
        for (int i = start; i < candidates.length && candidates[i] <= left; i++) {
            path.add(candidates[i]);
            extend(candidates, i, left - candidates[i], path, res);
            path.removeLast();
        }
    }
}
