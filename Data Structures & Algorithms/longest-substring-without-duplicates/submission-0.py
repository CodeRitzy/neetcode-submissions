class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        sub = {}
        start = 0
        count = 0
        for i in range(len(s)):
            if s[i] in sub:
                start = max(sub[s[i]] + 1, start)
            sub[s[i]] = i
            count = max(count, i - start + 1)

            i += 1
        return count