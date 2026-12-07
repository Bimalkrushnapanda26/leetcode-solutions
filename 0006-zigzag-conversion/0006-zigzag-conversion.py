class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows==1 or numRows<0:
            return s
        arr=[""]*numRows
        row=0
        direction=1
        for ch in s:
            arr[row]+=ch
            if(row==0):
                direction=1
            elif(row==numRows-1):
                direction=-1
            row+=direction
        return "".join(arr)