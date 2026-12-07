"""
1995. Count Special Quadruplets

Given a 0-indexed integer array nums, return the number of distinct quadruplets (a, b, c, d) such that:
- nums[a] + nums[b] + nums[c] == nums[d], and
- a < b < c < d
 
Example 1:
Input: nums = [1,2,3,6]
Output: 1
Explanation: The only quadruplet that satisfies the requirement is (0, 1, 2, 3) because 1 + 2 + 3 == 6.

Example 2:
Input: nums = [3,3,6,4,5]
Output: 0
Explanation: There are no such quadruplets in [3,3,6,4,5].

Example 3:
Input: nums = [1,1,1,3,5]
Output: 4
Explanation: The 4 quadruplets that satisfy the requirement are:
- (0, 1, 2, 3): 1 + 1 + 1 == 3
- (0, 1, 3, 4): 1 + 1 + 3 == 5
- (0, 2, 3, 4): 1 + 1 + 3 == 5
- (1, 2, 3, 4): 1 + 1 + 3 == 5
 
Constraints:
4 <= nums.length <= 50
1 <= nums[i] <= 100

Hint 1
N is very small, how can we use that?

Hint 2
Can we check every possible quadruplet?
"""
from typing import List


# Time Complexity: O(n^4), where n - length of nums
# Space Complexity: O(1)
def countQuadruplets(nums: List[int]) -> int:
    n = len(nums)
    count = 0

    for a in range(n - 3):
        for b in range(a + 1, n - 2):
            for c in range(b + 1, n - 1):
                for d in range(c + 1, n):
                    if nums[a] + nums[b] + nums[c] == nums[d]:
                        count += 1

    return count


# Time Complexity: O(n^3), where n - length of nums
# Space Complexity: O(1)
def countQuadruplets1(nums: List[int]) -> int:
    n = len(nums)
    count = 0

    for a in range(n - 3):
        for b in range(a + 1, n - 2):
            for c in range(b + 1, n - 1):
                target = nums[a] + nums[b] + nums[c]

                for d in range(c + 1, n):
                    if nums[d] == target:
                        count += 1

    return count


assert countQuadruplets([1, 2, 3, 6]) == 1
assert countQuadruplets([3, 3, 6, 4, 5]) == 0
assert countQuadruplets([1, 1, 1, 3, 5]) == 4
