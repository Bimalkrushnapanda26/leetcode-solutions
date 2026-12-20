class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        common=strs[0]
        ans=""
        for word in strs:
            ans=""
            for idx in range(len(word) if len(word)<len(common) else len(common)):
                if(word[idx]==common[idx]):
                    ans+=word[idx]
                else:
                    break
            common=ans
        return ans