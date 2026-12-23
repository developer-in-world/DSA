class Solution:
    def solveBrute(self, index: int, arr: list[int]) -> int:
        if index == 0:
            return 0
        next_1_step = self.solveBrute(index - 1, arr) + abs(arr[index] - arr[index-1])
        next_2_step = float("inf")
        if index > 1:
            next_2_step = self.solveBrute(index-2, arr) + abs(arr[index] - arr[index-2])
        return min(next_1_step, next_2_step)

    def solveMemo(self, index: int, arr: list[int], dp:list[int]) -> int:
        if index == 0:
            return 0
        if dp[index] != -1:
            return dp[index]
        next_step_1 = self.solveMemo(index - 1, arr, dp) + abs(arr[index] - arr[index-1])
        next_step_2 = float("inf")
        if index > 1:
            next_step_2 = self.solveMemo(index-2, arr, dp) + abs(arr[index] - arr[index-2])
        dp[index] = min(next_step_1, next_step_2)
        return dp[index]

    def solveTab(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 1:
            return 0
        
        dp = [-1]*n
        dp[0] = 0
        dp[1] = abs(nums[0] - nums[1])

        for i in range(2, n):
            dp[i] = min(dp[i-1] + abs(nums[i] - nums[i-1]), dp[i-2] + abs(nums[i] - nums[i-2]))

        return dp[n-1]


solver = Solution()
heights = list(map(int, input("Enter the values : ").split()))
result = solver.solveTab(heights)
print(f"Output : {result}")

"""
Enter the values : 10 20 30 10
Output : 20
"""

        