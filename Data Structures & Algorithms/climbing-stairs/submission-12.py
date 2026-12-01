class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        def dfs(k):
            if k <= 1: 
                return 1
            elif k in memo: 
                return memo[k]
            
            ans = dfs(k-1) + dfs(k-2)
            memo[k] = ans
            return ans
        
        return dfs(n)
