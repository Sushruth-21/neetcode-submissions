class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1count, s2count = [0] * 26, [0] * 26
        if len(s1) > len(s2): return False

        for r in range(len(s1)):
            s1count[ord(s1[r])-ord('a')] += 1
            s2count[ord(s2[r])-ord('a')] += 1
        
        if s1count == s2count: return True

        l = 0
        for r in range(len(s1),len(s2)):
            s2count[ord(s2[r])-ord('a')] +=  1
            s2count[ord(s2[l])-ord('a')] -=  1
            l += 1
            if s1count == s2count:
                return True
        
        return False