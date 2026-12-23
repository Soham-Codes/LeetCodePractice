"""
Problem 6 — Valid Anagram
Easy
Strings · Dictionaries · Sets

Problem statement

Given two strings s and t, return True if t is an anagram of s, and False otherwise.

An anagram is a word formed by rearranging the letters of another word, using every original letter exactly once.

For example, "listen" and "silent" are anagrams.

Function signature
def isAnagram(s, t):
    pass

TEST CASES:
"anagram" & "nagaram" ---> True
"rat" & "car" ---> False
"listen" & "silent" ---> True
"aacc" & "ccac" ---> False
"a" & "aa" ---> False
"ab" & "ba" ---> True

Constraints: Both strings contain lowercase English letters, with lengths between 1 and 50,000.
"""

# Remember the sorted() method for this problem

def isAnagram(s, t):
    first_str  = sorted(list(s))
    second_str = sorted(list(t))
    if first_str == second_str:
        return True
    return False

str1 = "anagram"
str2 = "nagaram"
print (f"The result of '{str1}' and '{str2}' being anagrams is {isAnagram(str1, str2)}")
