class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        #First of all we have to do the primitive decomposition
        temp=[]
        start=0
        curr=0
        for i in range(len(s)):
            if(s[i]=='('):
                curr+=1
                if(curr==1):
                    continue
                else:
                    temp.append(s[i])
            if(s[i]==')'):
                curr-=1
                if(curr==0):
                    continue
                else:
                    temp.append(s[i])
        return "".join(temp)
            