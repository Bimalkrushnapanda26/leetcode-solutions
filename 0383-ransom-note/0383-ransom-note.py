class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        freq={}
        for idx,ch in enumerate(magazine):
            if ch not in freq:
                freq[ch]=1
            else:
                freq[ch]+=1
        for ch in ransomNote:
            if ch in freq and freq[ch]!=0:
                freq[ch]-=1
            else:
                return False
        return True