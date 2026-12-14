"""
2016. Maximum Difference Between Increasing Elements

Given a 0-indexed integer array nums of size n, find the maximum difference between nums[i] and nums[j] 
(i.e., nums[j] - nums[i]), such that 0 <= i < j < n and nums[i] < nums[j].
Return the maximum difference. If no such i and j exists, return -1.

Example 1:
Input: nums = [7,1,5,4]
Output: 4
Explanation:
The maximum difference occurs with i = 1 and j = 2, nums[j] - nums[i] = 5 - 1 = 4.
Note that with i = 1 and j = 0, the difference nums[j] - nums[i] = 7 - 1 = 6, but i > j, so it is not valid.

Example 2:
Input: nums = [9,4,3,2]
Output: -1
Explanation:
There is no i and j such that i < j and nums[i] < nums[j].

Example 3:
Input: nums = [1,5,2,10]
Output: 9
Explanation:
The maximum difference occurs with i = 0 and j = 3, nums[j] - nums[i] = 10 - 1 = 9.

Constraints:
n == nums.length
2 <= n <= 1000
1 <= nums[i] <= 109

Hint 1
Could you keep track of the minimum element visited while traversing?

Hint 2
We have a potential candidate for the answer if the prefix min is less than nums[i].
"""
from typing import List


# Time Complexity: O(n), where n - length of nums
# Space Complexity: O(1)
def maximumDifference(nums: List[int]) -> int:
    min_num = nums[0]
    max_diff = -1

    for num in nums[1:]:
        if num > min_num:
            max_diff = max(max_diff, num - min_num)
        else:
            min_num = num

    return max_diff


# Time Complexity: O(n), where n - length of nums
# Space Complexity: O(1)
def maximumDifference1(nums: List[int]) -> int:
    min_num = nums[0]
    max_diff = -1

    for i in range(1, len(nums)):
        if nums[i] > min_num:
            max_diff = max(max_diff, nums[i] - min_num)

        min_num = min(min_num, nums[i])

    return max_diff


assert maximumDifference([7, 1, 5, 4]) == 4
assert maximumDifference([9, 4, 3, 2]) == -1
assert maximumDifference([1, 5, 2, 10]) == 9
assert maximumDifference([1, 1, 1, 2]) == 1
