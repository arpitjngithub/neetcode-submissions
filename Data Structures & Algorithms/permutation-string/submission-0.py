class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        # frequency count arrays for 26 lowercase letters
        count1 = [0] * 26
        count2 = [0] * 26

        for ch in s1:
            count1[ord(ch) - ord('a')] += 1

        # sliding window
        for i in range(len(s2)):
            count2[ord(s2[i]) - ord('a')] += 1

            # remove the leftmost character when window size > len(s1)
            if i >= len(s1):
                count2[ord(s2[i - len(s1)]) - ord('a')] -= 1

            # compare frequency arrays
            if count1 == count2:
                return True

        return False
