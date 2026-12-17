"""
Given a 1D array of integers (nums)
returns True if there is one element duplicate.
Returns False is all the elements are differents.
"""
class Solution:

    def constainsDuplicate(self, nums: list[int]) -> bool:
        visited = set()
        i = 0
        flag = False

        while (i < len(nums)) and (flag == False):
            if nums[i] in visited:
                flag = True
            else:
                visited.add(nums[i])
                i += 1

        return flag

print("First")
print(Solution().contains_duplicate([1, 2, 3, 1]))
print("Seconds")
print(Solution().contains_duplicate([7]))
print(Solution().contains_duplicate([0, 0]))
print(Solution().contains_duplicate([-5, -2, -5]))
print(Solution().contains_duplicate([-3, -2, -1, 0, 1]))
print(Solution().contains_duplicate([8, 4, 2, 6, 8]))
print(Solution().contains_duplicate([5, 5, 5, 5]))
