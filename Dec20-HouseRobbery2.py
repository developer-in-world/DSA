class Solution:
    def bruteForce(self, index: int, end: int, arr: list[int]) -> int:
        if index > end:
            return 0

        take = arr[index] + self.bruteForce(index+2, end, arr)
        skip = self.bruteForce(index+1, end, arr) # TC -> O(2^N) SC -> O(N)

        return max(take, skip)

    def memo(self, index: int, end: int, arr: list[int], dp: list[int]) -> int:
        if index > end:
            return 0

        if dp[index] != -1:
            return dp[index]

        dp[index] = max(self.memo(index+1, end, arr, dp), arr[index] + self.memo(index+2, end, arr, dp))
        return dp[index]

    def tab(self, start: int, end: int, arr: list[int]) -> int:
        if start == end:
            return arr[start]

        n = end - start + 1
        dp = [-1] * (n)
        dp[0] = arr[start]
        dp[1] = max(arr[start], arr[start+1])

        for i in range(2, n):
            dp[i] = max(dp[i-1], arr[start+i] + dp[i-2])

        return dp[n-1]

        

    def rob(self, arr: list[int]) -> int:
        if len(arr) == 1:
            return arr[0]

        n = len(arr)
        # dp1 = [-1] * (len(nums) +1)
        # dp2 = [-1] * (len(nums) +1)

        case1 = self.tab(0, n-2, arr)
        case2 = self.tab(1, n-1, arr)

        return max(case1, case2)


solver = Solution()
nums = list(map(int, input("Enter the list of values : ").split()))
result = solver.rob(nums)
print(f"Output : {result}")

"""
Enter the list of values : 1 2 3
Output : 3
"""
