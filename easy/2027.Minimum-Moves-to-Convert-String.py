"""
2027. Minimum Moves to Convert String

You are given a string s consisting of n characters which are either 'X' or 'O'.
A move is defined as selecting three consecutive characters of s and converting them to 'O'. 
Note that if a move is applied to the character 'O', it will stay the same.
Return the minimum number of moves required so that all the characters of s are converted to 'O'.

Example 1:
Input: s = "XXX"
Output: 1
Explanation: XXX -> OOO
We select all the 3 characters and convert them in one move.

Example 2:
Input: s = "XXOX"
Output: 2
Explanation: XXOX -> OOOX -> OOOO
We select the first 3 characters in the first move, and convert them to 'O'.
Then we select the last 3 characters and convert them so that the final string contains all 'O's.

Example 3:
Input: s = "OOOO"
Output: 0
Explanation: There are no 'X's in s to convert.

Constraints:
3 <= s.length <= 1000
s[i] is either 'X' or 'O'.

Hint 1
Find the smallest substring you need to consider at a time.

Hint 2
Try delaying a move as long as possible.
"""


# Time Complexity: O(n), where n - length of s
# Space Complexity: O(1)
def minimumMoves(s: str) -> int:
    moves = 0
    i = 0

    while i < len(s):
        if s[i] == 'X':
            moves += 1
            i += 3
        else:
            i += 1

    return moves


# Time Complexity: O(n), where n - length of s
# Space Complexity: O(1)
def minimumMoves1(s: str) -> int:
    moves = 0
    count = 0

    for char in s:
        if char == 'X':
            count += 1
        else:
            moves += (count + 2) // 3
            count = 0

    moves += (count + 2) // 3

    return moves


assert minimumMoves("XXX") == 1
assert minimumMoves("XXOX") == 2
assert minimumMoves("OOOO") == 0
assert minimumMoves("XXXXXX") == 2
assert minimumMoves("XOXOX") == 2
