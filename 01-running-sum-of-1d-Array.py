"""
First Exercise: Running sum od 1d Array

Given a 1-dimension Array (nums) of integers
returns an array where each position contains
the accumulated sum of the elements since the
begining till that position

input: [1, 2, 3, 4]
output: [1, 3, 6, 10]
"""

class Solution:

    def running_sum(self, nums: list[int]) -> list[int]:
        accumulated = 0
        output_list = []

        for i in range(len(nums)):
            accumulated += nums[i]
            output_list.append(accumulated)

        return output_list

    def running_sum_noList(self, nums: list[int]) -> list[int]:
        accumulated = 0

        for i in range(len(nums)):
            accumulated += nums[i]
            nums[i] = accumulated

        return nums

print("solution: 1")
print(Solution().running_sum([1, 1, 1, 1, 1]))
print(Solution().running_sum([3, 1, 2, 10, 1]))

print("Solution: 2")
print(Solution().running_sum_noList([1, 1, 1, 1, 1]))
print(Solution().running_sum_noList([3, 1, 2, 10, 1]))
