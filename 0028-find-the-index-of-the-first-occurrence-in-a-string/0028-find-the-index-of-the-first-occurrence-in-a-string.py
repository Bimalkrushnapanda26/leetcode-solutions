class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        start=0
        ans=-1
        for i in range(len(haystack)):
            if(haystack[i]==needle[0]):
                start=i
                j=0
                while(i+j<len(haystack) and j<len(needle)):
                    if(haystack[i+j]==needle[j]):
                        j+=1
                    else:
                        break
                if(j==len(needle)):
                    ans=start
                    break
        return ans
        

