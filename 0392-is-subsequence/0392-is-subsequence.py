class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if(len(s)==0):
            return True
        poi_s,poi_t=0,0
        while(poi_s<len(s) and poi_t<len(t)):
            if(s[poi_s]==t[poi_t]):
                poi_s+=1
                poi_t+=1
            else:
                poi_t+=1
            if(poi_s==len(s)):
                return True
        return False