from collections import defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1dict = {}

        for i in s1:
            if i in s1dict:
                s1dict[i] += 1
            else:
                s1dict[i] = 1

        s2dict = defaultdict(int)

        left = 0
        right = 0

        while right < len(s2):

            if s2[right] not in s1dict:
                s2dict.clear()
                left = right + 1
                right += 1
                continue

            s2dict[s2[right]] += 1

            while s2dict[s2[right]] > s1dict[s2[right]]:
                s2dict[s2[left]] -= 1
                left += 1

            if s2dict == s1dict:
                return True

            right += 1

        return False