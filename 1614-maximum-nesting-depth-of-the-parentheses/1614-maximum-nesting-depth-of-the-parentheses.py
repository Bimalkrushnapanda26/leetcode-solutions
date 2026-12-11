class Solution:
    def maxDepth(self, s: str) -> int:
        curr=0
        max_=float('-inf')
        for ch in s:
            if(ch=='('):
                curr+=1
            elif(ch==')'):
                curr-=1
            max_=max(curr,max_)
        return max_