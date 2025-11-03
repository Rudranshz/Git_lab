import os
os.system('cls')

class insertion:
    def __init__(self, arr):
        self.arr = arr
    
    def sort(self):
        n = len(self.arr)
        for i in range(1,n):
            curr = self.arr[i]
            j = i-1
            while j>=0 and self.arr[j] > curr:
                self.arr[j+1] = self.arr[j]
                j-=1
            self.arr[j+1] = curr
    
    def showarr(self):
        return self.arr


l = [53,84,23,5,2,56,21,4]
obj = insertion(l)
obj.sort()
print(obj.showarr())