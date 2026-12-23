class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left,right=0,0
        freq={}
        ans=float("-inf")
        while(right<len(s)):
            if(s[right] not in freq):
                freq[s[right]]=1
            else:
                freq[s[right]]+=1
            if(sum(freq.values())-max(freq.values())>k):
                while(left<right and sum(freq.values())-max(freq.values())>k):
                    freq[s[left]]-=1
                    left+=1
            else:
                ans=max(ans,sum(freq.values()))
            right+=1
        return ans