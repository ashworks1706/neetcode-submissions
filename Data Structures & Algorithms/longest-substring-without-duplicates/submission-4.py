class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # seen = []
        # windows = [[]]
        # current = 0

        # for i in range(len(s)):
        #     if s[i] in seen:
        #         current +=1
        #         windows.append([])
        #         windows[len(windows)-1].append(s[i])
        #     else:
        #         windows[-1].extend(s[i])
        #         seen.append(s[i])

        # return max(len(sub) for sub in windows)

        seen = set()

        max_len = 0

        left = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1
            
            seen.add(s[right])
            max_len = max(max_len, right - left + 1)
        return max_len