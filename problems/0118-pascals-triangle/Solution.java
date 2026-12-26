class Solution {
    public List<List<Integer>> generate(int numRows) {
        var res = new ArrayList<List<Integer>>(numRows);
        for (int i = 0; i < numRows; i++) {
            var row = new ArrayList<Integer>(i + 1);
            row.add(1);
            for (int j = 1; j < i; j++) row.add(res.get(i - 1).get(j - 1) + res.get(i - 1).get(j));
            if (i > 0) row.add(1);
            res.add(row);
        }
        return res;
    }
}
