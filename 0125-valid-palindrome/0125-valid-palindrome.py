class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        ran=[ord('a')+i for i in range(26)]
        ran.extend([ord('0')+i for i in range(10)])
        start,end=0,len(s)-1
        while(start<end):
            if(ord(s[start]) in ran and ord(s[end]) in ran):
                if(s[start]==s[end]):
                    start+=1
                    end-=1
                else:
                    return False
            elif(ord(s[start]) not in ran):
                start+=1
            else:
                end-=1
        return True