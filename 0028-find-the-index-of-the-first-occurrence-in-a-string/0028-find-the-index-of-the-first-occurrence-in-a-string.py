class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        lps=[0]*len(needle)
        text=haystack
        pattern=needle
        i,j=1,0
        ans=-1
        while(i<len(pattern)):
            if(pattern[i]==pattern[j]):
                j+=1
                lps[i]=j
                i+=1
            else:
                if(j==0):
                    lps[i]=0
                    i+=1
                else:
                    j=lps[j-1]
        i=0
        j=0
        while(i<len(text)):
            if(text[i]==pattern[j]):
                j+=1
                i+=1
            if(j==len(pattern)):
                return i-len(pattern)
            elif(i<len(text) and text[i]!=pattern[j]):
                if(j==0):
                    i+=1
                else:
                    j=lps[j-1]
        return ans