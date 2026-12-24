class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0,0 

        ash = {}
        res = 0
        while r < len(s):

            if s[r] in ash and ash[s[r]] >= l:
                l = ash[s[r]] + 1               
            res = max(res, (r-l+1))
            ash[s[r]] = r
            r += 1
        return res