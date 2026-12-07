class Solution:
    def climbStairs(self, n:int) -> int:
        if n == 1 or n == 2:
            return n
        return self.climbStairs(n-1) + self.climbStairs(n-2)

    # CS Memo Method
    def climbStairsDP(self, n:int, arr:list[int]) -> int:
        if n == 1 or n == 2:
            return n

        if arr[n] != -1:
            return arr[n]

        arr[n] = self.climbStairsDP(n-1, arr) + self.climbStairsDP(n-2, arr)
        return arr[n]

    # CS Tabulation Method
    def climbStairsDPTab(self, n:int) -> int:
        if n == 1 or n == 2:
            return n

        dp = [-1]*(n+1)
        dp[1] = 1
        dp[2] = 2

        for i in range(3, len(dp)):
            dp[i] = dp[i-1] + dp[i-2]

        return dp[n]


solver = Solution()
n = int(input("How many steps that are there to climb : "))
mem = [-1]*(n+1)
result = solver.climbStairsDPTab(n)
print(f"Output : {result}")

"""
How many steps that are there to climb : 4
Output : 5
"""