class Solution:
    def recursionMethod(self, n:int) -> int:
        if n <= 1:
            return n
        return self.recursionMethod(n-1) + self.recursionMethod(n-2)
    
    # Fib Memorization Method
    def fibDP(self, n:int, dp:list[int]) -> int:
        if n <= 1:
            return n

        if dp[n] != -1:
            return dp[n]

        dp[n] = self.fibDP(n-1, dp) + self.fibDP(n-2, dp)
        return dp[n]

    # Fib Tabulation Method
    def fibDPTab(self, n:int) -> int:

        dp = [-1]*(n+1)
        dp[0] = 0
        dp[1] = 1


        for i in range(2, len(dp)):
            dp[i] = dp[i-1] + dp[i-2]

        return dp[n]


        


solver = Solution()
number = int(input("Enter the number to find it's Fib series : "))
mem = [-1]*(number+1)
result = solver.fibDPTab(number)
print(f"Output : {result}")

"""
Enter the number to find it's Fib series : 6
Output : 8
"""