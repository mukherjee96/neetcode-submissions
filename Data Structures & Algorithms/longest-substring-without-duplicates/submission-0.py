class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        longest = 0
        seen = set()

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            longest = max(longest, right - left + 1)
        
        return longest

    def lengthOfLongestSubstringNaive(self, s: str) -> int:
        if len(s) == 0:
            return 0

        longestSubstr = ""
        for index in range(len(s)):
            subStr = "" + s[index]
            for inner_index in range(index + 1, len(s)):
                if not s[inner_index] in subStr:
                    subStr += s[inner_index]
                else:
                    break
            if len(subStr) > len(longestSubstr):
                longestSubstr = subStr
        
        if len(longestSubstr) == 0:
            return 1
        else:
            return len(longestSubstr)