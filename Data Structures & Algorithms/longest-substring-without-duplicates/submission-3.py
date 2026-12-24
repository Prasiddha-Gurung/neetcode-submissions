class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        left = 0
        right = 1
        maxLen = 1

        if s == '':
            return 0

        currstr = s[0]

        while right < len(s):
           if s[right] in currstr:
            left = left+1
            currstr = currstr[1:]
           else:
            currstr += s[right]
            right += 1
            maxLen = max(right - left, maxLen)
        
        
        return maxLen