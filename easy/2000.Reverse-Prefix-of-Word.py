"""
2000. Reverse Prefix of Word

Given a 0-indexed string word and a character ch, reverse the segment of word that starts at index 0 
and ends at the index of the first occurrence of ch (inclusive). If the character ch does not exist in word, do nothing.

- For example, if word = "abcdefd" and ch = "d", then you should reverse the segment that starts 
at 0 and ends at 3 (inclusive). The resulting string will be "dcbaefd".

Return the resulting string.
 

Example 1:
Input: word = "abcdefd", ch = "d"
Output: "dcbaefd"
Explanation: The first occurrence of "d" is at index 3. 
Reverse the part of word from 0 to 3 (inclusive), the resulting string is "dcbaefd".

Example 2:
Input: word = "xyxzxe", ch = "z"
Output: "zxyxxe"
Explanation: The first and only occurrence of "z" is at index 3.
Reverse the part of word from 0 to 3 (inclusive), the resulting string is "zxyxxe".

Example 3:
Input: word = "abcd", ch = "z"
Output: "abcd"
Explanation: "z" does not exist in word.
You should not do any reverse operation, the resulting string is "abcd".
 
Constraints:
1 <= word.length <= 250
word consists of lowercase English letters.
ch is a lowercase English letter.

Hint 1
Find the first index where ch appears.

Hint 2
Find a way to reverse a substring of word.
"""


# Time Complexity: O(n), where n - length of word
# Space Complexity: O(n), for the resulting string
def reversePrefix(word: str, ch: str) -> str:
    index = word.find(ch)

    if index == -1:
        return word

    return word[:index + 1][::-1] + word[index + 1:]


# Time Complexity: O(n)
# Space Complexity: O(n)
def reversePrefix1(word: str, ch: str) -> str:
    index = word.find(ch)

    if index == -1:
        return word

    prefix = ''.join(reversed(word[:index + 1]))

    return prefix + word[index + 1:]


# Time Complexity: O(n)
# Space Complexity: O(n)
def reversePrefix2(word: str, ch: str) -> str:
    chars = list(word)

    right = word.find(ch)

    if right == -1:
        return word

    left = 0

    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1

    return ''.join(chars)


assert reversePrefix("abcdefd", "d") == "dcbaefd"
assert reversePrefix("xyxzxe", "z") == "zxyxxe"
assert reversePrefix("abcd", "z") == "abcd"
