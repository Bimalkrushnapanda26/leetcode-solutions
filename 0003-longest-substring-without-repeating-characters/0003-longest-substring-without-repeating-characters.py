class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if(len(s)==0):
            return 0
        freq={}
        start,run=0,0
        curr_len=0
        max_len=float('-inf')
        for i in range(len(s)):
            if s[i] not in freq:
                freq[s[i]]=i
                curr_len+=1
            else:
                start = max(start, freq[s[i]] + 1)
                curr_len=i-start+1
                freq[s[i]]=i
            max_len=max(max_len,curr_len)
        return max_len