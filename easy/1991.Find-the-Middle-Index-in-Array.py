"""
1991. Find the Middle Index in Array

Given a 0-indexed integer array nums, find the leftmost middleIndex (i.e., the smallest amongst all the possible ones).
A middleIndex is an index where nums[0] + nums[1] + ... + nums[middleIndex-1] == nums[middleIndex+1] + 
nums[middleIndex+2] + ... + nums[nums.length-1].
If middleIndex == 0, the left side sum is considered to be 0. Similarly, if middleIndex == nums.length - 1, 
the right side sum is considered to be 0.
Return the leftmost middleIndex that satisfies the condition, or -1 if there is no such index.

Example 1:
Input: nums = [2,3,-1,8,4]
Output: 3
Explanation: The sum of the numbers before index 3 is: 2 + 3 + -1 = 4
The sum of the numbers after index 3 is: 4 = 4

Example 2:
Input: nums = [1,-1,4]
Output: 2
Explanation: The sum of the numbers before index 2 is: 1 + -1 = 0
The sum of the numbers after index 2 is: 0

Example 3:
Input: nums = [2,5]
Output: -1
Explanation: There is no valid middleIndex.

Constraints:
1 <= nums.length <= 100
-1000 <= nums[i] <= 1000

Hint 1
Could we go from left to right and check to see if an index is a middle index?

Hint 2
Do we need to sum every number to the left and right of an index each time?

Hint 3
Use a prefix sum array where prefix[i] = nums[0] + nums[1] + ... + nums[i].
"""
from typing import List


# Time Complexity: O(n), where n - length of nums
# Space Complexity: O(1)
def findMiddleIndex(nums: List[int]) -> int:
    total = sum(nums)
    left_sum = 0

    for i, num in enumerate(nums):
        right_sum = total - left_sum - num

        if left_sum == right_sum:
            return i

        left_sum += num

    return -1


# Time Complexity: O(n)
# Space Complexity: O(n)
def findMiddleIndex1(nums: List[int]) -> int:
    n = len(nums)
    prefix = [0] * n
    prefix[0] = nums[0]

    for i in range(1, n):
        prefix[i] = prefix[i - 1] + nums[i]

    total = prefix[-1]

    for i in range(n):
        left_sum = prefix[i - 1] if i > 0 else 0
        right_sum = total - prefix[i]

        if left_sum == right_sum:
            return i

    return -1


assert findMiddleIndex([2, 3, -1, 8, 4]) == 3
assert findMiddleIndex([1, -1, 4]) == 2
assert findMiddleIndex([2, 5]) == -1
assert findMiddleIndex([0]) == 0
