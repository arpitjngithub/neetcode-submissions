class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        l=len(cost)+1
        dp=[10000000]*l
        n = len(cost)
        
        dp[0]=0

        for i in range(1,l):
            dp[i] = dp[i-1]
            if i >= 2:
                dp[i] = min(dp[i], dp[i-2])
            dp[i] += cost[i-1]
        
        return min(dp[n], dp[n-1])