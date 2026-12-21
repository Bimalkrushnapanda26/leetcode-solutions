class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        ans=[]
        freq={}
        for word in strs:
            array=self.return_freq_array(word)
            array=tuple(array)
            if(array in freq):
                freq[array].append(word)
            else:
                freq[array]=[word]
        for lis in freq.values():
            ans.append(lis)
        return ans

    def return_freq_array(self,word:str) -> list[int]:
        array=[0]*26
        for ch in word:
            array[ord(ch)-ord('a')]+=1
        return array
