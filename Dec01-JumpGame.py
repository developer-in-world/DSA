class Solution:
    def jump_game(self, arr:list[int]) -> bool:
        n = len(arr)
        max_idx = 0
        for i in range(n):
            if i > max_idx:
                return False
            max_idx = max(max_idx, i+arr[i])
        return True

solver = Solution()
nums = list(map(int, input("Enter the array values : ").split()))
result = solver.jump_game(nums)
print(f"Output : {result}")

"""
Enter the array values : 3 2 1 0 0 2 1 3
Output : False

Enter the array values : 3 2 1 4 0 2 1 3
Output : True
"""