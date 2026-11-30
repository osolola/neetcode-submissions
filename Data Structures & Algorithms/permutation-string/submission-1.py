class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)

        s1_count = [0] * 26
        for c in s1:
            s1_count[ord(c) - ord('a')] += 1

        for i in range(len(s2) - k + 1):
            window = s2[i : i + k]
            win_count = [0] * 26
            for c in window:
                win_count[ord(c) - ord('a')] += 1
            if win_count == s1_count:
                return True

        return False