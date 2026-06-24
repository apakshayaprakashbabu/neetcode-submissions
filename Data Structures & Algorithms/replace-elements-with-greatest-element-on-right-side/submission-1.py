class Solution: 
    def replaceElements(self, arr: List[int]) -> List[int]: 
        arr1=[] 
        l=len(arr) 
        for i in range(l): 
            if len (arr) > 1 : 
                a=arr[0] 
                del arr[0] 
                m=max(arr) 
                arr1.append(m) 
            else: 
                arr1.append(-1) 
        if len(arr1)==l: 
            return arr1
        

