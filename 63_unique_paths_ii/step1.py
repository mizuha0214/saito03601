class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        path_counts = [[0] * n for _ in range(m)]

        if obstacleGrid[0][0] == 1:
            return 0
        path_counts[0][0] = 1

        for i in range(0, m):
            for j in range(0, n):
                # i==0の処理をforの外に出さないと、from_top + from_leftで0になってしまう
                if i == 0 and j == 0:
                    continue

                if obstacleGrid[i][j] == 1:
                    continue

                if i==0:
                    from_top = 0
                else:
                    from_top = path_counts[i-1][j]
                if j==0:
                    from_left = 0
                else:
                    from_left = path_counts[i][j-1]

                path_counts[i][j] = from_top + from_left

        return path_counts[m-1][n-1]
