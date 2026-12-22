class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total = 0

        i = row1

        while i <= row2:
            j = col1

            while j <= col2:
                total += self.matrix[i][j]
                j += 1

            i += 1

        return total