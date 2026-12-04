class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        longest = 0
        freqs = {}
        max_char = 1

        while right < len(s):
            freqs[s[right]] = freqs.get(s[right], 0) + 1
            max_char = max(max_char, freqs.get(s[right]))

            while len(s[left : right + 1]) - max_char > k:
                freqs[s[left]] = freqs.get(s[left]) - 1
                left += 1
            
            longest = max(longest, len(s[left : right + 1]))

            right += 1

        return longest
