"""
2047. Number of Valid Words in a Sentence

A sentence consists of lowercase letters ('a' to 'z'), digits ('0' to '9'), hyphens ('-'), punctuation marks ('!', '.', and ','), 
and spaces (' ') only. Each sentence can be broken down into one or more tokens separated by one or more spaces ' '.

A token is a valid word if all three of the following are true:
- It only contains lowercase letters, hyphens, and/or punctuation (no digits).
- There is at most one hyphen '-'. If present, it must be surrounded by lowercase characters ("a-b" is valid, but "-ab" and "ab-" are not valid).
- There is at most one punctuation mark. If present, it must be at the end of the token ("ab,", "cd!", and "." are valid, but "a!b" and "c.," are not valid).

Examples of valid words include "a-b.", "afad", "ba-c", "a!", and "!".
Given a string sentence, return the number of valid words in sentence.

Example 1:
Input: sentence = "cat and  dog"
Output: 3
Explanation: The valid words in the sentence are "cat", "and", and "dog".

Example 2:
Input: sentence = "!this  1-s b8d!"
Output: 0
Explanation: There are no valid words in the sentence.
"!this" is invalid because it starts with a punctuation mark.
"1-s" and "b8d" are invalid because they contain digits.

Example 3:
Input: sentence = "alice and  bob are playing stone-game10"
Output: 5
Explanation: The valid words in the sentence are "alice", "and", "bob", "are", and "playing".
"stone-game10" is invalid because it contains digits.

Constraints:
1 <= sentence.length <= 1000
sentence only contains lowercase English letters, digits, ' ', '-', '!', '.', and ','.
There will be at least 1 token.

Hint 1
Iterate through the string to split it by spaces.

Hint 2
Count the number of characters of each type (letters, numbers, hyphens, and punctuations).
"""
import re


# Time Complexity: O(n), where n - length of sentence
# Space Complexity: O(n), for storing tokens
def countValidWords(sentence: str) -> int:
    count = 0

    for word in sentence.split():
        hyphens = 0
        valid = True

        for i, char in enumerate(word):
            if char.isdigit():
                valid = False
                break

            if char == '-':
                hyphens += 1
                if hyphens > 1 or i == 0 or i == len(word) - 1:
                    valid = False
                    break
                if not word[i - 1].islower() or not word[i + 1].islower():
                    valid = False
                    break

            elif char in '!. ,':
                if i != len(word) - 1:
                    valid = False
                    break
                if word.count(char) > 1:
                    valid = False
                    break

        punctuation_count = sum(char in '!.,' for char in word)

        if punctuation_count > 1:
            valid = False

        if valid:
            count += 1

    return count


# Time Complexity: O(n)
# Space Complexity: O(n)
def countValidWords1(sentence: str) -> int:
    def is_valid(word: str) -> bool:
        if any(char.isdigit() for char in word):
            return False

        if word.count('-') > 1:
            return False

        if '-' in word:
            i = word.index('-')
            if i == 0 or i == len(word) - 1:
                return False
            if not word[i - 1].islower() or not word[i + 1].islower():
                return False

        punctuation_count = sum(char in '!.,' for char in word)

        if punctuation_count > 1:
            return False

        if punctuation_count == 1 and word[-1] not in '!.,':
            return False

        return True

    return sum(is_valid(word) for word in sentence.split())


# Time Complexity: O(n)
# Space Complexity: O(n)
def countValidWords2(sentence: str) -> int:
    TOKEN_PATTERN = re.compile(r"(?:[a-z]+(?:-[a-z]+)?[!.,]?|[!.,])")
    TOKEN_FULLMATCH = TOKEN_PATTERN.fullmatch
    return sum(map(bool, map(TOKEN_FULLMATCH, sentence.split())))


assert countValidWords("cat and  dog") == 3
assert countValidWords("!this  1-s b8d!") == 0
assert countValidWords("alice and  bob are playing stone-game10") == 5
assert countValidWords("a-b.") == 1
assert countValidWords("afad ba-c a! !") == 4
assert countValidWords("-ab ab- a--b") == 0
assert countValidWords("a!b c., d.") == 1
