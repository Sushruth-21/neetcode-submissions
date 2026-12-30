class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not len(s) or not len(t):
            return ""

        countt, window = {},{}
        for i in t:
            countt[i] = 1 + countt.get(i,0)

        have,need = 0, len(countt)
        res, resLen = [-1,-1], float('infinity')
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c,0) 

            if c in countt and window[c] == countt[c] :
                have += 1
            
            while have == need:
                if (r-l+1) < resLen:
                    res=[l,r]
                    resLen = r-l+1
            
                window[s[l]] -= 1
                if s[l] in countt and window[s[l]] < countt[s[l]]:
                    have -= 1
                l += 1
        
        l,r = res
        return s[l:r + 1] if resLen != float("infinity") else ""
