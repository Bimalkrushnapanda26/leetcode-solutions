class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        #First of all we have to do the primitive decomposition
        temp=[]
        start=0
        curr=0
        for i in range(len(s)):
            if(s[i]=='('):
                curr+=1
            if(s[i]==')'):
                curr-=1
            if(curr==0):
                temp.append(s[start:i+1])
                start=i+1
        for i in range(len(temp)):
            temp[i]=temp[i][1:-1]
        return "".join(temp)
            