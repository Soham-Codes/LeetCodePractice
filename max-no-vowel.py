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
    vowels = {'a', 'e', 'i', 'o', 'u'}
    max_count = 0
    for i in range(0, len(s)):
        substr = s[i:i+k]
        if len(substr) == k:
            current_count = 0
            for letter in substr:
                if letter in vowels:
                    current_count = current_count + 1
            max_count = max(max_count, current_count)       
    return max_count

string = "abciiidef"
substr_len = 3
print(f"The max vowel count in string '{string}' with substring of length {substr_len} is {maxVowels(string, substr_len)}")


### Improved efficiency example:

def efficientMaxVowels(s, k):
    vowels = {'a', 'e', 'i', 'o', 'u'}
    max_count = 0
    substr = s[0:k]
    current_count = 0
    for letter in substr:
        if letter in vowels:
            current_count = current_count + 1
    max_count = current_count
    for i in range(k, len(s)):
        if s[i] in vowels:
            current_count = current_count + 1
        if s[i-k] in vowels:
            current_count = current_count - 1
        max_count = max(current_count, max_count)    
    return max_count

string1 = "abciiidef"
substr_len1 = 3
print(f"The max vowel count in string '{string1}' with substring of length {substr_len1} is {efficientMaxVowels(string, substr_len)}")