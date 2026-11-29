"""
Problem 7 — Maximum Number of Vowels in a Substring of Given Length
Medium
Strings · Substrings

Problem statement

Given a string s and an integer k, return the maximum number of vowel letters in any substring of s with length exactly k.

Vowels are 'a', 'e', 'i', 'o', and 'u'.

A substring must consist of consecutive characters from the original string.

Function signature
def maxVowels(s, k):
    pass

Example
Input:
s = "abciiidef"
k = 3

Output:
3

Explanation: The substring "iii" contains three vowels, which is the maximum possible.

Test cases
s	k	Expected
"abciiidef"	3	3
"aeiou"	2	2
"leetcode"	3	2
"rhythms"	4	0
"tryhard"	4	1
"a"	1	1
"bbbb"	2	0

Constraints: 1 <= k <= len(s) <= 100,000. The string contains lowercase English letters.
"""

def maxVowels(s, k):
    pass