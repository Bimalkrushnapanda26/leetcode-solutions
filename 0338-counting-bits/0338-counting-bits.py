class Solution:
    def countBits(self, n: int) -> list[int]:
        ans=[]
        for i in range(n+1):
            count=0
            num=i
            while(num!=0):
                if(num%2!=0):
                    count+=1
                num=num//2
            ans.append(count)
        return ans