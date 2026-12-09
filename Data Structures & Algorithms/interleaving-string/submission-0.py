class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        """
                        c=1
            s1  0       1       2
        s2      _       d       e
        0   _   T       
        1   e                       r=1
        2   p
        """
        
        n, m = len(s1), len(s2)
        if n + m != len(s3):
            return False
        
        dp = [[False] * (n + 1) for _ in range(m + 1)] 
        dp[0][0] = True

        for r in range(m + 1):
            for c in range(n + 1):
                if c > 0 and dp[r][c - 1] and s1[c - 1] == s3[r + c - 1]:
                    dp[r][c] = True
                elif r > 0 and dp[r - 1][c] and s2[r - 1] == s3[r - 1 + c]:
                    dp[r][c] = True
        return dp[-1][-1]
