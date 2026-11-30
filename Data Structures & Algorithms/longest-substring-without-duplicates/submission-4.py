class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if len(s)==0 or  len(s)==1:
            return len(s)

        hashSet = set()
        l=0
        longest=0

        for r in range(0,len(s)):
            while s[r] in hashSet:
                hashSet.remove(s[l])
                l+=1            
            hashSet.add(s[r])
            longest = max(longest,len(hashSet))
        
        return longest