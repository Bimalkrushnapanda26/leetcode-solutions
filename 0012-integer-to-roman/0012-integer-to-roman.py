class Solution:
    def intToRoman(self, num: int) -> str:
        values = {
            "I": 1,
            "IV": 4,
            "V": 5,
            "IX": 9,
            "X": 10,
            "XL": 40,
            "L": 50,
            "XC": 90,
            "C": 100,
            "CD": 400,
            "D": 500,
            "CM": 900,
            "M": 1000
        }
        arr=[1,4,5,9,10,40,50,90,100,400,500,900,1000]
        ans=""
        i=len(arr)-1
        while(num>0):
            if(num<arr[i]):
                i-=1
            elif(num==arr[i]):
                temp=[key for key,value in values.items() if value==num]
                ans=ans+temp[0]
                num=0
            else:
                temp=[key for key,value in values.items() if value==arr[i]]
                ans=ans+temp[0]
                num-=arr[i]
        return ans
