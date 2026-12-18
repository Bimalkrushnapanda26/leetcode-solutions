class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        lps=[0]*len(s)
        i=1
        j=0
        while(i<len(s)):
            if(s[i]==s[j]):
                j+=1
                lps[i]=j
                i+=1
            else:
                if(j==0):
                    lps[i]=0
                    i+=1
                else:
                    j=lps[j-1]
        if(lps[-1]==0):
            return False
        length=len(s)-lps[-1]
        return True if(length!=0 and len(s)%length==0) else False