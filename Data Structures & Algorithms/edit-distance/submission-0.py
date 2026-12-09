class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        """
            w2
        w1  m   o   n   e   y   _
        m                       7
        o                       6
        n                       5
        k                       4
        e                       3
        y                       2
        s                       1
        _   5   4   3   2   1   0

        insert()
        """
        n = len(word1)
        m = len(word2)
        dp = [[float("inf")] * (m + 1) for _ in range(n + 1)]

        # j -> word2
        for j in range(m + 1):
            dp[n][j] = m - j
        
        # i -> word1
        for i in range(n + 1):
            dp[i][m] = n - i

        
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                if word1[i] == word2[j]:
                    dp[i][j] = dp[i + 1][j + 1]
                else:
                    dp[i][j] = 1 + min(dp[i][j + 1],
                                        dp[i + 1][j],
                                        dp[i + 1][j + 1])
        return dp[0][0]
