# @algo Every row is one big integer with 32 bits per number: one shift and one addition give the whole next row
# @out = [row.tolist() for row in $]
from array import array


class Solution:
    def generate(self, numRows: int) -> List[array]:
        rows = []
        row = 1  # 32 bits per number
        for size in range(4, 4 * numRows + 1, 4):
            rows.append(array("i", row.to_bytes(size, "little")))
            row += row << 32
        return rows
