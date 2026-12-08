class Solution:
    def HB_BruteForce(self, nums:list[int], i) -> int:
        if i >= len(nums):
            return 0

        take = self.HB_BruteForce(nums, i+2) + nums[i]
        skip = self.HB_BruteForce(nums, i+1)

        return max(take, skip)

    def memo(self, nums:list[int], i:int, dp:dict[int,int]) -> int:
        n = len(nums)

        if i >= n:
            return 0

        if i in dp:
            return dp[i]

        dp[i] = max(self.memo(nums, i+1, dp), self.memo(nums, i+2, dp)+nums[i])
        return dp[i]

    def tabu(self, nums:list[int]) -> int:
        n = len(nums)

        if n == 0:
            return 0
        if n == 1:
            return nums[0]

        dp = [0] * (n)
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2, n):
            dp[i] = max(dp[i-1], dp[i-2]+nums[i])

        return dp[n-1]
        

solver = Solution()
house_to_rob = list(map(int, input("Enter the amount stored in houses : ").split()))
result = solver.tabu(house_to_rob)
print(f"Output : {result}")

"""
Enter the amount stored in houses : 2 7 9 3 1
Output : 12
"""
