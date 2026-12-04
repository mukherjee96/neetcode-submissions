class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        longest = 0
        freqs = {}

        while right < len(s):
            freqs[s[right]] = freqs.get(s[right], 0) + 1
            max_count = max(freqs.values())

            while len(s[left : right + 1]) - max_count > k:
                freqs[s[left]] = freqs.get(s[left]) - 1
                left += 1
            
            longest = max(longest, len(s[left : right + 1]))

            right += 1

        return longest
