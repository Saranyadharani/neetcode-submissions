from collections import Counter
class Solution:
    def isAnagram(self,s,t):
        if Counter(s)==Counter(t):
            return True
        return False
        
" tc : O(n+m) where n is the length of the string s and m is the length of the string t and sc: O(k) where k is the no of the unique keys"