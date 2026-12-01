"""
1979. Find Greatest Common Divisor of Array

Given an integer array nums, return the greatest common divisor of the smallest number and largest number in nums.
The greatest common divisor of two numbers is the largest positive integer that evenly divides both numbers.

Example 1:
Input: nums = [2,5,6,9,10]
Output: 2
Explanation:
The smallest number in nums is 2.
The largest number in nums is 10.
The greatest common divisor of 2 and 10 is 2.

Example 2:
Input: nums = [7,5,6,8,3]
Output: 1
Explanation:
The smallest number in nums is 3.
The largest number in nums is 8.
The greatest common divisor of 3 and 8 is 1.

Example 3:
Input: nums = [3,3]
Output: 3
Explanation:
The smallest number in nums is 3.
The largest number in nums is 3.
The greatest common divisor of 3 and 3 is 3.

Constraints:
2 <= nums.length <= 1000
1 <= nums[i] <= 1000

Hint 1
Find the minimum and maximum in one iteration. Let them be mn and mx.

Hint 2
Try all the numbers in the range [1, mn] and check the largest number which divides both of them.
"""
from typing import List
from math import gcd


# Time Complexity: O(n), where n - length of nums
# Space Complexity: O(1)
def findGCD(nums: List[int]) -> int:
    mn = min(nums)
    mx = max(nums)

    return gcd(mn, mx)


# Time Complexity: O(n)
# Space Complexity: O(1)
def findGCD1(nums: List[int]) -> int:
    mn = mx = nums[0]

    for num in nums:
        mn = min(mn, num)
        mx = max(mx, num)

    return gcd(mn, mx)


# Time Complexity: O(n)
# Space Complexity: O(1)
def findGCD1(nums: List[int]) -> int:
    a = min(nums)
    b = max(nums)

    while a != 0:
        a, b = b%a, a

    return b


assert findGCD([2, 5, 6, 9, 10]) == 2
assert findGCD([7, 5, 6, 8, 3]) == 1
assert findGCD([3, 3]) == 3