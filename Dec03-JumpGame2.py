class Solution:
    def bruteForce(self, index:int, jump:int, arr:list[int]) -> int:

        n = len(arr)

        if index >= n-1:
            return jump
        mini_jump = float("inf")

        for i in range(1, arr[index]+1):
            mini_jump = min(mini_jump, self.bruteForce(index+i, jump+1, arr))
        return mini_jump

    def optimal(self, nums:list[int]):
        n = len(nums)
        jump = 0
        left, right = 0,0

        while right < n-1:
            farthest = 0
            for i in range(left, right+1):
                farthest = max(farthest, i+nums[i])
            left = right+1
            right = farthest
            jump += 1

        return jump


solver = Solution()
nums = list(map(int, input("Enter array values : ").split()))
result = solver.optimal(nums)
print(f"Output : {result}")

"""
Enter array values : 2 3 1 4 1 1 1 2
Output : 3
"""

        
