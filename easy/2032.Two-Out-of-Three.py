"""
2032. Two Out of Three

Given three integer arrays nums1, nums2, and nums3, return a distinct array containing all the values 
that are present in at least two out of the three arrays. You may return the values in any order.
 
Example 1:
Input: nums1 = [1,1,3,2], nums2 = [2,3], nums3 = [3]
Output: [3,2]
Explanation: The values that are present in at least two arrays are:
- 3, in all three arrays.
- 2, in nums1 and nums2.

Example 2:
Input: nums1 = [3,1], nums2 = [2,3], nums3 = [1,2]
Output: [2,3,1]
Explanation: The values that are present in at least two arrays are:
- 2, in nums2 and nums3.
- 3, in nums1 and nums2.
- 1, in nums1 and nums3.

Example 3:
Input: nums1 = [1,2,2], nums2 = [4,3,3], nums3 = [5]
Output: []
Explanation: No value is present in at least two arrays.

Constraints:
1 <= nums1.length, nums2.length, nums3.length <= 100
1 <= nums1[i], nums2[j], nums3[k] <= 100

Hint 1
What data structure can we use to help us quickly find whether an element belongs in an array?

Hint 2
Can we count the frequencies of the elements in each array?
"""
from typing import List
from collections import defaultdict


# Time Complexity: O(n1 + n2 + n3), where n1, n2, n3 - lengths of the arrays
# Space Complexity: O(n1 + n2 + n3)
def twoOutOfThree(nums1: List[int], nums2: List[int], nums3: List[int]) -> List[int]:
    s1 = set(nums1)
    s2 = set(nums2)
    s3 = set(nums3)

    return list((s1 & s2) | (s1 & s3) | (s2 & s3))


# Time Complexity: O(n1 + n2 + n3)
# Space Complexity: O(u)
def twoOutOfThree1(nums1: List[int], nums2: List[int], nums3: List[int]) -> List[int]:
    freq: defaultdict[int, int] = defaultdict(int)

    for nums in (nums1, nums2, nums3):
        for num in set(nums):
            freq[num] += 1

    return [num for num, count in freq.items() if count >= 2]


# Time Complexity: O(n1 + n2 + n3)
# Space Complexity: O(n1 + n2 + n3)
def twoOutOfThree2(nums1: List[int], nums2: List[int], nums3: List[int]) -> List[int]:
    sets = [set(nums1), set(nums2), set(nums3)]

    result: List[int] = []

    for num in sets[0] | sets[1] | sets[2]:
        if sum(num in s for s in sets) >= 2:
            result.append(num)

    return result


assert set(twoOutOfThree([1, 1, 3, 2], [2, 3], [3])) == {2, 3}
assert set(twoOutOfThree([3, 1], [2, 3], [1, 2])) == {1, 2, 3}
assert twoOutOfThree([1, 2, 2], [4, 3, 3], [5]) == []
