class Solution:
    def romanToInt(self, s: str) -> int:
        ans=0
        values={
            'I':1,
            'V':5,
            'X':10,
            'L':50,
            'C':100,
            'D':500,
            'M':1000
        }
        prev=float('inf')
        for i in range (len(s)):
            if(prev<values[s[i]]):
                ans-=prev
                ans+=(values[s[i]]-prev)
            else:
                ans+=values[s[i]]
                prev=values[s[i]]
        return ans


